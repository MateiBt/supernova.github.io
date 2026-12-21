// js/data/christmas_2026.js
// "12 Nights of Astrophysics" — Winter Observatory Edition (Dec 21, 2026 – Jan 1, 2027 UTC)
// Every formula, intermediate step, and numeric answer has been verified via Python 3
// using canonical IAU/CODATA constants consistent with tools.html.

export const CHRISTMAS_2026_EVENT = {
    title: '12 Nights of Astrophysics',
    subtitle: 'Winter Solstice 2026 – New Year 2027',
    startUtc: '2026-12-21T00:00:00Z',
    finalDoorUtc: '2027-01-01T00:00:00Z',
    seasonEndUtc: '2027-01-07T23:59:59Z',
    totalNights: 12,
    tiers: [
        {
            key: 'bronze',
            name: 'Bronze · Snowflake',
            shortName: 'Snowflake',
            minSolved: 3,
            color: '#E0A978',
            glow: 'rgba(224, 169, 120, 0.25)',
            tagline: 'Winter Solstice Initiate'
        },
        {
            key: 'silver',
            name: 'Silver · Orion',
            shortName: 'Orion',
            minSolved: 6,
            color: '#CFE8FF',
            glow: 'rgba(127, 232, 255, 0.28)',
            tagline: 'Midwinter Celestial Navigator'
        },
        {
            key: 'gold',
            name: 'Gold · Supernova Solstice',
            shortName: 'Supernova Solstice',
            minSolved: 12,
            color: '#FFCF5C',
            glow: 'rgba(255, 207, 92, 0.32)',
            tagline: 'Master of All 12 Nights'
        }
    ]
};

export const CHRISTMAS_2026_NIGHTS = [
    // =========================================================================
    // NIGHT 1 — 21 DEC 2026 — WINTER SOLSTICE
    // =========================================================================
    {
        night: 1,
        id: 'christmas2026_night_01',
        unlockUtc: '2026-12-21T00:00:00Z',
        dateLabel: '21 Dec',
        occasion: 'Winter Solstice',
        title: 'The Longest Night',
        moduleTag: 'T1 · Positional Astronomy',
        difficulty: 'easy',
        accent: '#35E6FF',
        answerType: 'numeric',
        answerValue: 8.574,
        tolerancePct: 0.02,
        unit: 'hours',
        placeholder: 'e.g. 8.57',
        answerDisplay: '8.57 h (8h 34m)',
        successNote: 'At 45° N, winter solstice daylight drops to 8.57 h (noon altitude 21.56°), while at the Arctic Circle (66.56° N) the Sun merely grazes the southern horizon at 0°.',
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="Winter solstice solar altitude diagram at 45 degrees north versus the Arctic Circle" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <g stroke="rgba(255,255,255,0.06)" stroke-width="1">
                <line x1="280" y1="16" x2="280" y2="199"/>
                <line x1="20" y1="162" x2="262" y2="162" stroke="rgba(127,232,255,0.35)"/>
                <line x1="298" y1="162" x2="540" y2="162" stroke="rgba(127,232,255,0.35)"/>
            </g>
            <!-- Left Panel: 45 N -->
            <text x="26" y="30" fill="#35E6FF" font-family="Space Mono, monospace" font-size="11" font-weight="700">φ = +45.0° N</text>
            <path d="M 48 162 A 94 94 0 0 1 236 162" fill="none" stroke="rgba(255,255,255,0.14)" stroke-dasharray="4 4" stroke-width="1.2"/>
            <!-- Low winter solar arc -->
            <path d="M 76 162 Q 142 104 208 162" fill="none" stroke="#FFCF5C" stroke-width="2.2"/>
            <!-- Dashed summer comparison arc -->
            <path d="M 40 162 Q 142 40 244 162" fill="none" stroke="rgba(255,207,92,0.25)" stroke-dasharray="3 4" stroke-width="1.3"/>
            <circle cx="142" cy="133" r="8" fill="#FFCF5C"/>
            <circle cx="142" cy="133" r="14" fill="rgba(255,207,92,0.18)"/>
            <line x1="142" y1="162" x2="142" y2="133" stroke="#FFCF5C" stroke-dasharray="3 3" stroke-width="1.2"/>
            <text x="154" y="130" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10">h_max = 21.56°</text>
            <text x="150" y="62" fill="rgba(255,207,92,0.55)" font-family="Space Mono, monospace" font-size="9">Jun Solstice (68.44°)</text>
            <text x="32" y="178" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9">E (Rise)</text>
            <text x="135" y="178" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9">S</text>
            <text x="206" y="178" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9">W (Set)</text>
            <text x="26" y="198" fill="#EDEDED" font-family="Inter, sans-serif" font-size="10.5">Daylight: 2H₀ / 15° · δ☉ = −23.44°</text>

            <!-- Right Panel: Arctic Circle -->
            <text x="304" y="30" fill="#B39CD0" font-family="Space Mono, monospace" font-size="11" font-weight="700">ARCTIC CIRCLE (φ = 66.56° N)</text>
            <path d="M 326 162 A 94 94 0 0 1 514 162" fill="none" stroke="rgba(255,255,255,0.14)" stroke-dasharray="4 4" stroke-width="1.2"/>
            <!-- Sun tangent to southern horizon -->
            <circle cx="420" cy="162" r="8" fill="#FFCF5C" opacity="0.85"/>
            <circle cx="420" cy="162" r="15" fill="rgba(255,207,92,0.16)"/>
            <line x1="365" y1="162" x2="475" y2="162" stroke="#FFCF5C" stroke-width="1.6"/>
            <text x="364" y="138" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10">h_max = 0.00° (Horizon)</text>
            <text x="414" y="178" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9">S</text>
            <text x="304" y="198" fill="#8A94A6" font-family="Inter, sans-serif" font-size="10.5">Geometric daylight = 0 h (Polar Night boundary)</text>
        </svg>`,
        promptHtml: String.raw`<p>On the December winter solstice, the Sun reaches its southernmost declination $\delta_\odot = -23.44^\circ$. Consider an observatory at mid-northern latitude $\phi = +45.0^\circ\text{ N}$ compared with the Arctic Circle ($\phi_A = 90^\circ - |\delta_\odot| = 66.56^\circ\text{ N}$).</p>
            <p>Neglecting atmospheric refraction and the Sun's finite angular radius, calculate the exact <strong>geometric daylight duration</strong> (in <strong>hours</strong>) at $\phi = +45.0^\circ\text{ N}$ on the December solstice.</p>`,
        hintHtml: String.raw`Set altitude $h = 0^\circ$ in the spherical horizon equation $\sin h = \sin\phi\sin\delta_\odot + \cos\phi\cos\delta_\odot\cos H_0$ to obtain the sunset hour angle $H_0$, then convert $2H_0$ from degrees to hours at $15^\circ/\text{h}$.`,
        derivationHtml: String.raw`
            <p><strong>1. Solar Noon Altitude Comparison:</strong></p>
            <p>At upper culmination (solar noon, $H = 0$), the Sun's altitude is $h_{\max} = 90^\circ - \phi + \delta_\odot$:</p>
            $$h_{\max}(45^\circ\text{ N}) = 90^\circ - 45.0^\circ - 23.44^\circ = 21.56^\circ$$
            $$h_{\max}(66.56^\circ\text{ N}) = 90^\circ - 66.56^\circ - 23.44^\circ = 0.00^\circ$$
            <p>At the Arctic Circle, the geometric center of the Sun barely grazes the southern horizon ($0\text{ h}$ of geometric daylight).</p>
            <p><strong>2. Sunset Hour Angle at $\phi = +45.0^\circ\text{ N}$:</strong></p>
            <p>Setting $\sin h = 0$ in the altitude formula yields:</p>
            $$\cos H_0 = -\tan\phi\tan\delta_\odot = -\tan(45.0^\circ)\tan(-23.44^\circ) = +0.43357$$
            $$H_0 = \arccos(0.43357) = 64.306^\circ$$
            <p><strong>3. Daylight Duration &amp; Seasonal Asymmetry:</strong></p>
            $$T_{\text{day}} = \frac{2 H_0}{15^\circ/\text{h}} = \frac{128.612^\circ}{15^\circ/\text{h}} = \mathbf{8.57\text{ hours}} \quad (8\text{h } 34\text{m})$$
            <p>By symmetry, geometric night lasts $24 - 8.57 = 15.43\text{ h}$ (which equals the June solstice daylight duration at $45^\circ\text{ N}$), producing a solstice-to-solstice daylight swing of $6.85\text{ hours}$.</p>`
    },

    // =========================================================================
    // NIGHT 2 — 22 DEC 2026 — URSID METEOR SHOWER PEAK
    // =========================================================================
    {
        night: 2,
        id: 'christmas2026_night_02',
        unlockUtc: '2026-12-22T00:00:00Z',
        dateLabel: '22 Dec',
        occasion: 'Ursid Meteor Peak',
        title: 'Comet 8P/Tuttle Debris',
        moduleTag: 'T9 · Planetary Systems',
        difficulty: 'easy',
        accent: '#7FE8FF',
        answerType: 'numeric',
        answerValue: 544.5,
        tolerancePct: 0.02,
        unit: 'kJ',
        placeholder: 'e.g. 544.5',
        answerDisplay: '544.5 kJ',
        successNote: 'Just 1 gram of cometary dust at 33 km/s packs 544.5 kJ — comparable to a compact car at highway speed, flashing at magnitude m_V ≈ −1.34 (rivaling Sirius!).',
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="Ursid meteoroid atmospheric entry and ablation light flash diagram" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <defs>
                <linearGradient id="ursidTrail" x1="0" y1="0" x2="1" y2="1">
                    <stop offset="0%" stop-color="#35E6FF" stop-opacity="0"/>
                    <stop offset="70%" stop-color="#7FE8FF" stop-opacity="0.7"/>
                    <stop offset="100%" stop-color="#FFFFFF" stop-opacity="1"/>
                </linearGradient>
                <linearGradient id="atmoBand" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#35E6FF" stop-opacity="0.02"/>
                    <stop offset="100%" stop-color="#35E6FF" stop-opacity="0.16"/>
                </linearGradient>
            </defs>
            <!-- Upper atmosphere curve -->
            <path d="M 0 158 Q 280 116 560 158 L 560 215 L 0 215 Z" fill="url(#atmoBand)"/>
            <path d="M 0 158 Q 280 116 560 158" fill="none" stroke="rgba(53,230,255,0.4)" stroke-width="1.4" stroke-dasharray="5 4"/>
            <!-- Earth surface curve -->
            <path d="M 0 198 Q 280 166 560 198" fill="none" stroke="rgba(43,227,138,0.45)" stroke-width="1.6"/>
            <!-- Radiant & meteor streak -->
            <circle cx="96" cy="42" r="3" fill="#B39CD0"/>
            <text x="44" y="28" fill="#B39CD0" font-family="Space Mono, monospace" font-size="10">β UMi Radiant (Ursids)</text>
            <line x1="112" y1="48" x2="340" y2="132" stroke="url(#ursidTrail)" stroke-width="3.2" stroke-linecap="round"/>
            <circle cx="342" cy="133" r="6" fill="#FFFFFF"/>
            <circle cx="342" cy="133" r="15" fill="rgba(127,232,255,0.28)"/>
            <!-- Altitude marker -->
            <line x1="342" y1="142" x2="342" y2="180" stroke="#FFCF5C" stroke-dasharray="3 3" stroke-width="1.2"/>
            <text x="352" y="164" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10">d = 100 km</text>
            <!-- Physics callout -->
            <rect x="372" y="24" width="166" height="72" rx="8" fill="#15161A" stroke="rgba(255,255,255,0.1)"/>
            <text x="384" y="44" fill="#7FE8FF" font-family="Space Mono, monospace" font-size="10" font-weight="700">8P/TUTTLE GRAIN</text>
            <text x="384" y="62" fill="#EDEDED" font-family="Space Mono, monospace" font-size="10">m = 1.0 g (10⁻³ kg)</text>
            <text x="384" y="78" fill="#EDEDED" font-family="Space Mono, monospace" font-size="10">v = 33.0 km/s</text>
            <text x="208" y="206" fill="#2BE38A" font-family="Space Mono, monospace" font-size="9.5">Observer · Zenith Flash (τ = 1%)</text>
        </svg>`,
        promptHtml: String.raw`<p>Every December 22, Earth crosses the dusty debris stream of periodic comet <strong>8P/Tuttle</strong>, producing the Ursid meteor shower. A single $m = 1.0\text{ g}$ rocky meteoroid enters the upper mesosphere at $v = 33.0\text{ km s}^{-1}$.</p>
            <p>Compute the meteoroid's initial <strong>kinetic energy $E_k$</strong> in <strong>kilojoules ($\text{kJ}$)</strong>. <em>(In the full derivation, we also convert this energy into its apparent visual magnitude at $100\text{ km}$ zenith altitude.)</em></p>`,
        hintHtml: String.raw`Convert mass to kilograms ($m = 1.0 \times 10^{-3}\text{ kg}$) and speed to $\text{m s}^{-1}$ ($v = 3.30 \times 10^{4}\text{ m s}^{-1}$) before applying $E_k = \frac{1}{2}mv^2$, then divide by $10^3$ for $\text{kJ}$.`,
        derivationHtml: String.raw`
            <p><strong>1. Kinetic Energy of the Meteoroid:</strong></p>
            $$E_k = \frac{1}{2} m v^2 = \frac{1}{2}\left(1.0 \times 10^{-3}\text{ kg}\right)\left(3.30 \times 10^{4}\text{ m s}^{-1}\right)^2 = 5.445 \times 10^{5}\text{ J} = \mathbf{544.5\text{ kJ}}$$
            <p><strong>2. Luminous Ablation &amp; Visual Magnitude Scaling:</strong></p>
            <p>Suppose a luminous efficiency $\tau = 1\%$ of $E_k$ radiates in the visible over a $\Delta t = 0.50\text{ s}$ ablation pulse at zenith distance $d = 100\text{ km}$:</p>
            $$L_{\text{vis}} = \frac{\tau E_k}{\Delta t} = \frac{0.01 \times 5.445 \times 10^{5}\text{ J}}{0.50\text{ s}} = 1.089 \times 10^{4}\text{ W}$$
            $$F = \frac{L_{\text{vis}}}{4\pi d^2} = \frac{1.089 \times 10^{4}}{4\pi (1.0 \times 10^{5}\text{ m})^2} = 8.666 \times 10^{-8}\text{ W m}^{-2}$$
            <p>Relative to the zero-magnitude flux reference $F_0 = 2.52 \times 10^{-8}\text{ W m}^{-2}$, the apparent magnitude is:</p>
            $$m_V = -2.5 \log_{10}\!\left(\frac{F}{F_0}\right) = -2.5\log_{10}(3.439) \approx -1.34$$
            <p>Because $L_{\text{vis}} \propto m$ at fixed speed, scaling meteoroid mass by $10\times$ (to $10\text{ g}$) brightens the meteor by $\Delta m = -2.5\log_{10}(10) = -2.5\text{ mag}$, turning it into a $-3.84$ bolide.</p>`
    },

    // =========================================================================
    // NIGHT 3 — 23 DEC 2026 — THE STAR OF BETHLEHEM (HYBRID MCQ)
    // =========================================================================
    {
        night: 3,
        id: 'christmas2026_night_03',
        unlockUtc: '2026-12-23T00:00:00Z',
        dateLabel: '23 Dec',
        occasion: 'The Star of Bethlehem',
        title: 'Triple Conjunction Synodic Period',
        moduleTag: 'T1 · Celestial Mechanics',
        difficulty: 'medium',
        accent: '#FFCF5C',
        answerType: 'mcq',
        correctOption: 'B',
        answerDisplay: '19.85 yr — Differential retrograde loops near opposition',
        successNote: 'Correct! Jupiter overtakes Saturn every 19.85 yr, and when the alignment occurs near solar opposition, Earth’s faster inner orbit induces three apparent longitude crossings in ~6 months (as occurred in 7 BCE in Pisces).',
        options: [
            {
                key: 'A',
                labelHtml: String.raw`$S = 17.60\text{ yr}$ — caused by Saturn's eccentric orbit momentarily overtaking Jupiter in heliocentric longitude.`
            },
            {
                key: 'B',
                labelHtml: String.raw`$S = 19.85\text{ yr}$ — when the alignment occurs near solar opposition, Earth overtakes both planets and induces differential apparent retrograde loops that cross three times.`
            },
            {
                key: 'C',
                labelHtml: String.raw`$S = 20.66\text{ yr}$ — caused by Earth's axial precession shifting the ecliptic node back across Jupiter and Saturn three times in one year.`
            },
            {
                key: 'D',
                labelHtml: String.raw`$S = 8.46\text{ yr}$ — caused by the $5:2$ orbital resonance between Jupiter and Saturn reversing Jupiter's orbital direction.`
            }
        ],
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="Jupiter Saturn triple conjunction retrograde loop geometry" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <!-- Left: Heliocentric orbits -->
            <circle cx="135" cy="112" r="7" fill="#FFCF5C"/>
            <circle cx="135" cy="112" r="24" fill="none" stroke="rgba(53,230,255,0.55)" stroke-width="1.4"/>
            <circle cx="135" cy="112" r="54" fill="none" stroke="rgba(255,207,92,0.5)" stroke-width="1.4"/>
            <circle cx="135" cy="112" r="82" fill="none" stroke="rgba(179,156,208,0.5)" stroke-width="1.4"/>
            <!-- Planets near opposition -->
            <circle cx="159" cy="112" r="4" fill="#35E6FF"/>
            <circle cx="189" cy="112" r="5.5" fill="#FFCF5C"/>
            <circle cx="217" cy="112" r="5" fill="#B39CD0"/>
            <ellipse cx="217" cy="112" rx="10" ry="3.2" fill="none" stroke="#B39CD0" stroke-width="1" transform="rotate(-18 217 112)"/>
            <line x1="135" y1="112" x2="236" y2="112" stroke="rgba(255,255,255,0.22)" stroke-dasharray="3 3"/>
            <text x="20" y="26" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">OPPOSITION GEOMETRY</text>
            <text x="150" y="148" fill="#35E6FF" font-family="Space Mono, monospace" font-size="9">Earth (1 yr)</text>
            <text x="164" y="72" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="9">J (11.86 yr)</text>
            <text x="180" y="39" fill="#B39CD0" font-family="Space Mono, monospace" font-size="9">S (29.46 yr)</text>

            <!-- Right: Apparent sky retrograde S-loops -->
            <line x1="274" y1="16" x2="274" y2="199" stroke="rgba(255,255,255,0.08)"/>
            <text x="292" y="26" fill="#35E6FF" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">APPARENT SKY PATH (3 CROSSINGS)</text>
            <!-- Saturn gentle retrograde loop -->
            <path d="M 304 128 C 365 128, 412 126, 434 114 C 450 104, 405 98, 398 112 C 392 124, 455 112, 532 108" fill="none" stroke="#B39CD0" stroke-width="2" stroke-dasharray="5 3"/>
            <!-- Jupiter wider retrograde loop intersecting 3 times -->
            <path d="M 294 156 C 360 142, 466 130, 474 102 C 480 76, 368 74, 364 104 C 360 132, 450 96, 538 70" fill="none" stroke="#FFCF5C" stroke-width="2.2"/>
            <!-- 3 conjunction nodes -->
            <circle cx="384" cy="126" r="4.5" fill="#2BE38A"/>
            <circle cx="422" cy="108" r="4.5" fill="#2BE38A"/>
            <circle cx="468" cy="112" r="4.5" fill="#2BE38A"/>
            <text x="376" y="146" fill="#2BE38A" font-family="Space Mono, monospace" font-size="9.5">1</text>
            <text x="419" y="96" fill="#2BE38A" font-family="Space Mono, monospace" font-size="9.5">2</text>
            <text x="470" y="131" fill="#2BE38A" font-family="Space Mono, monospace" font-size="9.5">3</text>
            <text x="292" y="194" fill="#8A94A6" font-family="Inter, sans-serif" font-size="10.5">Great Conjunction every 19.85 yr · 7 BCE triple pass in Pisces</text>
        </svg>`,
        promptHtml: String.raw`<p>In 7 BCE, Jupiter and Saturn underwent a rare <strong>triple conjunction</strong> in Pisces—a classic astronomical candidate for the historical Star of Bethlehem. Given sidereal orbital periods $P_J = 11.86\text{ yr}$ and $P_S = 29.46\text{ yr}$:</p>
            <p>Which option gives the correct <strong>Jupiter–Saturn synodic period $S$</strong> and the exact dynamical reason why a single heliocentric alignment can appear as <strong>three separate conjunctions</strong> from Earth?</p>`,
        hintHtml: String.raw`Use $\dfrac{1}{S} = \dfrac{1}{P_J} - \dfrac{1}{P_S}$ for the synodic period, and recall how Earth's faster orbital angular speed ($\omega_\oplus = 360^\circ/\text{yr}$) creates apparent retrograde loops of different angular widths for Jupiter and Saturn.`,
        derivationHtml: String.raw`
            <p><strong>1. Jupiter–Saturn Synodic Period:</strong></p>
            $$\frac{1}{S} = \frac{1}{P_J} - \frac{1}{P_S} = \frac{1}{11.86\text{ yr}} - \frac{1}{29.46\text{ yr}}$$
            $$S = \frac{P_J P_S}{P_S - P_J} = \frac{11.86 \times 29.46}{29.46 - 11.86} = \frac{349.3956}{17.60} = \mathbf{19.85\text{ yr}}$$
            <p><strong>2. Why Retrograde Motion Produces a Triple Conjunction:</strong></p>
            <p>In heliocentric coordinates, Jupiter ($\omega_J \approx 30.35^\circ/\text{yr}$) overtakes Saturn ($\omega_S \approx 12.22^\circ/\text{yr}$) smoothly once every $19.85\text{ yr}$. However, Earth orbits far faster ($\omega_\oplus = 360^\circ/\text{yr}$).</p>
            <p>If the heliocentric alignment occurs near <strong>solar opposition</strong> (Earth passing between the Sun and the pair), Earth's parallax causes both outer planets to execute apparent westward <em>retrograde loops</em>—with closer Jupiter sweeping a wider, faster retrograde loop than more distant Saturn. As a result, Jupiter passes Saturn in <strong>prograde</strong> motion (1st conjunction), reverses faster westward to cross Saturn in <strong>retrograde</strong> motion (2nd conjunction), and resumes prograde motion to pass Saturn a final time (3rd conjunction)—all within $\sim 6\text{ months}$.</p>`
    },

    // =========================================================================
    // NIGHT 4 — 24 DEC 2026 — CHRISTMAS EVE SPECIAL
    // =========================================================================
    {
        night: 4,
        id: 'christmas2026_night_04',
        unlockUtc: '2026-12-24T00:00:00Z',
        dateLabel: '24 Dec',
        occasion: 'Christmas Eve Special',
        title: "Santa's Relativistic Sleigh",
        moduleTag: 'T2 · Special Relativity',
        difficulty: 'medium',
        accent: '#FFC1CC',
        answerType: 'numeric',
        answerValue: 325.0,
        tolerancePct: 0.02,
        unit: 'nm',
        placeholder: 'e.g. 325',
        answerDisplay: '325 nm (Near-UV / UVA)',
        successNote: 'Exact! At v = 0.60c (γ = 1.25), the relativistic Doppler factor √((1−β)/(1+β)) = 0.50 cuts 650 nm red light straight in half to 325 nm ultraviolet!',
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="Relativistic Doppler blueshift turning 650 nm red light into 325 nm ultraviolet at 0.6c" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <defs>
                <linearGradient id="specBar" x1="0" y1="0" x2="1" y2="0">
                    <stop offset="0%" stop-color="#7B61FF"/>
                    <stop offset="28%" stop-color="#35E6FF"/>
                    <stop offset="52%" stop-color="#2BE38A"/>
                    <stop offset="76%" stop-color="#FFCF5C"/>
                    <stop offset="100%" stop-color="#FF6B8A"/>
                </linearGradient>
            </defs>
            <!-- Sleigh vector & wavefront compression -->
            <text x="24" y="28" fill="#FFC1CC" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">HEAD-ON RELATIVISTIC DOPPLER BLUESHIFT (v = 0.60c, γ = 1.25)</text>
            <!-- Sleigh source moving right -->
            <circle cx="132" cy="86" r="10" fill="#FF6B8A"/>
            <circle cx="132" cy="86" r="18" fill="rgba(255,107,138,0.22)"/>
            <line x1="150" y1="86" x2="215" y2="86" stroke="#FFCF5C" stroke-width="2"/>
            <polygon points="215,81 227,86 215,91" fill="#FFCF5C"/>
            <text x="154" y="76" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="9.5">v = 0.60c →</text>
            <!-- Compressed approaching wave -->
            <path d="M 244 86 Q 252 66 260 86 T 276 86 T 292 86 T 308 86 T 324 86 T 340 86 T 356 86 T 372 86" fill="none" stroke="#B39CD0" stroke-width="2.2"/>
            <!-- Rest wavelength wave behind -->
            <path d="M 26 86 Q 42 66 58 86 T 90 86 T 118 86" fill="none" stroke="#FF6B8A" stroke-width="2" opacity="0.65"/>
            <!-- Observer telescope -->
            <circle cx="408" cy="86" r="8" fill="#15161A" stroke="#35E6FF" stroke-width="2"/>
            <circle cx="408" cy="86" r="3" fill="#35E6FF"/>
            <text x="426" y="83" fill="#35E6FF" font-family="Space Mono, monospace" font-size="10" font-weight="700">OBSERVER</text>
            <text x="426" y="97" fill="#B39CD0" font-family="Space Mono, monospace" font-size="10">λ_obs = 325 nm</text>

            <!-- Spectrum shift ruler -->
            <rect x="44" y="144" width="472" height="10" rx="5" fill="url(#specBar)"/>
            <!-- 650 nm marker -->
            <line x1="472" y1="134" x2="472" y2="164" stroke="#FF6B8A" stroke-width="2"/>
            <text x="434" y="182" fill="#FFC1CC" font-family="Space Mono, monospace" font-size="10">λ₀ = 650 nm (Red)</text>
            <!-- 325 nm marker -->
            <line x1="94" y1="134" x2="94" y2="164" stroke="#B39CD0" stroke-width="2"/>
            <text x="42" y="182" fill="#B39CD0" font-family="Space Mono, monospace" font-size="10">λ_obs = 325 nm (UVA)</text>
            <!-- Shift arrow -->
            <line x1="464" y1="138" x2="106" y2="138" stroke="#35E6FF" stroke-width="1.5" stroke-dasharray="4 3"/>
            <polygon points="108,134 98,138 108,142" fill="#35E6FF"/>
            <text x="236" y="132" fill="#35E6FF" font-family="Space Mono, monospace" font-size="9.5">Factor √[(1−β)/(1+β)] = 0.50</text>
        </svg>`,
        promptHtml: String.raw`<p>To deliver gifts to $N = 10^8$ homes in $24\text{ hours}$ (assuming an average $1.0\text{ km}$ hop between chimneys), an Earth-bound sleigh already requires $v_{\text{avg}} \approx 1157\text{ km s}^{-1}$ ($0.0039c$). Now scale up to a relativistic interstellar sleigh approaching an observer head-on at $v = 0.60c$.</p>
            <p>Rudolph's beacon nose emits monochromatic red light at rest wavelength $\lambda_0 = 650\text{ nm}$. Using the exact <strong>relativistic Doppler formula</strong>, calculate the observed wavelength $\lambda_{\text{obs}}$ (in <strong>nanometers, $\text{nm}$</strong>) measured by the stationary observer.</p>`,
        hintHtml: String.raw`For a source approaching head-on at $\beta = v/c$, both light-travel compression and Lorentz time dilation ($\gamma = (1-\beta^2)^{-1/2}$) combine into $\lambda_{\text{obs}} = \lambda_0 \sqrt{\dfrac{1-\beta}{1+\beta}}$.`,
        derivationHtml: String.raw`
            <p><strong>1. Earth-Scale Baseline Speed:</strong></p>
            $$v_{\text{avg}} = \frac{10^8 \times 1.0\text{ km}}{24 \times 3600\text{ s}} = \frac{10^8\text{ km}}{86{,}400\text{ s}} = 1157.4\text{ km s}^{-1} \approx 0.00386c$$
            <p><strong>2. Lorentz Factor at $v = 0.60c$ ($\beta = 0.60$):</strong></p>
            $$\gamma = \frac{1}{\sqrt{1 - \beta^2}} = \frac{1}{\sqrt{1 - 0.36}} = \frac{1}{0.80} = 1.25$$
            <p><strong>3. Relativistic Doppler Blueshift:</strong></p>
            <p>Combining classical wave compression $(1 - \beta)$ with relativistic time dilation $\gamma = (1-\beta^2)^{-1/2}$:</p>
            $$\lambda_{\text{obs}} = \lambda_0 \sqrt{\frac{1 - \beta}{1 + \beta}} = 650\text{ nm} \sqrt{\frac{1 - 0.60}{1 + 0.60}} = 650\text{ nm} \sqrt{\frac{0.40}{1.60}} = 650 \times 0.50 = \mathbf{325.0\text{ nm}}$$
            <p>Rudolph's red beacon shifts completely past visible violet ($380\text{ nm}$) into the <strong>near-ultraviolet (UVA)</strong> band!</p>`
    },

    // =========================================================================
    // NIGHT 5 — 25 DEC 2026 — CHRISTMAS DAY BONUS
    // =========================================================================
    {
        night: 5,
        id: 'christmas2026_night_05',
        unlockUtc: '2026-12-25T00:00:00Z',
        dateLabel: '25 Dec',
        occasion: 'Christmas Day Bonus',
        title: 'The Christmas Tree Cluster (NGC 2264)',
        moduleTag: 'T4 / T7 · Stellar Parameters',
        difficulty: 'medium',
        accent: '#2BE38A',
        answerType: 'numeric',
        answerValue: 724.44,
        tolerancePct: 0.02,
        unit: 'pc',
        placeholder: 'e.g. 724',
        answerDisplay: '724.4 pc (2,363 ly)',
        successNote: 'Spot on! 724 pc matches modern Gaia DR3 astrometry for NGC 2264 in Monoceros, and its luminous O7V star S Monocerotis confirms an ultra-young age of ~3 Myr.',
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="Christmas Tree Cluster NGC 2264 star asterism and interstellar dust extinction path" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <!-- Left: Stylized NGC 2264 conical tree asterism -->
            <text x="24" y="26" fill="#2BE38A" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">NGC 2264 · MONOCEROS</text>
            <!-- Faint H-alpha / reflection glow -->
            <polygon points="122,42 60,168 184,168" fill="rgba(43,227,138,0.06)" stroke="rgba(43,227,138,0.28)" stroke-dasharray="4 4"/>
            <!-- Star vertices of the Christmas Tree Cluster -->
            <circle cx="122" cy="46" r="3.5" fill="#FFC1CC"/>
            <circle cx="98" cy="84" r="3" fill="#7FE8FF"/>
            <circle cx="145" cy="92" r="2.8" fill="#EDEDED"/>
            <circle cx="80" cy="126" r="3.2" fill="#FFCF5C"/>
            <circle cx="126" cy="120" r="2.6" fill="#7FE8FF"/>
            <circle cx="164" cy="134" r="3.2" fill="#7FE8FF"/>
            <circle cx="122" cy="164" r="6" fill="#35E6FF"/>
            <circle cx="122" cy="164" r="12" fill="rgba(53,230,255,0.22)"/>
            <text x="86" y="188" fill="#35E6FF" font-family="Space Mono, monospace" font-size="9.5">S Mon (O7V · ~25 M☉)</text>

            <!-- Right: Extinction & Distance Modulus Path -->
            <line x1="224" y1="20" x2="224" y2="195" stroke="rgba(255,255,255,0.08)"/>
            <text x="246" y="26" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">EXTINCTION-CORRECTED DISTANCE</text>
            <!-- Dust cloud slab -->
            <rect x="336" y="64" width="66" height="66" rx="14" fill="rgba(179,156,208,0.14)" stroke="rgba(179,156,208,0.45)" stroke-dasharray="3 3"/>
            <text x="345" y="101" fill="#B39CD0" font-family="Space Mono, monospace" font-size="9.5">A_V = 0.30</text>
            <!-- Star -> Dust -> Earth ray -->
            <circle cx="268" cy="97" r="7" fill="#35E6FF"/>
            <line x1="278" y1="97" x2="482" y2="97" stroke="#FFCF5C" stroke-width="1.8" stroke-dasharray="6 4"/>
            <circle cx="496" cy="97" r="8" fill="#2BE38A"/>
            <text x="246" y="124" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9.5">M_V = −1.20</text>
            <text x="466" y="124" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9.5">m_V = 8.40</text>
            <text x="246" y="164" fill="#EDEDED" font-family="Space Mono, monospace" font-size="10">μ₀ = m_V − M_V − A_V = 9.30 mag</text>
            <text x="246" y="186" fill="#2BE38A" font-family="Inter, sans-serif" font-size="10.5">True d = 724 pc · Young turn-off τ_MS ≈ 3.2 Myr</text>
        </svg>`,
        promptHtml: String.raw`<p>Deep in the winter constellation Monoceros lies <strong>NGC 2264</strong>—the real <em>Christmas Tree Cluster</em>, a newborn stellar nursery still embedded in interstellar dust. Photometry of a B-type main-sequence member gives apparent magnitude $m_V = 8.40$, absolute magnitude $M_V = -1.20$, and visual interstellar extinction $A_V = 0.30\text{ mag}$.</p>
            <p>Calculate the true extinction-corrected distance $d$ to the Christmas Tree Cluster in <strong>parsecs ($\text{pc}$)</strong>. <em>(The full derivation also estimates the cluster's upper-limit age from its $25\,M_\odot$ O7V star S Monocerotis.)</em></p>`,
        hintHtml: String.raw`Remember to subtract extinction $A_V$ from the apparent distance modulus first: $m_V - M_V - A_V = 5\log_{10}(d / 10\text{ pc})$.`,
        derivationHtml: String.raw`
            <p><strong>1. Extinction-Corrected Distance Modulus:</strong></p>
            $$\mu_0 = m_V - M_V - A_V = 8.40 - (-1.20) - 0.30 = 9.30\text{ mag}$$
            <p><strong>2. True Distance to NGC 2264:</strong></p>
            $$d = 10\text{ pc} \times 10^{\mu_0 / 5} = 10 \times 10^{9.30 / 5} = 10 \times 10^{1.86} = \mathbf{724.4\text{ pc}} \quad (\approx 2{,}363\text{ ly})$$
            <p><em>(Notice that neglecting $A_V = 0.30$ would overestimate the distance by $\sim 14.8\%$ to $832\text{ pc}$.)</em></p>
            <p><strong>3. Main-Sequence Turn-Off Age Estimate:</strong></p>
            <p>Because NGC 2264 still hosts massive O7V stars like S Monocerotis ($M \approx 25\,M_\odot$) on the main sequence, the cluster must be younger than their hydrogen-burning lifetime:</p>
            $$\tau_{\text{MS}} \approx \tau_\odot \left(\frac{M}{M_\odot}\right)^{-2.5} \approx 10^{10}\text{ yr} \times (25)^{-2.5} = \frac{10^{10}}{3125}\text{ yr} \approx 3.2\text{ Myr}$$
            <p>This matches detailed pre-main-sequence isochrone ages ($\sim 3\text{ Myr}$) for NGC 2264.</p>`
    },

    // =========================================================================
    // NIGHT 6 — 26 DEC 2026 — THE WINTER HEXAGON (WITH PLANETARIUM CTA)
    // =========================================================================
    {
        night: 6,
        id: 'christmas2026_night_06',
        unlockUtc: '2026-12-26T00:00:00Z',
        dateLabel: '26 Dec',
        occasion: 'The Winter Hexagon',
        title: 'Naked-Eye Winter Asterism',
        moduleTag: 'O1 / T1 · Spherical Astro',
        difficulty: 'medium',
        accent: '#35E6FF',
        answerType: 'numeric',
        answerValue: 65.83,
        tolerancePct: 0.02,
        unit: 'degrees',
        placeholder: 'e.g. 65.8',
        answerDisplay: '65.83°',
        successNote: 'Verified against the HYG star catalog! Sirius and Capella span 65.83° across the winter meridian—try pinning Sirius and clicking Capella in the 3D Planetarium to see the exact great-circle arc live.',
        cta: {
            label: 'Spot Sirius & Capella in 3D Planetarium',
            href: 'planetarium.html?winter=1&target=Sirius',
            icon: 'fa-solid fa-satellite-dish'
        },
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="The Winter Hexagon asterism highlighting the 65.83 degree arc between Capella and Sirius" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <!-- Winter Hexagon outline -->
            <polygon points="274,28 176,72 184,148 286,184 374,132 362,64" fill="rgba(53,230,255,0.04)" stroke="rgba(127,232,255,0.3)" stroke-width="1.4" stroke-dasharray="4 4"/>
            <!-- Great-circle diagonal: Capella to Sirius -->
            <line x1="274" y1="28" x2="286" y2="184" stroke="#FFCF5C" stroke-width="2.4"/>
            <!-- Hexagon vertices -->
            <circle cx="274" cy="28" r="6" fill="#FFCF5C"/>
            <text x="288" y="31" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">Capella (α Aur · +46.00°)</text>

            <circle cx="176" cy="72" r="4.5" fill="#FFC1CC"/>
            <text x="80" y="76" fill="#FFC1CC" font-family="Space Mono, monospace" font-size="9.5">Aldebaran</text>

            <circle cx="184" cy="148" r="4.8" fill="#7FE8FF"/>
            <text x="130" y="152" fill="#7FE8FF" font-family="Space Mono, monospace" font-size="9.5">Rigel</text>

            <circle cx="286" cy="184" r="6.8" fill="#35E6FF"/>
            <circle cx="286" cy="184" r="13" fill="rgba(53,230,255,0.22)"/>
            <text x="302" y="188" fill="#35E6FF" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">Sirius (α CMa · −16.72°)</text>

            <circle cx="374" cy="132" r="4.5" fill="#EDEDED"/>
            <text x="386" y="136" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9.5">Procyon</text>

            <circle cx="362" cy="64" r="4.5" fill="#FFCF5C"/>
            <text x="374" y="68" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9.5">Pollux</text>

            <!-- Betelgeuse near center -->
            <circle cx="242" cy="112" r="4.5" fill="#FF8C7A"/>
            <text x="166" y="115" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9">Betelgeuse</text>

            <!-- Angle label -->
            <rect x="290" y="96" width="84" height="22" rx="6" fill="#15161A" stroke="rgba(255,207,92,0.4)"/>
            <text x="302" y="111" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">θ = 65.83°</text>
        </svg>`,
        promptHtml: String.raw`<p>Six first-magnitude stars form the giant <strong>Winter Hexagon</strong> dominating December nights: Capella, Aldebaran, Rigel, Sirius, Procyon, and Pollux. Their northern and southern extremes are anchored by:</p>
            <ul style="margin:8px 0 10px 20px; color:#EDEDED;">
                <li><strong>Sirius ($\alpha\text{ CMa}$):</strong> $\alpha_1 = 06^\text{h} 45.15^\text{m}$ ($101.29^\circ$), $\delta_1 = -16.72^\circ$</li>
                <li><strong>Capella ($\alpha\text{ Aur}$):</strong> $\alpha_2 = 05^\text{h} 16.69^\text{m}$ ($79.17^\circ$), $\delta_2 = +46.00^\circ$</li>
            </ul>
            <p>Using the spherical law of cosines, calculate the exact great-circle angular separation $\theta$ between Sirius and Capella in <strong>degrees ($^\circ$)</strong>.</p>`,
        hintHtml: String.raw`Apply $\cos\theta = \sin\delta_1\sin\delta_2 + \cos\delta_1\cos\delta_2\cos(\alpha_1 - \alpha_2)$ with $\Delta\alpha = 22.11^\circ$. Keep careful track of the minus sign on $\sin(-16.72^\circ)$.`,
        derivationHtml: String.raw`
            <p><strong>1. Right Ascension Difference:</strong></p>
            $$\Delta\alpha = \alpha_1 - \alpha_2 = 101.287^\circ - 79.172^\circ = 22.115^\circ$$
            <p><strong>2. Spherical Law of Cosines:</strong></p>
            $$\cos\theta = \sin\delta_1\sin\delta_2 + \cos\delta_1\cos\delta_2\cos(\Delta\alpha)$$
            $$\sin(-16.716^\circ)\sin(45.998^\circ) = (-0.28763)(0.71932) = -0.20690$$
            $$\cos(-16.716^\circ)\cos(45.998^\circ)\cos(22.115^\circ) = (0.95774)(0.69468)(0.92643) = +0.61638$$
            $$\cos\theta = -0.20690 + 0.61638 = 0.40948$$
            <p><strong>3. Angular Separation:</strong></p>
            $$\theta = \arccos(0.40948) = \mathbf{65.83^\circ}$$
            <p>That spans more than a third of the visible sky from horizon to horizon—open the 3D Planetarium below, pin Sirius as a reference anchor, and click Capella to verify this arc live.</p>`
    },

    // =========================================================================
    // NIGHT 7 — 27 DEC 2026 — COSMIC SNOWFLAKES (ROCHE LIMIT)
    // =========================================================================
    {
        night: 7,
        id: 'christmas2026_night_07',
        unlockUtc: '2026-12-27T00:00:00Z',
        dateLabel: '27 Dec',
        occasion: 'Cosmic Snowflakes',
        title: "Saturn's Icy Rings & The Roche Limit",
        moduleTag: 'T1 / T9 · Tidal Mechanics',
        difficulty: 'medium',
        accent: '#B39CD0',
        answerType: 'numeric',
        answerValue: 2.214,
        tolerancePct: 0.02,
        unit: 'R_S',
        placeholder: 'e.g. 2.21',
        answerDisplay: '2.21 R_S (133,400 km)',
        successNote: 'Exact! The fluid Roche limit at 2.21 R_S aligns remarkably with the outer edge of Saturn’s bright A-ring (2.27 R_S), explaining why icy debris inside it cannot coalesce into a moon.',
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="Saturn equatorial radius, B and A rings, and fluid Roche limit at 2.21 Saturn radii" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <text x="24" y="26" fill="#B39CD0" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">SATURN'S FLUID ROCHE LIMIT (ρ_S = 687 · ρ_ice = 920 kg/m³)</text>
            <!-- Saturn planet -->
            <circle cx="110" cy="116" r="48" fill="#1C1D22" stroke="#FFCF5C" stroke-width="1.8"/>
            <text x="87" y="120" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10" font-weight="700">1.0 R_S</text>
            <!-- Ring bands extending right (scale: 1 R_S = 110 px from center x=110) -->
            <!-- B-ring: 1.53 to 1.95 R_S -> x = 278 to 325 -->
            <rect x="278" y="106" width="47" height="20" rx="3" fill="rgba(127,232,255,0.28)" stroke="rgba(127,232,255,0.6)"/>
            <text x="284" y="96" fill="#7FE8FF" font-family="Space Mono, monospace" font-size="9">B Ring</text>
            <!-- Cassini Division gap + A-ring: 2.02 to 2.27 R_S -> x = 332 to 360 -->
            <rect x="332" y="108" width="28" height="16" rx="2" fill="rgba(179,156,208,0.32)" stroke="rgba(179,156,208,0.7)"/>
            <text x="334" y="144" fill="#B39CD0" font-family="Space Mono, monospace" font-size="9">A Ring (2.27)</text>
            <!-- Fluid Roche limit vertical marker: 2.214 R_S -> x = 110 + 243.5 = 353.5 -->
            <line x1="354" y1="50" x2="354" y2="178" stroke="#FFCF5C" stroke-width="2" stroke-dasharray="5 3"/>
            <text x="364" y="66" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10" font-weight="700">d_R = 2.21 R_S</text>
            <text x="364" y="80" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9">(133,413 km)</text>
            <!-- Tidally disrupted icy particles inside vs intact moon outside -->
            <circle cx="456" cy="116" r="11" fill="#E8F8FF" stroke="#35E6FF" stroke-width="1.5"/>
            <text x="424" y="144" fill="#2BE38A" font-family="Space Mono, monospace" font-size="9">Intact Moon (&gt; d_R)</text>
            <!-- Axis baseline -->
            <line x1="110" y1="184" x2="520" y2="184" stroke="rgba(255,255,255,0.2)"/>
            <text x="110" y="200" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9">0</text>
            <text x="214" y="200" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9">1.0 R_S</text>
            <text x="322" y="200" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9">2.0 R_S</text>
            <text x="434" y="200" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9">3.0 R_S</text>
        </svg>`,
        promptHtml: String.raw`<p>Saturn's glittering ring system consists of over $99\%$ pure water ice—billions of cosmic snowflakes orbiting inside the planet's tidal disruption zone. Saturn has equatorial radius $R_S = 60{,}268\text{ km}$ and mean bulk density $\rho_S = 687\text{ kg m}^{-3}$.</p>
            <p>Compute the <strong>fluid Roche limit $d_R$</strong> around Saturn for a weakly bound water-ice satellite of density $\rho_m = 920\text{ kg m}^{-3}$, expressed in units of <strong>Saturn radii ($R_S$)</strong>.</p>`,
        hintHtml: String.raw`For a tidally deformable (fluid) satellite held together by self-gravity, $d_R = 2.44\,R_S \left(\dfrac{\rho_S}{\rho_m}\right)^{1/3}$.`,
        derivationHtml: String.raw`
            <p><strong>1. Fluid Roche Limit Equation:</strong></p>
            <p>Taking tidal elongation into account (Chandrasekhar / Roche hydrostatic equilibrium for a fluid satellite):</p>
            $$d_R = 2.44\, R_S \left(\frac{\rho_S}{\rho_m}\right)^{1/3}$$
            <p><strong>2. Substitution for Saturn &amp; Water Ice:</strong></p>
            $$\frac{\rho_S}{\rho_m} = \frac{687}{920} = 0.74674 \implies \left(\frac{\rho_S}{\rho_m}\right)^{1/3} = 0.90724$$
            $$d_R = 2.44 \times 0.90724\, R_S = \mathbf{2.21\, R_S} \approx 133{,}413\text{ km}$$
            <p><strong>3. Physical Comparison with Saturn's Main Rings:</strong></p>
            <p>Saturn's dense B-ring spans $1.53\,R_S$–$1.95\,R_S$ and its outer A-ring terminates sharply at $136{,}775\text{ km} = 2.27\,R_S$. Inside $d_R$, Saturn's tidal gradient tears apart any self-gravitating ice body; immediately outside $d_R$, icy ring particles rapidly accrete into moons like Mimas ($3.08\,R_S$) and Enceladus ($3.95\,R_S$).</p>`
    },

    // =========================================================================
    // NIGHT 8 — 28 DEC 2026 — ICE GEYSERS OF ENCELADUS
    // =========================================================================
    {
        night: 8,
        id: 'christmas2026_night_08',
        unlockUtc: '2026-12-28T00:00:00Z',
        dateLabel: '28 Dec',
        occasion: 'Cryovolcanic Plumes',
        title: 'Ice Geysers of Enceladus',
        moduleTag: 'T1 / T9 · Escape Dynamics',
        difficulty: 'easy',
        accent: '#35E6FF',
        answerType: 'numeric',
        answerValue: 239.16,
        tolerancePct: 0.02,
        unit: 'm/s',
        placeholder: 'e.g. 239.2',
        answerDisplay: '239.2 m/s (Plumes Escape!)',
        successNote: 'Correct! Because 400 m/s exceeds Enceladus’s 239.2 m/s escape velocity, the ice grains escape cleanly with hyperbolic excess speed v_∞ = 320.6 m/s to continuously replenish Saturn’s E-ring.',
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="Enceladus south polar cryovolcanic water-ice plumes escaping into Saturn E-ring" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <defs>
                <linearGradient id="plumeGrad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#E8F8FF" stop-opacity="0.9"/>
                    <stop offset="100%" stop-color="#35E6FF" stop-opacity="0"/>
                </linearGradient>
            </defs>
            <text x="24" y="26" fill="#35E6FF" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">ENCELADUS SOUTH POLAR PLUMES → SATURN E-RING</text>
            <!-- Enceladus icy body -->
            <circle cx="170" cy="100" r="52" fill="#18202B" stroke="#7FE8FF" stroke-width="1.8"/>
            <!-- Tiger stripe fractures at south pole -->
            <path d="M 150 144 Q 170 149 190 144" fill="none" stroke="#35E6FF" stroke-width="1.6"/>
            <path d="M 156 149 Q 170 153 184 149" fill="none" stroke="#35E6FF" stroke-width="1.4"/>
            <!-- Erupting ice plumes -->
            <polygon points="158,150 182,150 226,210 114,210" fill="url(#plumeGrad)" opacity="0.45"/>
            <line x1="170" y1="152" x2="170" y2="196" stroke="#E8F8FF" stroke-width="2" stroke-dasharray="4 3"/>
            <polygon points="165,194 170,204 175,194" fill="#E8F8FF"/>
            <text x="148" y="104" fill="#E8F8FF" font-family="Space Mono, monospace" font-size="10">R = 252.1 km</text>
            <!-- Data readout panel -->
            <rect x="274" y="48" width="260" height="128" rx="10" fill="#15161A" stroke="rgba(53,230,255,0.22)"/>
            <text x="290" y="72" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9.5">MASS M = 1.0802 × 10²⁰ kg</text>
            <text x="290" y="94" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9.5">RADIUS R = 252.1 km</text>
            <line x1="290" y1="106" x2="518" y2="106" stroke="rgba(255,255,255,0.08)"/>
            <text x="290" y="128" fill="#35E6FF" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">v_esc = 239.2 m/s</text>
            <text x="290" y="148" fill="#2BE38A" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">v_plume = 400 m/s &gt; v_esc ✓</text>
            <text x="290" y="166" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="9.5">Excess speed v_∞ = 320.6 m/s</text>
        </svg>`,
        promptHtml: String.raw`<p>Saturn's icy moon <strong>Enceladus</strong> ($M = 1.0802 \times 10^{20}\text{ kg}$, mean radius $R = 252.1\text{ km}$) shoots towering geysers of water vapor and microscopic ice crystals out of warm "Tiger Stripe" fractures near its south pole at speeds around $v_0 = 400\text{ m s}^{-1}$.</p>
            <p>Using $G = 6.67430 \times 10^{-11}\text{ m}^3\text{ kg}^{-1}\text{ s}^{-2}$, calculate Enceladus's <strong>surface escape velocity $v_{\text{esc}}$</strong> in <strong>$\text{m s}^{-1}$</strong> to determine whether the $400\text{ m s}^{-1}$ ice grains escape to feed Saturn's E-ring.</p>`,
        hintHtml: String.raw`Equate kinetic and gravitational potential energy at the surface: $\frac{1}{2}v_{\text{esc}}^2 = \frac{GM}{R}$, remembering to convert $R = 252.1\text{ km}$ into meters.`,
        derivationHtml: String.raw`
            <p><strong>1. Surface Escape Velocity:</strong></p>
            $$v_{\text{esc}} = \sqrt{\frac{2GM}{R}} = \sqrt{\frac{2 \times (6.67430 \times 10^{-11}) \times (1.08022 \times 10^{20})}{2.521 \times 10^{5}\text{ m}}}$$
            $$v_{\text{esc}} = \sqrt{5.7197 \times 10^{4}\text{ m}^2\text{ s}^{-2}} = \mathbf{239.2\text{ m s}^{-1}}$$
            <p><strong>2. Escape Verdict &amp; Hyperbolic Excess Speed:</strong></p>
            <p>Since $v_0 = 400\text{ m s}^{-1} > 239.2\text{ m s}^{-1}$, the cryovolcanic ice grains <strong>do escape</strong> Enceladus's gravity well, entering Saturn-centric orbit to continuously sustain Saturn's faint outer <strong>E-ring</strong> with asymptotic excess velocity:</p>
            $$v_\infty = \sqrt{v_0^2 - v_{\text{esc}}^2} = \sqrt{400^2 - 239.16^2} = 320.6\text{ m s}^{-1}$$`
    },

    // =========================================================================
    // NIGHT 9 — 29 DEC 2026 — ORION NEBULA M42
    // =========================================================================
    {
        night: 9,
        id: 'christmas2026_night_09',
        unlockUtc: '2026-12-29T00:00:00Z',
        dateLabel: '29 Dec',
        occasion: 'The Winter Jewel',
        title: 'Orion Nebula M42 & Strömgren Sphere',
        moduleTag: 'T6 · Interstellar Medium',
        difficulty: 'hard',
        accent: '#FFC1CC',
        answerType: 'numeric',
        answerValue: 0.3262,
        tolerancePct: 0.02,
        unit: 'pc',
        placeholder: 'e.g. 0.326',
        answerDisplay: '0.326 pc (1.06 ly)',
        successNote: 'Excellent! 0.326 pc (~1.06 ly) closely matches the glowing inner Huygens core of M42 ionized by the O6V star θ¹ Orionis C.',
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="Stromgren H II ionization sphere around Theta 1 Orionis C in the Orion Nebula M42" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <defs>
                <radialGradient id="m42Glow" cx="50%" cy="50%" r="50%">
                    <stop offset="0%" stop-color="#35E6FF" stop-opacity="0.45"/>
                    <stop offset="48%" stop-color="#FFC1CC" stop-opacity="0.22"/>
                    <stop offset="100%" stop-color="#B39CD0" stop-opacity="0"/>
                </radialGradient>
            </defs>
            <text x="24" y="26" fill="#FFC1CC" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">M42 STRÖMGREN IONIZATION BALANCE (H II REGION)</text>
            <!-- Neutral molecular cloud backdrop -->
            <circle cx="176" cy="116" r="76" fill="url(#m42Glow)"/>
            <circle cx="176" cy="116" r="64" fill="none" stroke="#FFC1CC" stroke-width="1.6" stroke-dasharray="5 3"/>
            <!-- Trapezium central star theta^1 Ori C -->
            <circle cx="176" cy="116" r="5.5" fill="#FFFFFF"/>
            <circle cx="176" cy="116" r="10" fill="rgba(53,230,255,0.35)"/>
            <circle cx="166" cy="110" r="2" fill="#7FE8FF"/>
            <circle cx="185" cy="112" r="2" fill="#7FE8FF"/>
            <circle cx="174" cy="127" r="2" fill="#7FE8FF"/>
            <!-- Radius arrow -->
            <line x1="176" y1="116" x2="238" y2="96" stroke="#FFCF5C" stroke-width="1.8"/>
            <text x="192" y="97" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10" font-weight="700">R_S</text>
            <text x="128" y="198" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9.5">θ¹ Ori C · H II → Neutral H I Front</text>
            <!-- Formula panel -->
            <rect x="282" y="46" width="254" height="138" rx="10" fill="#15161A" stroke="rgba(255,193,204,0.25)"/>
            <text x="298" y="70" fill="#FFC1CC" font-family="Space Mono, monospace" font-size="10" font-weight="700">IONIZATION = RECOMBINATION</text>
            <text x="298" y="92" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9.5">Q₀ = 1.0 × 10⁴⁹ phot/s</text>
            <text x="298" y="112" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9.5">n_H = 3.0 × 10⁹ m⁻³ (3000 cm⁻³)</text>
            <text x="298" y="132" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9.5">α_B = 2.6 × 10⁻¹⁹ m³ s⁻¹</text>
            <text x="298" y="158" fill="#35E6FF" font-family="Space Mono, monospace" font-size="10">R_S ∝ Q₀^(1/3) · n_H^(−2/3)</text>
            <text x="298" y="176" fill="#2BE38A" font-family="Space Mono, monospace" font-size="9.5">Sirius / θ¹ Ori C flux ratio: 432.5×</text>
        </svg>`,
        promptHtml: String.raw`<p>The glowing heart of the <strong>Orion Nebula (M42)</strong> is carved out by ultraviolet photons from the hot O6V star $\theta^1\text{ Orionis C}$ in the Trapezium cluster. Assume $\theta^1\text{ Ori C}$ emits Lyman-continuum ionizing photons at rate $Q_0 = 1.0 \times 10^{49}\text{ s}^{-1}$ into uniform hydrogen gas of density $n_H = 3.0 \times 10^{9}\text{ m}^{-3}$ ($3000\text{ cm}^{-3}$), with Case-B recombination coefficient $\alpha_B = 2.6 \times 10^{-19}\text{ m}^3\text{ s}^{-1}$.</p>
            <p>Using $1\text{ pc} = 3.08568 \times 10^{16}\text{ m}$, compute the equilibrium <strong>Strömgren sphere radius $R_S$</strong> in <strong>parsecs ($\text{pc}$)</strong>.</p>`,
        hintHtml: String.raw`Balance total ionizing photon production against volumetric Case-B recombinations: $Q_0 = \frac{4}{3}\pi R_S^3 n_e n_p \alpha_B$ with $n_e = n_p = n_H$, then solve for $R_S$ and divide by $1\text{ pc}$.`,
        derivationHtml: String.raw`
            <p><strong>1. Ionization–Recombination Equilibrium:</strong></p>
            <p>In a pure ionized hydrogen sphere ($n_e = n_p = n_H$), setting the ionizing photon rate equal to total Case-B recombinations gives:</p>
            $$Q_0 = \frac{4}{3}\pi R_S^3 n_H^2 \alpha_B \implies R_S = \left(\frac{3 Q_0}{4\pi n_H^2 \alpha_B}\right)^{1/3}$$
            <p>Note the fundamental ISM scaling: $R_S \propto Q_0^{1/3}\, n_H^{-2/3}$.</p>
            <p><strong>2. Numerical Evaluation:</strong></p>
            $$R_S^3 = \frac{3 \times 1.0 \times 10^{49}}{4\pi (3.0 \times 10^{9})^2 (2.6 \times 10^{-19})} = \frac{3.0 \times 10^{49}}{2.9405 \times 10^{1}} = 1.0202 \times 10^{48}\text{ m}^3$$
            $$R_S = 1.0067 \times 10^{16}\text{ m} = \frac{1.0067 \times 10^{16}}{3.08568 \times 10^{16}\text{ m/pc}} = \mathbf{0.326\text{ pc}} \quad (\approx 1.06\text{ ly})$$
            <p><strong>3. Optical Flux Ratio Bonus:</strong></p>
            <p>Despite $\theta^1\text{ Ori C}$'s immense intrinsic luminosity ($m_V = +5.13$ at $\sim 410\text{ pc}$), nearby Sirius ($m_V = -1.46$) delivers $F_{\text{Sirius}} / F_{\theta^1\text{C}} = 10^{-0.4(-1.46 - 5.13)} = 10^{2.636} \approx 432.5\times$ more visible flux to Earth.</p>`
    },

    // =========================================================================
    // NIGHT 10 — 30 DEC 2026 — RACING TOWARD PERIHELION
    // =========================================================================
    {
        night: 10,
        id: 'christmas2026_night_10',
        unlockUtc: '2026-12-30T00:00:00Z',
        dateLabel: '30 Dec',
        occasion: 'Approaching Perihelion',
        title: 'Why Northern Winter Is Shorter',
        moduleTag: 'T1 · Orbital Mechanics',
        difficulty: 'easy',
        accent: '#FFCF5C',
        answerType: 'numeric',
        answerValue: 3.397,
        tolerancePct: 0.02,
        unit: '%',
        placeholder: 'e.g. 3.40',
        answerDisplay: '3.40% faster',
        successNote: 'Correct! Earth moves 3.40% faster at early-January perihelion (30.29 km/s) than at July aphelion (29.29 km/s), trimming Northern astronomical winter to ~89.0 days vs. ~93.6 days for Northern summer!',
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="Exaggerated Earth elliptical orbit illustrating Kepler second law and faster perihelion speed in January" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <text x="24" y="26" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">KEPLER'S 2ND LAW &amp; VIS-VIVA (e = 0.0167, EXAGGERATED)</text>
            <!-- Exaggerated ellipse centered at (280, 118), rx=190, ry=64 -->
            <ellipse cx="280" cy="118" rx="190" ry="62" fill="none" stroke="rgba(255,255,255,0.18)" stroke-width="1.6"/>
            <!-- Equal-area swept wedges around Sun focus at (185, 118) -->
            <path d="M 185 118 L 106 89 A 190 62 0 0 0 106 147 Z" fill="rgba(53,230,255,0.16)" stroke="rgba(53,230,255,0.5)" stroke-width="1"/>
            <path d="M 185 118 L 463 102 A 190 62 0 0 1 463 134 Z" fill="rgba(179,156,208,0.16)" stroke="rgba(179,156,208,0.5)" stroke-width="1"/>
            <!-- Sun at left focus -->
            <circle cx="185" cy="118" r="11" fill="#FFCF5C"/>
            <circle cx="185" cy="118" r="18" fill="rgba(255,207,92,0.18)"/>
            <!-- Earth at Perihelion (Jan) -->
            <circle cx="90" cy="118" r="6" fill="#35E6FF"/>
            <line x1="90" y1="108" x2="90" y2="70" stroke="#35E6FF" stroke-width="2.2"/>
            <polygon points="85,73 90,62 95,73" fill="#35E6FF"/>
            <text x="24" y="64" fill="#35E6FF" font-family="Space Mono, monospace" font-size="9.5" font-weight="700">JAN PERIHELION</text>
            <text x="24" y="78" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9.5">v_p = 30.29 km/s</text>
            <text x="24" y="198" fill="#35E6FF" font-family="Space Mono, monospace" font-size="9.5">N. Winter ≈ 89.0 d</text>
            <!-- Earth at Aphelion (Jul) -->
            <circle cx="470" cy="118" r="6" fill="#B39CD0"/>
            <line x1="470" y1="128" x2="470" y2="156" stroke="#B39CD0" stroke-width="2"/>
            <polygon points="465,153 470,164 475,153" fill="#B39CD0"/>
            <text x="412" y="64" fill="#B39CD0" font-family="Space Mono, monospace" font-size="9.5" font-weight="700">JUL APHELION</text>
            <text x="412" y="78" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9.5">v_a = 29.29 km/s</text>
            <text x="404" y="198" fill="#B39CD0" font-family="Space Mono, monospace" font-size="9.5">N. Summer ≈ 93.6 d</text>
        </svg>`,
        promptHtml: String.raw`<p>Right after New Year's (around January 3), Earth reaches <strong>perihelion</strong> along its slightly elliptical orbit ($e = 0.0167$, $a = 1.000\text{ AU}$). Because Earth sweeps through its winter quadrant near perihelion, Northern Hemisphere astronomical winter is roughly $4.6\text{ days}$ shorter than Northern summer.</p>
            <p>Using the vis-viva equation and Kepler's 2nd Law, calculate by what <strong>percentage ($\%$)</strong> Earth's orbital speed at perihelion ($v_p$) exceeds its orbital speed at July aphelion ($v_a$): $\dfrac{v_p - v_a}{v_a} \times 100\%$.</p>`,
        hintHtml: String.raw`From angular momentum conservation ($r_p v_p = r_a v_a$) or vis-viva at $r_p = a(1-e)$ and $r_a = a(1+e)$, find the clean exact ratio $v_p / v_a = (1+e)/(1-e)$.`,
        derivationHtml: String.raw`
            <p><strong>1. Vis-Viva Speeds at Perihelion &amp; Aphelion:</strong></p>
            <p>With $r_p = a(1 - e)$ and $r_a = a(1 + e)$ in $v = \sqrt{GM_\odot\left(\frac{2}{r} - \frac{1}{a}\right)}$, letting $v_c = \sqrt{GM_\odot/a} = 29.785\text{ km s}^{-1}$:</p>
            $$v_p = v_c \sqrt{\frac{1 + e}{1 - e}} = 30.287\text{ km s}^{-1}, \qquad v_a = v_c \sqrt{\frac{1 - e}{1 + e}} = 29.292\text{ km s}^{-1}$$
            <p><strong>2. Exact Percentage Speed Excess:</strong></p>
            <p>Taking the ratio recovers Kepler's 2nd Law ($r_p v_p = r_a v_a$) directly:</p>
            $$\frac{v_p}{v_a} = \frac{r_a}{r_p} = \frac{1 + e}{1 - e}$$
            $$\frac{v_p - v_a}{v_a} \times 100\% = \frac{2e}{1 - e} \times 100\% = \frac{2(0.0167)}{0.9833} \times 100\% = \mathbf{3.40\%}$$
            <p>Since orbital angular velocity scales as $\dot{\theta} = L/(mr^2) \propto r^{-2}$, Earth's angular rate across the ecliptic is $(1.0340)^2 \approx 6.9\%$ faster at perihelion than aphelion, shortening Northern winter to $\sim 89.0\text{ d}$ versus $\sim 93.6\text{ d}$ for Northern summer.</p>`
    },

    // =========================================================================
    // NIGHT 11 — 31 DEC 2026 — NEW YEAR'S EVE
    // =========================================================================
    {
        night: 11,
        id: 'christmas2026_night_11',
        unlockUtc: '2026-12-31T00:00:00Z',
        dateLabel: '31 Dec',
        occasion: "New Year's Eve",
        title: 'The Tropical vs. Sidereal Year',
        moduleTag: 'T1 · Axial Precession',
        difficulty: 'medium',
        accent: '#B39CD0',
        answerType: 'numeric',
        answerValue: 20.408,
        tolerancePct: 0.02,
        unit: 'minutes',
        placeholder: 'e.g. 20.41',
        answerDisplay: '20.41 minutes (20m 24s)',
        successNote: 'Exact! Axial precession brings the vernal equinox 20.41 minutes early each year, yielding the 365.24219-day tropical year that governs our calendar and leap years.',
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="Earth axial precession shifting the vernal equinox westward by 50.3 arcseconds per year" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <text x="24" y="26" fill="#B39CD0" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">AXIAL PRECESSION (P_prec = 25,772 YR)</text>
            <!-- Left: Precession cone -->
            <ellipse cx="124" cy="64" rx="34" ry="11" fill="none" stroke="#B39CD0" stroke-width="1.6" stroke-dasharray="4 3"/>
            <line x1="124" y1="124" x2="154" y2="64" stroke="#35E6FF" stroke-width="2"/>
            <line x1="124" y1="124" x2="94" y2="64" stroke="rgba(179,156,208,0.45)" stroke-width="1.4" stroke-dasharray="3 3"/>
            <line x1="124" y1="168" x2="124" y2="42" stroke="rgba(255,255,255,0.22)" stroke-dasharray="2 3"/>
            <circle cx="124" cy="124" r="24" fill="#18202B" stroke="#35E6FF" stroke-width="1.5"/>
            <text x="164" y="68" fill="#35E6FF" font-family="Space Mono, monospace" font-size="9">23.44°</text>
            <text x="72" y="186" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9">Westward Equinox Drift</text>

            <!-- Right: Ecliptic orbit showing early equinox meeting -->
            <line x1="234" y1="20" x2="234" y2="195" stroke="rgba(255,255,255,0.08)"/>
            <circle cx="386" cy="116" r="66" fill="none" stroke="rgba(255,255,255,0.2)" stroke-width="1.5"/>
            <circle cx="386" cy="116" r="10" fill="#FFCF5C"/>
            <!-- Fixed distant star direction (Sidereal) -->
            <line x1="386" y1="116" x2="496" y2="116" stroke="#7FE8FF" stroke-width="1.5" stroke-dasharray="4 3"/>
            <circle cx="452" cy="116" r="4.5" fill="#7FE8FF"/>
            <text x="462" y="112" fill="#7FE8FF" font-family="Space Mono, monospace" font-size="9">Sidereal 360°</text>
            <!-- Shifted Tropical Equinox slightly earlier (clockwise) -->
            <line x1="386" y1="116" x2="466" y2="152" stroke="#FFCF5C" stroke-width="1.8"/>
            <circle cx="446" cy="143" r="4.5" fill="#FFCF5C"/>
            <text x="456" y="156" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="9">Tropical (γ)</text>
            <!-- Angle delta -->
            <text x="394" y="141" fill="#2BE38A" font-family="Space Mono, monospace" font-size="9.5">50.3″</text>
            <text x="256" y="198" fill="#EDEDED" font-family="Space Mono, monospace" font-size="9.5">ΔT = P_sid − P_trop = 20.41 min/yr</text>
        </svg>`,
        promptHtml: String.raw`<p>As the clock ticks toward midnight on December 31, our calendar resets on the <strong>tropical year</strong> (equinox to equinox), not the <strong>sidereal year</strong> ($P_{\text{sid}} = 365.25636\text{ days}$, one full $360^\circ$ orbit relative to distant stars). Luni-solar torques cause Earth's spin axis to precess westward around the ecliptic pole with period $P_{\text{prec}} = 25{,}772\text{ sidereal years}$.</p>
            <p>Calculate how many <strong>minutes</strong> earlier the Sun returns to the vernal equinox each year compared with one full sidereal orbit ($\Delta T = P_{\text{sid}} - P_{\text{trop}}$).</p>`,
        hintHtml: String.raw`Because the vernal equinox drifts westward to meet the eastward-orbiting Sun, their angular rates add: $\dfrac{1}{P_{\text{trop}}} = \dfrac{1}{P_{\text{sid}}} + \dfrac{1}{P_{\text{prec}}}$. Solve for $P_{\text{sid}} - P_{\text{trop}}$ and convert days to minutes.`,
        derivationHtml: String.raw`
            <p><strong>1. Relative Angular Frequency Relation:</strong></p>
            <p>Earth orbits eastward at $\omega_{\text{sid}} = 360^\circ / P_{\text{sid}}$, while the vernal equinox precesses westward at $\omega_{\text{prec}} = 360^\circ / P_{\text{prec}} \approx 50.29''/\text{yr}$. Therefore, the tropical period satisfies:</p>
            $$\frac{1}{P_{\text{trop}}} = \frac{1}{P_{\text{sid}}} + \frac{1}{P_{\text{prec}}} \implies P_{\text{trop}} = \frac{P_{\text{sid}}\, P_{\text{prec}}}{P_{\text{prec}} + P_{\text{sid}}}$$
            <p><strong>2. Time Difference $\Delta T = P_{\text{sid}} - P_{\text{trop}}$:</strong></p>
            <p>Expressing $P_{\text{prec}} = 25{,}772\, P_{\text{sid}}$:</p>
            $$\Delta T = P_{\text{sid}}\left(1 - \frac{25{,}772}{25{,}773}\right) = \frac{P_{\text{sid}}}{25{,}773} = \frac{365.25636\text{ days}}{25{,}773} = 0.014172\text{ days}$$
            <p>Converting to minutes ($1\text{ day} = 1440\text{ min}$):</p>
            $$\Delta T = 0.014172 \times 1440\text{ min} = \mathbf{20.41\text{ minutes}} \quad (20\text{m } 24.5\text{s})$$
            <p>Subtracting $0.01417\text{ d}$ from $365.25636\text{ d}$ recovers the exact astronomical tropical year $P_{\text{trop}} = 365.24219\text{ days}$—which is why the Gregorian calendar skips 3 leap days every 400 years.</p>`
    },

    // =========================================================================
    // NIGHT 12 — 1 JAN 2027 — HAPPY NEW YEAR + WINTER CUP 2027 REVEAL
    // =========================================================================
    {
        night: 12,
        id: 'christmas2026_night_12',
        unlockUtc: '2027-01-01T00:00:00Z',
        dateLabel: '01 Jan',
        occasion: 'Happy New Year 2027',
        title: 'First Light of 2027',
        moduleTag: 'T12 · Cosmology',
        difficulty: 'hard',
        accent: '#FFCF5C',
        answerType: 'numeric',
        answerValue: 217.5,
        tolerancePct: 0.02,
        unit: 'Myr',
        placeholder: 'e.g. 217.5',
        answerDisplay: '217.5 Myr (ΛCDM: 215.1 Myr)',
        successNote: 'Happy New Year 2027! Those Hα photons left their galaxy ~217 Myr ago—during the Late Triassic—and arrived at your detector on the first night of 2027. Winter Cup 2027 Preview unlocked below!',
        revealsWinterCup: true,
        svgDiagram: `<svg viewBox="0 0 560 215" width="100%" role="img" aria-label="Cosmological H-alpha redshift stretching from 656.28 nm to 666.12 nm across 217 million years of cosmic expansion" xmlns="http://www.w3.org/2000/svg">
            <rect width="560" height="215" rx="12" fill="#0D0F14"/>
            <defs>
                <linearGradient id="cosmoCone" x1="0" y1="0" x2="1" y2="0">
                    <stop offset="0%" stop-color="#B39CD0" stop-opacity="0.18"/>
                    <stop offset="100%" stop-color="#35E6FF" stop-opacity="0.06"/>
                </linearGradient>
            </defs>
            <text x="24" y="26" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="10.5" font-weight="700">COSMIC EXPANSION &amp; Hα LIGHT-TRAVEL TIME (z = 0.0150)</text>
            <!-- Expanding space cone -->
            <polygon points="88,92 478,56 478,166 88,130" fill="url(#cosmoCone)" stroke="rgba(255,255,255,0.12)"/>
            <!-- Distant galaxy -->
            <ellipse cx="88" cy="111" rx="18" ry="8" fill="rgba(255,193,204,0.35)" stroke="#FFC1CC" stroke-width="1.4" transform="rotate(-24 88 111)"/>
            <circle cx="88" cy="111" r="4" fill="#FFFFFF"/>
            <!-- Stretched photon wave -->
            <path d="M 112 111 Q 120 97 128 111 T 144 111 T 162 111 T 182 111 T 204 111 T 228 111 T 254 111 T 282 111 T 312 111 T 344 111 T 378 111 T 414 111 T 452 111" fill="none" stroke="#FF8C9E" stroke-width="2.2"/>
            <!-- Observatory 2027 -->
            <circle cx="478" cy="111" r="9" fill="#15161A" stroke="#FFCF5C" stroke-width="2"/>
            <circle cx="478" cy="111" r="3.5" fill="#FFCF5C"/>
            <!-- Labels -->
            <text x="36" y="152" fill="#FFC1CC" font-family="Space Mono, monospace" font-size="9.5">t_emit (−217 Myr)</text>
            <text x="36" y="166" fill="#8A94A6" font-family="Space Mono, monospace" font-size="9">λ_rest = 656.28 nm</text>
            <text x="412" y="182" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="9.5">01 JAN 2027 (a = 1)</text>
            <text x="412" y="196" fill="#35E6FF" font-family="Space Mono, monospace" font-size="9">λ_obs = 666.12 nm</text>
            <text x="194" y="196" fill="#2BE38A" font-family="Space Mono, monospace" font-size="9.5">H₀ = 67.4 km s⁻¹ Mpc⁻¹ · a_emit = 0.9852</text>
        </svg>`,
        promptHtml: String.raw`<p>To ring in <strong>January 1, 2027</strong>, an observatory spectrograph captures first light from a distant star-forming galaxy. Its bright hydrogen H$\alpha$ emission line (rest wavelength $\lambda_{\text{rest}} = 656.28\text{ nm}$) is measured at $\lambda_{\text{obs}} = 666.12\text{ nm}$.</p>
            <p>Taking the Planck Hubble constant $H_0 = 67.4\text{ km s}^{-1}\text{ Mpc}^{-1}$ ($1\text{ Mpc} = 3.08568 \times 10^{22}\text{ m}$, $1\text{ yr} = 365.25\text{ d}$), compute the photon's <strong>light-travel time $t_L$</strong> in <strong>million years ($\text{Myr}$)</strong> using the low-redshift Hubble relation $t_L \approx z/H_0$ <em>(or exact flat $\Lambda$CDM lookback time—both lie inside tolerance!)</em>.</p>`,
        hintHtml: String.raw`First compute the redshift $z = (\lambda_{\text{obs}} - \lambda_{\text{rest}})/\lambda_{\text{rest}}$, convert $H_0$ to $\text{s}^{-1}$ to find the Hubble time $t_H = 1/H_0 \approx 14.51\text{ Gyr}$, and multiply by $z$.`,
        derivationHtml: String.raw`
            <p><strong>1. Cosmological Redshift &amp; Scale Factor:</strong></p>
            $$z = \frac{\lambda_{\text{obs}} - \lambda_{\text{rest}}}{\lambda_{\text{rest}}} = \frac{666.12 - 656.28}{656.28} = \frac{9.84}{656.28} = 0.014994 \approx 0.0150$$
            <p>When these photons were emitted, the cosmic scale factor was $a = (1 + z)^{-1} = 0.9852$.</p>
            <p><strong>2. Hubble Time $t_H = 1/H_0$:</strong></p>
            $$H_0 = \frac{67.4 \times 10^{3}\text{ m s}^{-1}}{3.08568 \times 10^{22}\text{ m}} = 2.1843 \times 10^{-18}\text{ s}^{-1}$$
            $$t_H = \frac{1}{H_0} = \frac{4.5781 \times 10^{17}\text{ s}}{3.15576 \times 10^{7}\text{ s yr}^{-1}} = 14.507\text{ Gyr}$$
            <p><strong>3. Light-Travel Time (Low-$z$ Hubble vs. Exact Flat $\Lambda$CDM):</strong></p>
            $$t_L \approx \frac{z}{H_0} = 0.014994 \times 14{,}507\text{ Myr} = \mathbf{217.5\text{ Myr}}$$
            <p>Integrating the exact flat $\Lambda$CDM lookback equation ($\Omega_m = 0.315, \Omega_\Lambda = 0.685$),</p>
            $$t_L = \frac{1}{H_0}\int_0^{z}\frac{dz'}{(1+z')\sqrt{\Omega_m(1+z')^3 + \Omega_\Lambda}} = 215.1\text{ Myr}$$
            <p>Both values agree to $1.1\%$—the light arriving on New Year's night 2027 began its voyage during Earth's Late Triassic period!</p>`
    }
];

export function isNightUnlocked(nightObj, nowMs = Date.now(), previewAll = false) {
    if (previewAll) return true;
    const unlockMs = Date.parse(nightObj.unlockUtc);
    return Number.isFinite(unlockMs) && nowMs >= unlockMs;
}

export function getUnlockedNightCount(nowMs = Date.now(), previewAll = false) {
    if (previewAll) return CHRISTMAS_2026_NIGHTS.length;
    return CHRISTMAS_2026_NIGHTS.filter((n) => isNightUnlocked(n, nowMs, false)).length;
}

export function getNextLockedNight(nowMs = Date.now()) {
    for (const n of CHRISTMAS_2026_NIGHTS) {
        const unlockMs = Date.parse(n.unlockUtc);
        if (nowMs < unlockMs) {
            return { night: n, unlockMs, remainingMs: unlockMs - nowMs };
        }
    }
    return null;
}

export function getWinterBadgeTier(solvedCount) {
    const count = Math.max(0, Math.min(12, Math.floor(Number(solvedCount) || 0)));
    let earned = null;
    for (const tier of CHRISTMAS_2026_EVENT.tiers) {
        if (count >= tier.minSolved) earned = tier;
    }
    const nextTier = CHRISTMAS_2026_EVENT.tiers.find((t) => count < t.minSolved) || null;
    return { count, earned, nextTier };
}
