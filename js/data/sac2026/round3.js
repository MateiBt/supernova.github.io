// js/data/sac2026/round3.js
// SAC 2026 · Round 3 — Grand Final, The POTD War (45 MCQs · 90 min · 21 Nov 2026).
// Restored verbatim from the archived SAC 2026 exam terminal; answer keys are the
// official grader keys. Derivations are Supernova worked solutions (unofficial).
// Generated file layout — schema documented in ./schema.js.

export const ROUND_META = Object.freeze({
    "id": "SAC2026_R3",
    "round": 3,
    "title": "Grand Final — The POTD War",
    "phaseLabel": "Round 3 · Grand Final",
    "questionCount": 45,
    "durationMin": 90,
    "dateUTC": "2026-11-21",
    "status": "official",
    "scoring": "+1.0 pt per correct answer on the 45.0 pt scale (10 Easy · 20 Medium · 15 Hard) · no negative marking · ties broken by the average difficulty weight (TB) of solved problems",
    "note": "Sat on Saturday 21 Nov 2026 across Windows A & B by 15 finalist entries. Official standings are published on the Competitions page.",
    "variantLabels": {
        "main": "Grand Final Paper"
    },
    "defaultVariant": "main"
});

/** @type {ReadonlyArray<import('./schema.js').SacConstant>} Official constants sheet for this paper. */
export const CONSTANTS = Object.freeze([
    {
        "value": "$G = 6.67\\times10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}$"
    },
    {
        "value": "$GM_\\odot = 1.327\\times10^{20}\\ \\mathrm{m^3\\,s^{-2}}$"
    },
    {
        "value": "$c = 3.00\\times10^8\\ \\mathrm{m/s}$"
    },
    {
        "value": "$M_E = 5.97\\times10^{24}\\ \\mathrm{kg}$"
    },
    {
        "value": "$R_E = 6.40\\times10^6\\ \\mathrm{m}$"
    },
    {
        "value": "$M_\\odot = 1.99\\times10^{30}\\ \\mathrm{kg}$"
    },
    {
        "value": "$R_\\odot = 6.96\\times10^8\\ \\mathrm{m}$"
    },
    {
        "value": "$L_\\odot = 3.83\\times10^{26}\\ \\mathrm{W}$"
    },
    {
        "value": "$1\\ \\mathrm{AU} = 1.496\\times10^{11}\\ \\mathrm{m}$"
    },
    {
        "value": "$1\\ \\mathrm{pc} = 3.086\\times10^{16}\\ \\mathrm{m}$"
    },
    {
        "value": "$1\\ \\mathrm{yr} = 3.156\\times10^7\\ \\mathrm{s}$"
    },
    {
        "value": "$g_0 = 9.80\\ \\mathrm{m/s^2}$"
    },
    {
        "value": "$v_{\\mathrm{esc},\\oplus} = 11.2\\ \\mathrm{km/s}$"
    },
    {
        "value": "$\\sigma_T = 6.65\\times10^{-29}\\ \\mathrm{m^2}$"
    },
    {
        "value": "$m_p = 1.67\\times10^{-27}\\ \\mathrm{kg}$"
    },
    {
        "value": "$H_0 = 70\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}$"
    },
    {
        "value": "$1/H_0 = 13.97\\ \\mathrm{Gyr}$"
    },
    {
        "value": "$c/H_0 = 4283\\ \\mathrm{Mpc}$"
    },
    {
        "value": "$k_B = 1.380649\\times10^{-23}\\ \\mathrm{J/K}$"
    },
    {
        "value": "$m_H = 1.67356\\times10^{-27}\\ \\mathrm{kg}$"
    }
]);

/** @type {import('./schema.js').SacQuestion[]} */
const PAPER_MAIN = [
    {
        "id": "R3-Q1",
        "n": 1,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Kepler's Laws",
        "difficulty": "easy",
        "weight": 1.5,
        "lore": "",
        "statement": "An asteroid orbits the Sun with a semi-major axis of 4 Astronomical Units (AU). Calculate its orbital period in Earth years.",
        "options": [
            "2 years",
            "4 years",
            "8 years",
            "16 years"
        ],
        "answer": "C",
        "derivation": "<p>By Kepler's third law in Solar System units ($T$ in years, $a$ in AU):</p>$$T = a^{3/2} = 4^{3/2} = 8\\ \\mathrm{years}.$$<p><strong>Answer: (C)</strong> $8\\ \\mathrm{years}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q2",
        "n": 2,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Kepler's Laws",
        "difficulty": "easy",
        "weight": 1.5,
        "lore": "",
        "statement": "A comet has an orbital period around the Sun of 27 years. Calculate the semi-major axis of its orbit in AU.",
        "options": [
            "3 AU",
            "9 AU",
            "18 AU",
            "81 AU"
        ],
        "answer": "B",
        "derivation": "<p>Invert Kepler's third law ($a^3 = T^2$):</p>$$a = T^{2/3} = 27^{2/3} = 3^2 = 9\\ \\mathrm{AU}.$$<p><strong>Answer: (B)</strong> $9\\ \\mathrm{AU}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q3",
        "n": 3,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Elliptical Orbits",
        "difficulty": "easy",
        "weight": 1.5,
        "lore": "",
        "statement": "A dwarf planet has a semi-major axis of 40 AU and an orbital eccentricity of 0.2. Calculate its closest distance to the Sun (perihelion) in AU.",
        "options": [
            "8 AU",
            "32 AU",
            "40 AU",
            "48 AU"
        ],
        "answer": "B",
        "derivation": "<p>Perihelion distance of an ellipse with semi-major axis $a$ and eccentricity $e$:</p>$$q = a(1 - e) = 40(1 - 0.2) = 32\\ \\mathrm{AU}.$$<p><strong>Answer: (B)</strong> $32\\ \\mathrm{AU}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q4",
        "n": 4,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Elliptical Orbits",
        "difficulty": "easy",
        "weight": 1.5,
        "lore": "",
        "statement": "Using the same dwarf planet from the previous problem ($a = 40\\ \\mathrm{AU}$, $e = 0.2$), calculate its furthest distance from the Sun (aphelion) in AU.",
        "options": [
            "32 AU",
            "40 AU",
            "48 AU",
            "80 AU"
        ],
        "answer": "C",
        "derivation": "<p>Aphelion distance of an ellipse:</p>$$Q = a(1 + e) = 40(1 + 0.2) = 48\\ \\mathrm{AU}.$$<p><strong>Answer: (C)</strong> $48\\ \\mathrm{AU}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q5",
        "n": 5,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Escape Velocity",
        "difficulty": "easy",
        "weight": 2,
        "lore": "",
        "statement": "Planet X has 4 times the mass of Earth, but the exact same radius. By what factor is the escape velocity of Planet X greater than Earth's escape velocity?",
        "options": [
            "0.5",
            "2",
            "4",
            "16"
        ],
        "answer": "B",
        "derivation": "<p>Escape velocity scales as $v_{\\mathrm{esc}} = \\sqrt{2GM/R} \\propto \\sqrt{M/R}$. With $M_X = 4M_E$ and $R_X = R_E$:</p>$$\\frac{v_{\\mathrm{esc},X}}{v_{\\mathrm{esc},E}} = \\sqrt{4} = 2.$$<p><strong>Answer: (B)</strong> $2$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q6",
        "n": 6,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Gravitation",
        "difficulty": "easy",
        "weight": 1.5,
        "lore": "",
        "statement": "The distance between two asteroids floating in deep space is doubled. By what factor does the gravitational force between them change?",
        "options": [
            "$1/4$",
            "$1/2$",
            "$2$",
            "$4$"
        ],
        "answer": "A",
        "derivation": "<p>Newtonian gravity follows the inverse-square law $F \\propto 1/r^2$. Doubling $r$ changes $F$ by a factor of:</p>$$\\frac{1}{2^2} = \\frac{1}{4}.$$<p><strong>Answer: (A)</strong> $1/4$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q7",
        "n": 7,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "easy",
        "weight": 2,
        "lore": "",
        "statement": "A star has a right ascension of $5\\,\\mathrm{h}\\,30\\,\\mathrm{min}$. At a certain moment, the local sidereal time is $8\\,\\mathrm{h}\\,00\\,\\mathrm{min}$. Calculate the hour angle of the star.",
        "options": [
            "$-2\\,\\mathrm{h}\\,30\\,\\mathrm{min}$",
            "$+1\\,\\mathrm{h}\\,30\\,\\mathrm{min}$",
            "$+2\\,\\mathrm{h}\\,30\\,\\mathrm{min}$",
            "$+13\\,\\mathrm{h}\\,30\\,\\mathrm{min}$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Hour angle:</strong> $H = \\mathrm{LST} - \\alpha$.</p>$$H = 8\\,\\mathrm{h}\\,00\\,\\mathrm{min} - 5\\,\\mathrm{h}\\,30\\,\\mathrm{min} = +2\\,\\mathrm{h}\\,30\\,\\mathrm{min}.$$<p><strong>Answer: (C)</strong> $+2\\,\\mathrm{h}\\,30\\,\\mathrm{min}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q8",
        "n": 8,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "easy",
        "weight": 2,
        "lore": "",
        "statement": "An observer is located at geographic latitude $\\phi = +40^\\circ$ (North). A star has declination $\\delta = +10^\\circ$ and is crossing the local meridian. Calculate the altitude of the star above the southern horizon at that moment.",
        "options": [
            "$30^\\circ$",
            "$40^\\circ$",
            "$50^\\circ$",
            "$60^\\circ$"
        ],
        "answer": "D",
        "derivation": "<p>At upper culmination south of the zenith ($\\delta < \\phi$), zenith distance is $z = \\phi - \\delta = 40^\\circ - 10^\\circ = 30^\\circ$:</p>$$h = 90^\\circ - z = 90^\\circ - 30^\\circ = 60^\\circ.$$<p><strong>Answer: (D)</strong> $60^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q9",
        "n": 9,
        "part": "Part I · Fundamentals",
        "module": "T4",
        "topic": "Distance Modulus",
        "difficulty": "easy",
        "weight": 2,
        "lore": "",
        "statement": "A star has an apparent magnitude of $m = 10$ and an absolute magnitude of $M = 5$. Calculate its distance from Earth in parsecs, neglecting interstellar extinction.",
        "options": [
            "10 pc",
            "50 pc",
            "100 pc",
            "1,000 pc"
        ],
        "answer": "C",
        "derivation": "<p>Invert the distance modulus $m - M = 5\\log_{10}(d/10\\ \\mathrm{pc})$:</p>$$d = 10\\ \\mathrm{pc} \\times 10^{(10 - 5)/5} = 10 \\times 10^1 = 100\\ \\mathrm{pc}.$$<p><strong>Answer: (C)</strong> $100\\ \\mathrm{pc}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q10",
        "n": 10,
        "part": "Part I · Fundamentals",
        "module": "T3",
        "topic": "Telescopes & Optics",
        "difficulty": "easy",
        "weight": 2,
        "lore": "",
        "statement": "An amateur astronomer is using a telescope with an objective focal length of 1200 mm and an eyepiece with a focal length of 10 mm. Calculate the magnification of the telescope.",
        "options": [
            "$12\\times$",
            "$120\\times$",
            "$1{,}210\\times$",
            "$12{,}000\\times$"
        ],
        "answer": "B",
        "derivation": "<p>Angular magnification of a telescope is the ratio of objective to eyepiece focal length:</p>$$M = \\frac{f_{\\mathrm{obj}}}{f_{\\mathrm{eye}}} = \\frac{1200\\ \\mathrm{mm}}{10\\ \\mathrm{mm}} = 120\\times.$$<p><strong>Answer: (B)</strong> $120\\times$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q11",
        "n": 11,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Kepler's Laws",
        "difficulty": "medium",
        "weight": 3,
        "lore": "",
        "statement": "A comet is observed orbiting the Sun. Its closest approach (perihelion) is 0.5 AU, and its furthest distance (aphelion) is 17.5 AU. Calculate the orbital period of this comet in years.",
        "options": [
            "4.3 years",
            "18.0 years",
            "27.0 years",
            "76.4 years"
        ],
        "answer": "C",
        "derivation": "<p>The semi-major axis is the average of perihelion and aphelion: $a = \\frac{0.5 + 17.5}{2} = 9.0\\ \\mathrm{AU}$. By Kepler's third law:</p>$$T = a^{3/2} = 9^{3/2} = 27.0\\ \\mathrm{years}.$$<p><strong>Answer: (C)</strong> $27.0\\ \\mathrm{years}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q12",
        "n": 12,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Escape Velocity",
        "difficulty": "medium",
        "weight": 3,
        "lore": "",
        "statement": "A newly discovered rocky exoplanet has the exact same average uniform density as Earth, but its radius is twice as large as Earth's. Assuming Earth's escape velocity is 11.2 km/s, calculate the escape velocity of this exoplanet.",
        "options": [
            "7.9 km/s",
            "15.8 km/s",
            "22.4 km/s",
            "44.8 km/s"
        ],
        "answer": "C",
        "derivation": "<p>For uniform density $\\rho$, $M = \\frac{4}{3}\\pi R^3\\rho$, so $v_{\\mathrm{esc}} = \\sqrt{\\frac{2GM}{R}} = R\\sqrt{\\frac{8\\pi G\\rho}{3}} \\propto R$.</p><p>Doubling the radius doubles the escape speed: $v_{\\mathrm{esc}} = 2 \\times 11.2 = 22.4\\ \\mathrm{km/s}$.</p><p><strong>Answer: (C)</strong> $22.4\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q13",
        "n": 13,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Hohmann Transfer",
        "difficulty": "medium",
        "weight": 3.5,
        "lore": "",
        "statement": "A satellite in a circular low-Earth orbit with a radius of 7,000 km transfers to a higher circular orbit with a radius of 35,000 km via an elliptical Hohmann transfer orbit. Calculate the semi-major axis and the eccentricity of this transfer orbit.",
        "options": [
            "$a = 21{,}000\\ \\mathrm{km},\\ e = 0.200$",
            "$a = 21{,}000\\ \\mathrm{km},\\ e = 0.667$",
            "$a = 28{,}000\\ \\mathrm{km},\\ e = 0.667$",
            "$a = 42{,}000\\ \\mathrm{km},\\ e = 0.800$"
        ],
        "answer": "B",
        "derivation": "<p>With $r_p = 7{,}000\\ \\mathrm{km}$ and $r_a = 35{,}000\\ \\mathrm{km}$:</p>$$a = \\frac{r_p + r_a}{2} = \\frac{7{,}000 + 35{,}000}{2} = 21{,}000\\ \\mathrm{km}, \\qquad e = \\frac{r_a - r_p}{r_a + r_p} = \\frac{28{,}000}{42{,}000} = \\frac{2}{3} \\approx 0.667.$$<p><strong>Answer: (B)</strong> $a = 21{,}000\\ \\mathrm{km},\\ e = 0.667$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q14",
        "n": 14,
        "part": "Part II · Intermediate",
        "module": "T4",
        "topic": "Binary Stars",
        "difficulty": "medium",
        "weight": 3.5,
        "lore": "",
        "statement": "Two stars in a circular binary system orbit their common centre of mass with a period of 5 years. The distance between the two stars is a constant 10 AU. If Star A is 3 times more massive than Star B, calculate their individual masses in solar masses ($M_\\odot$).",
        "options": [
            "$M_A = 3M_\\odot,\\ M_B = 1M_\\odot$",
            "$M_A = 10M_\\odot,\\ M_B = 30M_\\odot$",
            "$M_A = 30M_\\odot,\\ M_B = 10M_\\odot$",
            "$M_A = 75M_\\odot,\\ M_B = 25M_\\odot$"
        ],
        "answer": "C",
        "derivation": "<p>By Kepler's third law in Solar units ($a = 10\\ \\mathrm{AU}$, $T = 5\\ \\mathrm{yr}$):</p>$$M_A + M_B = \\frac{a^3}{T^2} = \\frac{10^3}{5^2} = 40\\,M_\\odot.$$<p>Since $M_A = 3M_B$, we have $4M_B = 40\\,M_\\odot \\implies M_B = 10\\,M_\\odot$ and $M_A = 30\\,M_\\odot$.</p><p><strong>Answer: (C)</strong> $M_A = 30M_\\odot,\\ M_B = 10M_\\odot$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q15",
        "n": 15,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Kepler's Third Law",
        "difficulty": "medium",
        "weight": 3.5,
        "lore": "",
        "statement": "A moon orbits a gas giant exoplanet with a period of 10 days at an orbital radius of 1,000,000 km. Our Moon orbits Earth at an average distance of 400,000 km with a period of 27 days. Calculate the approximate mass of the gas giant in Earth masses.",
        "options": [
            "2.1 Earth masses",
            "6.8 Earth masses",
            "42.2 Earth masses",
            "114 Earth masses"
        ],
        "answer": "D",
        "derivation": "<p>By Kepler's third law, $M \\propto r^3 / T^2$. Taking the ratio to the Earth–Moon system:</p>$$\\frac{M_p}{M_E} = \\left(\\frac{1{,}000{,}000}{400{,}000}\\right)^3\\left(\\frac{27}{10}\\right)^2 = (2.5)^3(2.7)^2 = 15.625 \\times 7.29 \\approx 113.9 \\approx 114\\,M_E.$$<p><strong>Answer: (D)</strong> $114$ Earth masses.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q16",
        "n": 16,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Tidal Forces & Roche Limit",
        "difficulty": "medium",
        "weight": 4,
        "lore": "",
        "statement": "A fluid-like icy moon with a density of $1{,}000\\,\\mathrm{kg/m^3}$ is spiraling toward a gas giant with a density of $5{,}000\\,\\mathrm{kg/m^3}$ and a radius of 10,000 km. Calculate the Roche limit at which the moon will be torn apart.",
        "options": [
            "14,270 km",
            "41,720 km",
            "54,560 km",
            "122,000 km"
        ],
        "answer": "B",
        "derivation": "<p>For a fluid satellite, the Roche limit is $d_R \\approx 2.44\\,R_p\\left(\\frac{\\rho_p}{\\rho_m}\\right)^{1/3}$:</p>$$d_R \\approx 2.44(10{,}000\\ \\mathrm{km})\\left(\\frac{5{,}000}{1{,}000}\\right)^{1/3} = 24{,}400 \\times 5^{1/3} \\approx 41{,}720\\ \\mathrm{km}.$$<p><strong>Answer: (B)</strong> $41{,}720\\ \\mathrm{km}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q17",
        "n": 17,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Energy Conservation",
        "difficulty": "medium",
        "weight": 3.5,
        "lore": "",
        "statement": "A 100 kg meteoroid starts essentially at rest at a distance of $3R_E$ from the centre of Earth and falls inward under gravity. Neglecting air resistance, calculate its velocity just before hitting Earth's surface ($1R_E$).",
        "options": [
            "7.92 km/s",
            "9.14 km/s",
            "11.20 km/s",
            "15.84 km/s"
        ],
        "answer": "B",
        "derivation": "<p>By conservation of mechanical energy from rest at $3R_E$ to $R_E$:</p>$$\\frac{1}{2}v^2 = GM_E\\left(\\frac{1}{R_E} - \\frac{1}{3R_E}\\right) = \\frac{2}{3}\\frac{GM_E}{R_E} \\implies v = v_{\\mathrm{esc},\\oplus}\\sqrt{\\frac{2}{3}} = 11.2\\sqrt{\\frac{2}{3}} \\approx 9.14\\ \\mathrm{km/s}.$$<p><strong>Answer: (B)</strong> $9.14\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q18",
        "n": 18,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Synodic Period",
        "difficulty": "medium",
        "weight": 3.5,
        "lore": "",
        "statement": "Mars has a sidereal orbital period around the Sun of 687 days, while Earth has a sidereal period of 365 days. Calculate the synodic period between consecutive oppositions of Mars as seen from Earth.",
        "options": [
            "238 days",
            "322 days",
            "526 days",
            "779 days"
        ],
        "answer": "D",
        "derivation": "<p><strong>Synodic period for superior planet Mars:</strong></p>$$\\frac{1}{S} = \\frac{1}{T_E} - \\frac{1}{T_M} = \\frac{1}{365} - \\frac{1}{687} = \\frac{322}{250{,}755} \\implies S \\approx 779\\ \\mathrm{days}.$$<p><strong>Answer: (D)</strong> $779$ days.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q19",
        "n": 19,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Angular Momentum Conservation",
        "difficulty": "medium",
        "weight": 3.5,
        "lore": "",
        "statement": "A spacecraft is in an elliptical orbit around Earth. At perigee (7,000 km from Earth's centre), its orbital velocity is 9.24 km/s. Calculate its velocity when it reaches apogee at 21,000 km from Earth's centre.",
        "options": [
            "1.03 km/s",
            "3.08 km/s",
            "5.33 km/s",
            "27.7 km/s"
        ],
        "answer": "B",
        "derivation": "<p>At apsides, velocity is perpendicular to the radius vector, so angular momentum conservation gives $r_p v_p = r_a v_a$:</p>$$v_a = v_p\\frac{r_p}{r_a} = 9.24\\times\\frac{7{,}000}{21{,}000} = 3.08\\ \\mathrm{km/s}.$$<p><strong>Answer: (B)</strong> $3.08\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q20",
        "n": 20,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Vis-Viva Equation",
        "difficulty": "medium",
        "weight": 4,
        "lore": "",
        "statement": "A probe orbits the Sun along an elliptical path with a semi-major axis of $a = 2.5\\ \\mathrm{AU}$. Given that Earth's circular orbital speed at 1 AU is $v_\\oplus \\approx 30\\ \\mathrm{km/s}$, calculate the probe's orbital speed when it passes through a heliocentric distance of $r = 1.0\\ \\mathrm{AU}$.",
        "options": [
            "19.0 km/s",
            "30.0 km/s",
            "37.9 km/s",
            "42.4 km/s"
        ],
        "answer": "C",
        "derivation": "<p>By the vis-viva equation normalized to Earth's circular speed ($v_\\oplus = \\sqrt{GM_\\odot/1\\ \\mathrm{AU}} \\approx 30\\ \\mathrm{km/s}$):</p>$$v = v_\\oplus\\sqrt{\\frac{2}{r/\\mathrm{AU}} - \\frac{1}{a/\\mathrm{AU}}} = 30\\sqrt{2 - \\frac{1}{2.5}} = 30\\sqrt{1.6} \\approx 37.9\\ \\mathrm{km/s}.$$<p><strong>Answer: (C)</strong> $37.9\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q21",
        "n": 21,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Two-Body Barycentre",
        "difficulty": "medium",
        "weight": 3.5,
        "lore": "",
        "statement": "A star of mass $M_1 = 2.0M_\\odot$ and an exoplanet of mass $M_2 = 0.005M_\\odot$ orbit their common barycentre in circular paths separated by a constant distance of $d = 4.01\\ \\mathrm{AU}$. Calculate the distance from the centre of the star to the system's barycentre.",
        "options": [
            "0.005 AU",
            "0.010 AU",
            "0.020 AU",
            "2.005 AU"
        ],
        "answer": "B",
        "derivation": "<p>The barycentre lies at distance $r_1$ from $M_1$ satisfying $M_1 r_1 = M_2 (d - r_1)$:</p>$$r_1 = d\\,\\frac{M_2}{M_1 + M_2} = 4.01\\times\\frac{0.005}{2.0 + 0.005} = 4.01\\times\\frac{0.005}{2.005} = 0.010\\ \\mathrm{AU}.$$<p><strong>Answer: (B)</strong> $0.010\\ \\mathrm{AU}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q22",
        "n": 22,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Orbital Mechanics",
        "difficulty": "medium",
        "weight": 4,
        "lore": "",
        "statement": "A spherical planet has a surface gravitational acceleration of $g_p = 4.9\\,\\mathrm{m/s^2}$ (half of Earth's) and a radius twice that of Earth ($R_p = 2R_E$). A small satellite orbits just above the planet's surface ($r \\approx R_p$). Given that a low-Earth satellite at $r \\approx R_E$ has an orbital period of 84 minutes, calculate the orbital period of this satellite.",
        "options": [
            "84 min",
            "119 min",
            "168 min",
            "238 min"
        ],
        "answer": "C",
        "derivation": "<p>For a skimming circular orbit, $v^2/R = g \\implies T = 2\\pi\\sqrt{R/g}$. Taking the ratio to a low-Earth satellite:</p>$$\\frac{T_p}{T_E} = \\sqrt{\\frac{R_p/R_E}{g_p/g_E}} = \\sqrt{\\frac{2}{1/2}} = 2 \\implies T_p = 2\\times 84 = 168\\ \\mathrm{min}.$$<p><strong>Answer: (C)</strong> $168\\ \\mathrm{min}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q23",
        "n": 23,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "medium",
        "weight": 4,
        "lore": "",
        "statement": "An observer is located at the equator ($\\phi = 0^\\circ$). A star has equatorial coordinates $\\alpha = 14\\,\\mathrm{h}\\,00\\,\\mathrm{min}$ and $\\delta = +10^\\circ$. If the local sidereal time is $08\\,\\mathrm{h}\\,00\\,\\mathrm{min}$, calculate the time remaining until the star crosses the local meridian and its altitude above the northern horizon at transit.",
        "options": [
            "6 hours, $h = 10^\\circ$",
            "6 hours, $h = 80^\\circ$",
            "18 hours, $h = 10^\\circ$",
            "18 hours, $h = 80^\\circ$"
        ],
        "answer": "B",
        "derivation": "<p>The star crosses the meridian when $\\mathrm{LST} = \\alpha = 14\\,\\mathrm{h}\\,00\\,\\mathrm{min}$, which is $14 - 8 = 6\\ \\mathrm{hours}$ later.</p><p>At the equator ($\\phi = 0^\\circ$), a star at $\\delta = +10^\\circ$ transits $10^\\circ$ north of the zenith, so its altitude above the northern horizon is $h = 90^\\circ - 10^\\circ = 80^\\circ$.</p><p><strong>Answer: (B)</strong> $6$ hours, $h = 80^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q24",
        "n": 24,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Circumpolar Stars",
        "difficulty": "medium",
        "weight": 4,
        "lore": "",
        "statement": "An observer sets up a telescope at geographic latitude $\\phi = +55^\\circ$ (North). Calculate the minimum declination a star must have to be circumpolar, and its altitude when it reaches lower culmination if it lies exactly on this boundary.",
        "options": [
            "$\\delta = +35^\\circ,\\ h = 0^\\circ$",
            "$\\delta = +35^\\circ,\\ h = 20^\\circ$",
            "$\\delta = +55^\\circ,\\ h = 0^\\circ$",
            "$\\delta = +55^\\circ,\\ h = 20^\\circ$"
        ],
        "answer": "A",
        "derivation": "<p>A northern star is circumpolar when its lower-culmination altitude $h_{\\mathrm{low}} = \\delta + \\phi - 90^\\circ \\ge 0^\\circ$:</p>$$\\delta_{\\min} = 90^\\circ - \\phi = 90^\\circ - 55^\\circ = +35^\\circ,$$<p>and a star right on this boundary grazes the northern horizon at lower culmination ($h = 0^\\circ$).</p><p><strong>Answer: (A)</strong> $\\delta = +35^\\circ,\\ h = 0^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q25",
        "n": 25,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Precession of the Equinoxes",
        "difficulty": "medium",
        "weight": 4,
        "lore": "",
        "statement": "Earth's axial precession causes the vernal equinox to shift along the ecliptic by approximately 50.3 arcseconds per year. Calculate the time required for the coordinates of stars along the ecliptic to shift by 1 hour of right ascension ($15^\\circ$).",
        "options": [
            "17.9 years",
            "71.6 years",
            "1,074 years",
            "25,765 years"
        ],
        "answer": "C",
        "derivation": "<p>Convert $15^\\circ$ to arcseconds: $15 \\times 3600'' = 54{,}000''$. Dividing by the precession rate $50.3''/\\mathrm{yr}$:</p>$$t = \\frac{54{,}000''}{50.3''/\\mathrm{yr}} \\approx 1{,}074\\ \\mathrm{years}.$$<p><strong>Answer: (C)</strong> $1{,}074\\ \\mathrm{years}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q26",
        "n": 26,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Culmination Geometry",
        "difficulty": "medium",
        "weight": 4.5,
        "lore": "",
        "statement": "From a northern observatory at latitude $\\phi = +48^\\circ$, a circumpolar star reaches an altitude of $72^\\circ$ above the northern horizon at upper culmination. Calculate the star's declination $\\delta$ and its altitude at lower culmination.",
        "options": [
            "$\\delta = +66^\\circ,\\ h = 24^\\circ$",
            "$\\delta = +66^\\circ,\\ h = 30^\\circ$",
            "$\\delta = +72^\\circ,\\ h = 24^\\circ$",
            "$\\delta = +72^\\circ,\\ h = 30^\\circ$"
        ],
        "answer": "A",
        "derivation": "<p>A circumpolar star culminating above the northern horizon ($\\delta > \\phi$) has upper altitude $h_u = 90^\\circ - (\\delta - \\phi) = 72^\\circ$:</p>$$\\delta = \\phi + (90^\\circ - h_u) = 48^\\circ + 18^\\circ = +66^\\circ.$$<p>Its lower-culmination altitude is $h_l = \\delta + \\phi - 90^\\circ = 66^\\circ + 48^\\circ - 90^\\circ = 24^\\circ$.</p><p><strong>Answer: (A)</strong> $\\delta = +66^\\circ,\\ h = 24^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q27",
        "n": 27,
        "part": "Part II · Intermediate",
        "module": "T2",
        "topic": "Photometry & Flux Ratio",
        "difficulty": "medium",
        "weight": 4,
        "lore": "",
        "statement": "Star A and Star B have the exact same absolute magnitude ($M = +2.0$). Star A is located 10 pc away and has an apparent magnitude of $+2.0$, whereas Star B has an apparent magnitude of $+7.0$. Calculate the distance to Star B and the flux ratio $F_A/F_B$.",
        "options": [
            "$d_B = 50\\ \\mathrm{pc},\\ F_A/F_B = 25$",
            "$d_B = 100\\ \\mathrm{pc},\\ F_A/F_B = 10$",
            "$d_B = 100\\ \\mathrm{pc},\\ F_A/F_B = 100$",
            "$d_B = 1{,}000\\ \\mathrm{pc},\\ F_A/F_B = 100$"
        ],
        "answer": "C",
        "derivation": "<p>For Star B, $m_B - M = 7.0 - 2.0 = 5.0$, so $d_B = 10\\times 10^{5/5} = 100\\ \\mathrm{pc}$. By Pogson's law (or inverse-square law, since $d_B = 10 d_A$):</p>$$\\frac{F_A}{F_B} = 10^{0.4(m_B - m_A)} = 10^{0.4(5.0)} = 100.$$<p><strong>Answer: (C)</strong> $d_B = 100\\ \\mathrm{pc},\\ F_A/F_B = 100$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q28",
        "n": 28,
        "part": "Part II · Intermediate",
        "module": "T3",
        "topic": "Diffraction & Radio Telescopes",
        "difficulty": "medium",
        "weight": 4.5,
        "lore": "",
        "statement": "A space telescope observes at a wavelength of 500 nm ($5\\times10^{-7}\\ \\mathrm{m}$) using a primary mirror of diameter 2.4 m. A radio telescope on Earth observes at a wavelength of 21 cm (0.21 m). Calculate the required diameter of the radio telescope in kilometres to achieve the exact same angular resolution as the optical telescope.",
        "options": [
            "1.01 km",
            "175 km",
            "1,008 km",
            "100,800 km"
        ],
        "answer": "C",
        "derivation": "<p>Matching the diffraction limit $\\theta \\propto \\lambda/D$ requires $D_{\\mathrm{radio}}/\\lambda_{\\mathrm{radio}} = D_{\\mathrm{opt}}/\\lambda_{\\mathrm{opt}}$:</p>$$D_{\\mathrm{radio}} = 2.4\\ \\mathrm{m}\\times\\frac{0.21\\ \\mathrm{m}}{5\\times 10^{-7}\\ \\mathrm{m}} = 1.008\\times 10^6\\ \\mathrm{m} = 1{,}008\\ \\mathrm{km}.$$<p><strong>Answer: (C)</strong> $1{,}008\\ \\mathrm{km}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q29",
        "n": 29,
        "part": "Part II · Intermediate",
        "module": "T3",
        "topic": "CCD Signal-to-Noise",
        "difficulty": "medium",
        "weight": 4.5,
        "lore": "",
        "statement": "During an observation of a galaxy, a detector records 10,000 source photons and 100 sky-background photons in a given aperture. Assuming zero read noise and dark current, calculate the signal-to-noise ratio $\\left(\\mathrm{SNR} = \\frac{\\mathrm{Signal}}{\\sqrt{\\mathrm{Signal} + \\mathrm{Background}}}\\right)$ and the exposure-time multiplier needed to double this SNR.",
        "options": [
            "$\\mathrm{SNR} \\approx 99.5$, $2\\times$ longer",
            "$\\mathrm{SNR} \\approx 99.5$, $4\\times$ longer",
            "$\\mathrm{SNR} = 100$, $2\\times$ longer",
            "$\\mathrm{SNR} = 1{,}000$, $4\\times$ longer"
        ],
        "answer": "B",
        "derivation": "<p>Evaluate the photon-limited SNR:</p>$$\\mathrm{SNR} = \\frac{10{,}000}{\\sqrt{10{,}000 + 100}} = \\frac{10{,}000}{\\sqrt{10{,}100}} \\approx 99.5.$$<p>Because both signal and background scale linearly with exposure time $t$, $\\mathrm{SNR} \\propto t/\\sqrt{t} = \\sqrt{t}$, so doubling SNR requires $2^2 = 4\\times$ longer exposure.</p><p><strong>Answer: (B)</strong> $\\mathrm{SNR} \\approx 99.5$, $4\\times$ longer.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q30",
        "n": 30,
        "part": "Part II · Intermediate",
        "module": "T6",
        "topic": "Interstellar Extinction",
        "difficulty": "medium",
        "weight": 5,
        "lore": "",
        "statement": "A star has an absolute magnitude of $M = +1.0$ and an apparent magnitude of $m = +12.0$. Interstellar dust along the line of sight produces $A_V = 1.0\\ \\mathrm{mag}$ of visual extinction. Calculate the true distance $d$ to the star and the factor by which its distance would have been overestimated if extinction had been ignored.",
        "options": [
            "$d = 1{,}000\\ \\mathrm{pc}$, overestimated by $1.58\\times$",
            "$d = 1{,}000\\ \\mathrm{pc}$, overestimated by $2.51\\times$",
            "$d = 1{,}585\\ \\mathrm{pc}$, overestimated by $1.58\\times$",
            "$d = 1{,}585\\ \\mathrm{pc}$, overestimated by $2.51\\times$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — True distance with extinction:</strong> $m - M - A_V = 12.0 - 1.0 - 1.0 = 10.0$:</p>$$d = 10\\times 10^{10.0/5} = 1{,}000\\ \\mathrm{pc}.$$<p><strong>Step 2 — Overestimation factor if $A_V$ is ignored:</strong> $d_{\\mathrm{app}}/d = 10^{A_V/5} = 10^{1.0/5} = 10^{0.2} \\approx 1.58\\times$.</p><p><strong>Answer: (A)</strong> $d = 1{,}000\\ \\mathrm{pc}$, overestimated by $1.58\\times$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q31",
        "n": 31,
        "part": "Part III · Act I: Round Two",
        "module": "T11",
        "topic": "Relativistic Jets",
        "difficulty": "hard",
        "weight": 7,
        "lore": "<strong>Prologue — The Gods Grow Bored:</strong> Far above the wreckage of the POTD War, Mihai, Albert and Matei, the three primordial gods of Theory, Time and Creation, watched the last sparks fade. Alex had defeated the Shadow Observer, and the silence that followed was intolerably dull. <em>\"A war without a worthy enemy is just a lecture,\"</em> sighed Albert. Matei reached into the empty pocket universe and pulled the Shadow Observer back into existence. Mihai rewrote the laws that had bound him. This time, the enemy returned colder, stronger, and armed with phenomena that made entire star systems tremble.<br><br><strong>Act I — Round Two:</strong> Alex and Robert met the reborn Shadow Observer head-on. Their first task was to understand the physics of the weapons bearing down on them.<br><em>A plasma knot races down one of the Shadow Observer's jets. Alex measures an apparent transverse speed of $\\beta_{\\mathrm{app}} = 7.00$, while spectroscopy and variability give a Doppler factor $\\delta = 2.50$. Robert warns that neither quantity is the plasma's true speed.</em>",
        "statement": "<strong>The Relativistic Lance.</strong><br>For a jet moving at speed $\\beta c$ at angle $\\theta$ to the line of sight,$$\\beta_{\\mathrm{app}} = \\frac{\\beta\\sin\\theta}{1 - \\beta\\cos\\theta}, \\qquad \\delta = \\frac{1}{\\Gamma(1 - \\beta\\cos\\theta)}, \\qquad \\Gamma = (1 - \\beta^2)^{-1/2}.$$<strong>What are the bulk Lorentz factor and viewing angle?</strong>",
        "options": [
            "$\\Gamma = 8.75,\\quad \\theta = 19.3^\\circ$",
            "$\\Gamma = 11.25,\\quad \\theta = 14.47^\\circ$",
            "$\\Gamma = 11.25,\\quad \\theta = 75.53^\\circ$",
            "$\\Gamma = 15.75,\\quad \\theta = 7.20^\\circ$"
        ],
        "answer": "B",
        "derivation": "<p>From $\\beta_{\\mathrm{app}} = \\frac{\\beta\\sin\\theta}{1 - \\beta\\cos\\theta} = \\Gamma\\delta\\beta\\sin\\theta$ and $1 - \\beta\\cos\\theta = (\\Gamma\\delta)^{-1}$, eliminate $\\theta$ via $\\sin^2\\theta + \\cos^2\\theta = 1$:</p>$$\\Gamma = \\frac{\\beta_{\\mathrm{app}}^2 + \\delta^2 + 1}{2\\delta} = \\frac{7.00^2 + 2.50^2 + 1}{2(2.50)} = \\frac{56.25}{5.00} = 11.25.$$<p>Then $\\beta = \\sqrt{1 - \\Gamma^{-2}} \\approx 0.99604$, and:</p>$$\\sin\\theta = \\frac{\\beta_{\\mathrm{app}}}{\\Gamma\\delta\\beta} = \\frac{7.00}{(11.25)(2.50)(0.99604)} \\approx 0.24988 \\implies \\theta \\approx 14.47^\\circ$$<p>(acute since $\\cos\\theta = (1 - (\\Gamma\\delta)^{-1})/\\beta > 0$).</p><p><strong>Answer: (B)</strong> $\\Gamma = 11.25,\\ \\theta = 14.47^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q32",
        "n": 32,
        "part": "Part III · Act I: Round Two",
        "module": "T1",
        "topic": "Orbital Maneuvers & Plane Change",
        "difficulty": "hard",
        "weight": 7.5,
        "lore": "<strong>Act I — Round Two:</strong> <em>The fleet opens fire while Alex and Robert's starcruiser is on a circular orbit of radius $r_0$ and speed $v_0$. Their safe harbour is a circular orbit of radius $4r_0$, inclined by $60^\\circ$ to the original orbit. They will use a two-impulse Hohmann transfer, but Robert can distribute the plane change between the two burns.</em>",
        "statement": "<strong>The Orbital Dodge.</strong><br>Let $\\alpha$ be the plane change at the transfer periapsis; the remaining $60^\\circ - \\alpha$ is made at apoapsis. The transfer speeds are$$v_{t,p} = \\sqrt{\\frac{8}{5}}\\,v_0, \\qquad v_{t,a} = \\sqrt{\\frac{1}{10}}\\,v_0,$$while the initial and final circular speeds are $v_0$ and $v_0/2$. Thus$$\\begin{aligned}\\frac{\\Delta v_1^2}{v_0^2} &= 1 + \\frac{8}{5} - 2\\sqrt{\\frac{8}{5}}\\cos\\alpha,\\\\ \\frac{\\Delta v_2^2}{v_0^2} &= \\frac{1}{10} + \\frac{1}{4} - 2\\sqrt{\\frac{1}{40}}\\cos(60^\\circ - \\alpha).\\end{aligned}$$<strong>What is the minimum possible value of $(\\Delta v_1 + \\Delta v_2)/v_0$ for $0 \\le \\alpha \\le 60^\\circ$?</strong>",
        "options": [
            "$0.6924$",
            "$0.7032$",
            "$0.7420$",
            "$0.8660$"
        ],
        "answer": "A",
        "derivation": "<p>Minimize $f(\\alpha) = \\Delta v_1/v_0 + \\Delta v_2/v_0$ over $\\alpha \\in [0^\\circ, 60^\\circ]$. Because apoapsis speed ($\\sqrt{0.1}\\,v_0$) is much smaller than periapsis speed ($\\sqrt{1.6}\\,v_0$), most of the plane change should occur at apoapsis.</p><p>Differentiating $f'(\\alpha) = 0$ gives the optimality condition:</p>$$\\frac{\\sqrt{8/5}\\sin\\alpha}{\\Delta v_1/v_0} = \\frac{\\sqrt{1/40}\\sin(60^\\circ - \\alpha)}{\\Delta v_2/v_0}.$$<p>Solving numerically yields $\\alpha^* \\approx 3.94^\\circ$, at which $\\Delta v_1/v_0 \\approx 0.2704$, $\\Delta v_2/v_0 \\approx 0.4220$, and total:</p>$$\\frac{\\Delta v_1 + \\Delta v_2}{v_0} \\approx 0.6924$$<p>(versus $0.7032$ if the entire $60^\\circ$ crank is done at apoapsis, $\\alpha = 0^\\circ$).</p><p><strong>Answer: (A)</strong> $0.6924$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q33",
        "n": 33,
        "part": "Part III · Act I: Round Two",
        "module": "T8",
        "topic": "Poynting–Robertson Drag",
        "difficulty": "hard",
        "weight": 8,
        "lore": "<strong>Act I — Round Two:</strong> <em>Xavier releases grains into eccentric orbits around a luminous star. Radiation drag slowly removes orbital energy and angular momentum; treating every orbit as circular would make Robert's prediction badly wrong.</em>",
        "statement": "<strong>The Dust Storm.</strong><br>Let $\\eta$ be the ratio of radiation pressure to gravity and define $A = \\eta GM/c$. In the orbit-averaged Poynting–Robertson approximation, the semimajor axis $a$ and eccentricity $e$ obey$$\\dot{a} = -\\frac{2A}{a}\\,\\frac{1 + \\tfrac{3}{2}e^2}{(1 - e^2)^{3/2}}, \\qquad \\dot{e} = -\\frac{5A}{2a^2}\\,\\frac{e}{\\sqrt{1 - e^2}}.$$A grain starts with $(a_0, e_0)$ where $e_0 = 0.60$. Let $t_{\\mathrm{ecc}}$ be the time for this eccentric orbit to spiral to $a \\to 0$, and let $t_{\\mathrm{circ}} = a_0^2/(4A)$ be the corresponding inspiral time for an initially circular orbit with the same $a_0$.<br><br><strong>What is $t_{\\mathrm{ecc}}/t_{\\mathrm{circ}}$?</strong>",
        "options": [
            "$0.0945$",
            "$0.2060$",
            "$0.4120$",
            "$0.5494$"
        ],
        "answer": "D",
        "derivation": "<p><strong>Step 1 — Orbital invariant:</strong> Divide $\\dot{a}$ by $\\dot{e}$:</p>$$\\frac{da}{de} = \\frac{4a}{5}\\frac{1 + \\frac{3}{2}e^2}{e(1 - e^2)} \\implies \\frac{da}{a} = \\left(\\frac{4}{5e} + \\frac{2e}{1 - e^2}\\right)de \\implies a(e) = c_0\\frac{e^{4/5}}{1 - e^2},$$<p>where $c_0 = a_0(1 - e_0^2)/e_0^{4/5}$.</p><p><strong>Step 2 — Integrate $dt = de/\\dot{e}$ from $e = e_0$ to $0$:</strong></p>$$t_{\\mathrm{ecc}} = \\frac{2c_0^2}{5A}\\int_0^{e_0} \\frac{e^{3/5}}{(1 - e^2)^{3/2}}\\,de.$$<p>Dividing by $t_{\\mathrm{circ}} = a_0^2/(4A)$ at $e_0 = 0.60$ (the integral evaluates numerically to $0.37018$):</p>$$\\frac{t_{\\mathrm{ecc}}}{t_{\\mathrm{circ}}} = \\frac{8}{5}\\frac{(1 - 0.60^2)^2}{0.60^{8/5}}(0.37018) \\approx 1.4840 \\times 0.37018 \\approx 0.5494.$$<p><strong>Answer: (D)</strong> $0.5494$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q34",
        "n": 34,
        "part": "Part III · Act I: Round Two",
        "module": "T1",
        "topic": "Kozai–Lidov Secular Dynamics",
        "difficulty": "hard",
        "weight": 8,
        "lore": "<strong>Act I — Round Two:</strong> <em>The Shadow Observer hides a weapon in a hierarchical triple. A distant companion torques the inner orbit over many revolutions, driving its eccentricity to extreme values even though the inner semimajor axis barely changes.</em>",
        "statement": "<strong>The Three-Body Snare.</strong><br>In the test-particle, double-averaged quadrupole approximation, the inner orbit has conserved $j_z = \\sqrt{1 - e^2}\\cos i = \\cos i_0$. Its secular Hamiltonian is$$\\Phi_{\\mathrm{quad}} = \\frac{\\Phi_0}{8}\\left[1 - 6e^2 - 3(1 - e^2)\\cos^2 i + 15e^2\\sin^2 i\\sin^2\\omega\\right].$$Initially the inner orbit is circular, has semimajor axis $a_1 = 0.50\\,\\mathrm{AU}$, and mutual inclination $i_0 = 75^\\circ$. On the high-eccentricity branch, the maximum eccentricity occurs at $\\omega = 90^\\circ$.<br><br><strong>Using conservation of $j_z$ and $\\Phi_{\\mathrm{quad}}$, what is the minimum pericentre distance $q_{\\min} = a_1(1 - e_{\\max})$?</strong>",
        "options": [
            "$0.0287\\,\\mathrm{AU}$",
            "$0.0575\\,\\mathrm{AU}$",
            "$0.125\\,\\mathrm{AU}$",
            "$0.471\\,\\mathrm{AU}$"
        ],
        "answer": "A",
        "derivation": "<p>Initially $e = 0$ and $i = i_0 = 75^\\circ$, so $j_z = \\cos i_0$ and $\\Phi_{\\mathrm{quad}} = \\frac{\\Phi_0}{8}(1 - 3\\cos^2 i_0)$.</p><p>At maximum eccentricity ($\\omega = 90^\\circ$, $\\sin^2\\omega = 1$), substitute $(1 - e^2)\\cos^2 i = \\cos^2 i_0$ and $\\sin^2 i = 1 - \\frac{\\cos^2 i_0}{1 - e^2}$ into $\\Phi_{\\mathrm{quad}}$:</p>$$1 - 6e^2 - 3\\cos^2 i_0 + 15e^2\\left(1 - \\frac{\\cos^2 i_0}{1 - e^2}\\right) = 1 - 3\\cos^2 i_0 \\implies 9 - \\frac{15\\cos^2 i_0}{1 - e_{\\max}^2} = 0.$$<p>Thus the classic Kozai–Lidov relation gives:</p>$$e_{\\max} = \\sqrt{1 - \\frac{5}{3}\\cos^2(75^\\circ)} \\approx 0.94253 \\implies q_{\\min} = a_1(1 - e_{\\max}) = 0.50(0.05747) \\approx 0.0287\\,\\mathrm{AU}.$$<p><strong>Answer: (A)</strong> $0.0287\\,\\mathrm{AU}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q35",
        "n": 35,
        "part": "Part III · Act II: The Mask Falls",
        "module": "T11",
        "topic": "Kerr Black Holes & Tidal Disruption",
        "difficulty": "hard",
        "weight": 8,
        "lore": "<strong>Act II — The Mask Falls:</strong> A crack ran across the Shadow Observer's mask. It fell away, revealing Xavier. The gods had given him a second life, and he had spent it learning to command black holes, dark haloes and the geometry of spacetime.<br><em>Xavier sends a Sun-like star toward a rapidly rotating black hole. Robert knows that a star swallowed before it is disrupted will leave no luminous debris.</em>",
        "statement": "<strong>The Kerr Tidal Limit.</strong><br>Use the Newtonian tidal radius$$r_t = R_\\star\\left(\\frac{M}{m_\\star}\\right)^{1/3}$$and the Kerr event-horizon radius$$r_+ = r_g\\left(1 + \\sqrt{1 - a_*^2}\\right), \\qquad r_g = \\frac{GM}{c^2}.$$For an equatorial black hole with dimensionless spin $a_* = 0.90$, estimate the largest black-hole mass for which a solar-type star ($m_\\star = M_\\odot$, $R_\\star = R_\\odot$) can be disrupted outside the event horizon. Use the simplified criterion $r_t = r_+$ and ignore capture outside the horizon and hydrodynamic corrections.",
        "options": [
            "$7.6\\times10^7\\,M_\\odot$",
            "$1.10\\times10^8\\,M_\\odot$",
            "$1.88\\times10^8\\,M_\\odot$",
            "$3.76\\times10^8\\,M_\\odot$"
        ],
        "answer": "C",
        "derivation": "<p>Equate the tidal radius $r_t = R_\\odot(M/M_\\odot)^{1/3}$ to the Kerr horizon $r_+ = \\frac{GM}{c^2}(1 + \\sqrt{1 - a_*^2})$ and solve for $M/M_\\odot$:</p>$$\\left(\\frac{M}{M_\\odot}\\right)^{2/3} = \\frac{R_\\odot}{r_{g,\\odot}\\left(1 + \\sqrt{1 - a_*^2}\\right)}.$$<p>With $r_{g,\\odot} = GM_\\odot/c^2 = 1.327\\times 10^{20}/(3.00\\times 10^8)^2 = 1474.4\\ \\mathrm{m}$ and $1 + \\sqrt{1 - 0.90^2} \\approx 1.4359$:</p>$$\\frac{M}{M_\\odot} = \\left(\\frac{6.96\\times 10^8}{1474.4 \\times 1.4359}\\right)^{3/2} = (328{,}750)^{3/2} \\approx 1.88\\times 10^8.$$<p><strong>Answer: (C)</strong> $1.88\\times 10^8\\,M_\\odot$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q36",
        "n": 36,
        "part": "Part III · Act II: The Mask Falls",
        "module": "T10",
        "topic": "Dark Matter Haloes (NFW Profile)",
        "difficulty": "hard",
        "weight": 8.5,
        "lore": "<strong>Act II — The Mask Falls:</strong> <em>Xavier traps the ship in a dark-matter halo. Its density follows a Navarro–Frenk–White profile, so the escape speed depends on the potential of material both inside and outside the ship's current radius.</em>",
        "statement": "<strong>The Galactic Cage.</strong><br>The halo has $M_{200} = 10^{12}\\,M_\\odot$ and concentration $c_h = r_{200}/r_s = 10$, where the mean density inside $r_{200}$ is $200\\rho_{\\mathrm{crit}}$ and $\\rho_{\\mathrm{crit}} = 3H_0^2/(8\\pi G)$. Its density is$$\\rho(r) = \\frac{\\rho_s}{x(1 + x)^2}, \\qquad x = \\frac{r}{r_s},$$with the NFW profile continued to infinity. The ship is at $r = 8.0\\,\\mathrm{kpc}$. Take the potential to vanish at infinity and use $H_0 = 70\\,\\mathrm{km\\,s^{-1}\\,Mpc^{-1}}$.<br><br><strong>What is the escape speed?</strong>",
        "options": [
            "$385\\,\\mathrm{km\\,s^{-1}}$",
            "$487\\,\\mathrm{km\\,s^{-1}}$",
            "$531\\,\\mathrm{km\\,s^{-1}}$",
            "$620\\,\\mathrm{km\\,s^{-1}}$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Step 1 — Virial and scale radius:</strong> $\\rho_{\\mathrm{crit}} = \\frac{3H_0^2}{8\\pi G} \\approx 136\\,M_\\odot/\\mathrm{kpc}^3$, so $M_{200} = \\frac{4\\pi}{3}(200\\rho_{\\mathrm{crit}})r_{200}^3 = 10^{12}\\,M_\\odot$ gives $r_{200} \\approx 206.3\\,\\mathrm{kpc}$ and $r_s = r_{200}/10 \\approx 20.63\\,\\mathrm{kpc}$.</p><p><strong>Step 2 — NFW gravitational potential</strong> (vanishing at $\\infty$): Integrating $M(<r) = 4\\pi\\rho_s r_s^3[\\ln(1+x) - x/(1+x)]$ yields</p>$$\\Phi(r) = -\\frac{G M_{200}}{r\\,f(c_h)}\\ln\\left(1 + \\frac{r}{r_s}\\right), \\qquad f(c_h) = \\ln(11) - \\frac{10}{11} \\approx 1.4888.$$<p><strong>Step 3 — Escape speed at $r = 8.0\\,\\mathrm{kpc}$</strong> ($r/r_s = 0.3878$):</p>$$v_{\\mathrm{esc}} = \\sqrt{-2\\Phi(r)} = \\sqrt{\\frac{2 G M_{200}}{(8.0\\,\\mathrm{kpc})(1.4888)}\\ln(1.3878)} \\approx 487\\,\\mathrm{km\\,s^{-1}}.$$<p><strong>Answer: (B)</strong> $487\\,\\mathrm{km\\,s^{-1}}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q37",
        "n": 37,
        "part": "Part III · Act II: The Mask Falls",
        "module": "T8",
        "topic": "Accretion Discs & Toomre Instability",
        "difficulty": "hard",
        "weight": 8.5,
        "lore": "<strong>Act II — The Mask Falls:</strong> <em>A cold disc surrounds Xavier's fortress. If its self-gravity overwhelms pressure and rotation, spiral perturbations grow and the disc fragments.</em>",
        "statement": "<strong>The Unstable Disc.</strong><br>At $r_0 = 10\\,\\mathrm{AU}$ around a $1\\,M_\\odot$ star, the disc has $T_0 = 100\\,\\mathrm{K}$ and surface density $\\Sigma_0 = 500\\,\\mathrm{g\\,cm^{-2}}$. Assume$$T(r) = T_0\\left(\\frac{r}{r_0}\\right)^{-1/2}, \\qquad \\Sigma(r) = \\Sigma_0\\left(\\frac{r}{r_0}\\right)^{-1},$$a mean molecular weight $\\mu = 2.34$, sound speed $c_s = \\sqrt{k_B T / (\\mu m_H)}$, and Keplerian epicyclic frequency $\\kappa = \\sqrt{GM_\\star / r^3}$. The Toomre parameter is $Q = c_s\\kappa / (\\pi G\\Sigma)$.<br><br><strong>At what radius does the disc first reach $Q = 1$ as one moves outward?</strong>",
        "options": [
            "$27.2\\,\\mathrm{AU}$",
            "$54.5\\,\\mathrm{AU}$",
            "$103\\,\\mathrm{AU}$",
            "$218\\,\\mathrm{AU}$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Step 1 — Evaluate $Q_0$ at $r_0 = 10\\,\\mathrm{AU}$</strong> ($\\Sigma_0 = 500\\,\\mathrm{g\\,cm^{-2}} = 5000\\,\\mathrm{kg\\,m^{-2}}$):</p>$$c_{s,0} = \\sqrt{\\frac{k_B T_0}{\\mu m_H}} = \\sqrt{\\frac{(1.381\\times 10^{-23})(100)}{2.34\\times 1.674\\times 10^{-27}}} \\approx 593.8\\,\\mathrm{m/s}, \\qquad \\kappa_0 = \\sqrt{\\frac{GM_\\odot}{r_0^3}} \\approx 6.293\\times 10^{-9}\\,\\mathrm{s^{-1}}.$$$$Q_0 = \\frac{c_{s,0}\\kappa_0}{\\pi G\\Sigma_0} = \\frac{(593.8)(6.293\\times 10^{-9})}{\\pi(6.67\\times 10^{-11})(5000)} \\approx 3.568.$$<p><strong>Step 2 — Radial scaling:</strong> $c_s \\propto r^{-1/4}$, $\\kappa \\propto r^{-3/2}$, $\\Sigma \\propto r^{-1} \\implies Q(r) = Q_0(r/r_0)^{-3/4}$. Setting $Q(r) = 1$:</p>$$r = r_0\\,Q_0^{4/3} = 10\\,\\mathrm{AU} \\times (3.568)^{4/3} \\approx 54.5\\,\\mathrm{AU}.$$<p><strong>Answer: (B)</strong> $54.5\\,\\mathrm{AU}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q38",
        "n": 38,
        "part": "Part III · Act II: The Mask Falls",
        "module": "T11",
        "topic": "Schwarzschild Photon Capture Cone",
        "difficulty": "hard",
        "weight": 8.5,
        "lore": "<strong>Act II — The Mask Falls:</strong> <em>The crippled starcruiser is held static at $r = 4r_g$ outside Xavier's non-rotating black hole. Its beacon emits photons isotropically in the local static frame. Some initially inward-directed photons turn around and escape; others are captured.</em>",
        "statement": "<strong>The Last Light.</strong><br>The critical impact parameter for a Schwarzschild black hole is $b_c = 3\\sqrt{3}\\,r_g$. A photon emitted at angle $\\alpha$ from the outward radial direction has$$b = \\frac{r\\sin\\alpha}{\\sqrt{1 - 2r_g/r}}.$$Let $\\alpha_c$ be the boundary of the capture cone about the inward radial direction, so that $b(\\alpha_c) = b_c$.<br><br><strong>What fraction of all emitted photons escapes to infinity?</strong>",
        "options": [
            "$30.2\\%$",
            "$50.0\\%$",
            "$69.8\\%$",
            "$85.4\\%$"
        ],
        "answer": "C",
        "derivation": "<p>At $r = 4r_g > 3r_g$ (outside the photon sphere), all outward-emitted photons escape, while inward-emitted photons with $b < b_c = 3\\sqrt{3}\\,r_g$ are captured. Setting $b(\\alpha_c) = b_c$:</p>$$\\sin\\alpha_c = \\frac{3\\sqrt{3}\\,r_g}{4r_g}\\sqrt{1 - \\frac{2}{4}} = \\frac{3\\sqrt{3}}{4\\sqrt{2}} \\approx 0.9186 \\implies \\cos\\alpha_c = \\sqrt{1 - \\sin^2\\alpha_c} = \\sqrt{\\frac{5}{32}} \\approx 0.3953.$$<p>The captured solid angle about the inward direction is $2\\pi(1 - \\cos\\alpha_c)$, so the escaping fraction of $4\\pi$ steradians is:</p>$$f_{\\mathrm{esc}} = 1 - \\frac{1 - \\cos\\alpha_c}{2} = \\frac{1 + \\cos\\alpha_c}{2} = \\frac{1 + 0.3953}{2} \\approx 69.8\\%.$$<p><strong>Answer: (C)</strong> $69.8\\%$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q39",
        "n": 39,
        "part": "Part III · Act III: On the Brink",
        "module": "T11",
        "topic": "Relativistic Emission Lines",
        "difficulty": "hard",
        "weight": 8.5,
        "lore": "<strong>Act III — On the Brink:</strong> Xavier stopped testing the heroes and began to toy with them. Hull plates buckled, the ship's instruments failed, and every calculation bought Alex and Robert only a few more seconds.<br><em>A narrow emission line comes from gas orbiting in a circular ring around a Schwarzschild black hole. Alex measures the blue and red edges of the line and must infer the ring's radius and the observer's inclination.</em>",
        "statement": "<strong>The Iron Line.</strong><br>Ignore light bending. In this approximation, the frequency-shift factors from the approaching and receding sides of the ring are$$g_{\\mathrm{blue}} = \\frac{A}{1 - B}, \\qquad g_{\\mathrm{red}} = \\frac{A}{1 + B},$$where$$A = \\sqrt{1 - \\frac{3r_g}{r}}, \\qquad B = \\sin i\\sqrt{\\frac{r_g}{r - 2r_g}}.$$The observed edges are $g_{\\mathrm{blue}} = 1.20$ and $g_{\\mathrm{red}} = 0.50$.<br><br><strong>What are the emitting radius and inclination?</strong>",
        "options": [
            "$r = 4.50r_g,\\quad i = 35.0^\\circ$",
            "$r = 5.98r_g,\\quad i = 55.2^\\circ$",
            "$r = 6.00r_g,\\quad i = 60.0^\\circ$",
            "$r = 8.00r_g,\\quad i = 48.5^\\circ$"
        ],
        "answer": "B",
        "derivation": "<p>From $g_{\\mathrm{blue}} = \\frac{A}{1 - B} = 1.20$ and $g_{\\mathrm{red}} = \\frac{A}{1 + B} = 0.50$, take reciprocals and add/subtract:</p>$$A = \\frac{2 g_{\\mathrm{blue}} g_{\\mathrm{red}}}{g_{\\mathrm{blue}} + g_{\\mathrm{red}}} = \\frac{2(1.20)(0.50)}{1.70} \\approx 0.7059, \\qquad B = \\frac{g_{\\mathrm{blue}} - g_{\\mathrm{red}}}{g_{\\mathrm{blue}} + g_{\\mathrm{red}}} = \\frac{0.70}{1.70} \\approx 0.4118.$$<p>Solving $A^2 = 1 - 3r_g/r$ gives:</p>$$\\frac{r}{r_g} = \\frac{3}{1 - A^2} = \\frac{3}{1 - 0.4983} \\approx 5.98.$$<p>Then from $B = \\sin i\\sqrt{\\frac{1}{r/r_g - 2}}$:</p>$$\\sin i = B\\sqrt{\\frac{r}{r_g} - 2} \\approx 0.4118\\sqrt{3.98} \\approx 0.8214 \\implies i \\approx 55.2^\\circ.$$<p><strong>Answer: (B)</strong> $r = 5.98r_g,\\ i = 55.2^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q40",
        "n": 40,
        "part": "Part III · Act III: On the Brink",
        "module": "T11",
        "topic": "Kerr ISCO & Orbital Frequency",
        "difficulty": "hard",
        "weight": 9,
        "lore": "<strong>Act III — On the Brink:</strong> <em>Xavier's central black hole is spinning. The ship must cross the prograde innermost stable circular orbit, where stable circular motion ends.</em>",
        "statement": "<strong>The Rotating Abyss.</strong><br>For a Kerr black hole with dimensionless spin $a_* = 0.80$, the prograde ISCO radius in units of $r_g = GM/c^2$ is$$\\begin{aligned}Z_1 &= 1 + (1 - a_*^2)^{1/3}\\left[(1 + a_*)^{1/3} + (1 - a_*)^{1/3}\\right],\\\\ Z_2 &= \\sqrt{3a_*^2 + Z_1^2},\\\\ \\frac{r_{\\mathrm{ISCO}}}{r_g} &= 3 + Z_2 - \\sqrt{(3 - Z_1)(3 + Z_1 + 2Z_2)}.\\end{aligned}$$The orbital angular frequency measured at infinity is$$\\Omega = \\frac{c^3}{GM}\\left[\\left(\\frac{r_{\\mathrm{ISCO}}}{r_g}\\right)^{3/2} + a_*\\right]^{-1}.$$<strong>What is the orbital period in units of $GM/c^3$?</strong>",
        "options": [
            "$27.1\\,GM/c^3$",
            "$36.16\\,GM/c^3$",
            "$54.2\\,GM/c^3$",
            "$61.6\\,GM/c^3$"
        ],
        "answer": "B",
        "derivation": "<p>Substitute $a_* = 0.80$ into the Bardeen–Press–Teukolsky ISCO equations:</p>$$Z_1 = 1 + (0.36)^{1/3}\\left[(1.80)^{1/3} + (0.20)^{1/3}\\right] \\approx 2.2814, \\qquad Z_2 = \\sqrt{3(0.80)^2 + Z_1^2} \\approx 2.6692.$$$$\\frac{r_{\\mathrm{ISCO}}}{r_g} = 3 + 2.6692 - \\sqrt{(0.7186)(10.6198)} \\approx 2.9066.$$<p>The coordinate orbital period measured at infinity is $P = 2\\pi/\\Omega$:</p>$$P = 2\\pi\\left[(2.9066)^{3/2} + 0.80\\right]\\frac{GM}{c^3} = 2\\pi(4.9554 + 0.80)\\frac{GM}{c^3} \\approx 36.16\\,\\frac{GM}{c^3}.$$<p><strong>Answer: (B)</strong> $36.16\\,GM/c^3$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q41",
        "n": 41,
        "part": "Part III · Act III: On the Brink",
        "module": "T11",
        "topic": "Schwarzschild Radial Geodesics",
        "difficulty": "hard",
        "weight": 9,
        "lore": "<strong>Act III — On the Brink:</strong> <em>Xavier releases a probe from rest at a radius of $10r_g$ above his Schwarzschild black hole. Robert warns that the probe's clock and the distant fortress clock will disagree dramatically: the probe reaches the horizon after a finite amount of its own time, even though a distant observer never sees the crossing occur.</em>",
        "statement": "<strong>The Horizon Fall.</strong><br>For a radial timelike geodesic released from rest at $r_0$, the conserved specific energy is$$\\mathcal{E} = \\sqrt{1 - \\frac{2r_g}{r_0}}, \\qquad \\left(\\frac{dr}{d\\tau}\\right)^2 = c^2\\left[\\mathcal{E}^2 - \\left(1 - \\frac{2r_g}{r}\\right)\\right] = 2GM\\left(\\frac{1}{r} - \\frac{1}{r_0}\\right),$$where $r_g = GM/c^2$ and $\\tau$ is the probe's proper time. Thus$$\\Delta\\tau = \\int_{2r_g}^{r_0} \\frac{dr}{\\sqrt{2GM\\left(\\frac{1}{r} - \\frac{1}{r_0}\\right)}}.$$Evaluate the integral analytically (no numerical quadrature) and determine $\\Delta\\tau$ in units of $GM/c^3$ for $r_0 = 10r_g$. You may use$$\\int \\sqrt{\\frac{x}{1 - x}}\\,dx = \\arcsin\\sqrt{x} - \\sqrt{x(1 - x)} + C.$$",
        "options": [
            "$22.4\\,GM/c^3$",
            "$33.7\\,GM/c^3$",
            "$44.8\\,GM/c^3$",
            "$50.0\\,GM/c^3$"
        ],
        "answer": "B",
        "derivation": "<p>Substitute $x = r/r_0$ (with $r_0 = 10r_g$, so the limits $r = 2r_g \\to 10r_g$ become $x = 0.2 \\to 1$):</p>$$\\Delta\\tau = \\sqrt{\\frac{r_0^3}{2GM}}\\int_{0.2}^{1} \\sqrt{\\frac{x}{1 - x}}\\,dx = \\frac{10^{3/2}}{\\sqrt{2}}\\frac{GM}{c^3}\\left[\\arcsin\\sqrt{x} - \\sqrt{x(1 - x)}\\right]_{0.2}^{1}.$$<p>Evaluating the bracket: at $x = 1$ it is $\\frac{\\pi}{2} \\approx 1.5708$; at $x = 0.2$ it is $\\arcsin(\\sqrt{0.2}) - \\sqrt{0.16} \\approx 0.46365 - 0.40000 = 0.06365$.</p>$$\\Delta\\tau = 22.361 \\times (1.5708 - 0.06365)\\,\\frac{GM}{c^3} \\approx 33.7\\,\\frac{GM}{c^3}.$$<p><strong>Answer: (B)</strong> $33.7\\,GM/c^3$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q42",
        "n": 42,
        "part": "Part III · Act IV: Kerem",
        "module": "T12",
        "topic": "Friedmann Cosmology & Age of the Universe",
        "difficulty": "hard",
        "weight": 9,
        "lore": "<strong>Act IV — Kerem:</strong> The final blow never landed. A distant star vanished, and Kerem appeared where it had been. <em>\"Sorry I am late,\"</em> Kerem said. <em>\"I took the scenic route.\"</em> Together, Alex, Robert and Kerem pursued Xavier into a pocket universe. Its expansion history was unfamiliar, and its earliest light carried the only map to the fortress.<br><em>The pocket universe is spatially flat and contains matter, radiation and a cosmological constant. Kerem needs its age to synchronize the ship's clocks.</em>",
        "statement": "<strong>The Pocket Universe.</strong><br>Take $H_0 = 70\\,\\mathrm{km\\,s^{-1}\\,Mpc^{-1}}$, $\\Omega_m = 0.300$, $\\Omega_r = 9.0\\times10^{-5}$ and $\\Omega_\\Lambda = 1 - \\Omega_m - \\Omega_r$. Its expansion rate is$$H(a) = H_0\\sqrt{\\Omega_r a^{-4} + \\Omega_m a^{-3} + \\Omega_\\Lambda}.$$<strong>What is the age of this universe?</strong>",
        "options": [
            "$12.4\\,\\mathrm{Gyr}$",
            "$13.46\\,\\mathrm{Gyr}$",
            "$14.0\\,\\mathrm{Gyr}$",
            "$14.9\\,\\mathrm{Gyr}$"
        ],
        "answer": "B",
        "derivation": "<p>The age of a flat FLRW universe is $t_0 = \\frac{1}{H_0}\\int_0^1 \\frac{da}{a\\sqrt{\\Omega_r a^{-4} + \\Omega_m a^{-3} + \\Omega_\\Lambda}}$.</p><p>With $\\Omega_m = 0.300$, $\\Omega_r = 9.0\\times 10^{-5}$, and $\\Omega_\\Lambda = 0.69991$, evaluating the dimensionless integral gives $I \\approx 0.9637$ (slightly less than the matter+$\\Lambda$ analytic value $\\frac{2}{3\\sqrt{\\Omega_\\Lambda}}\\operatorname{arsinh}\\sqrt{\\Omega_\\Lambda/\\Omega_m} \\approx 0.9641$ due to the radiation term). Multiplying by $1/H_0 = 13.97\\,\\mathrm{Gyr}$:</p>$$t_0 = 0.9637 \\times 13.97\\,\\mathrm{Gyr} \\approx 13.46\\,\\mathrm{Gyr}.$$<p><strong>Answer: (B)</strong> $13.46\\,\\mathrm{Gyr}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q43",
        "n": 43,
        "part": "Part III · Act IV: Kerem",
        "module": "T12",
        "topic": "Phantom Dark Energy & Big Rip",
        "difficulty": "hard",
        "weight": 9.5,
        "lore": "<strong>Act IV — Kerem:</strong> <em>Cornered, Xavier fills the flat pocket universe with matter and a phantom fluid of constant equation of state $w = -1.20$. Its density grows as the universe expands. Kerem must know when the tidal acceleration will tear apart an Earth-like orbit around a Sun-like star.</em>",
        "statement": "<strong>The Big Rip.</strong><br>Use $\\Omega_m = 0.30$, $\\Omega_{\\mathrm{ph}} = 0.70$, and $H_0 = 70\\,\\mathrm{km\\,s^{-1}\\,Mpc^{-1}}$. The expansion and acceleration are$$\\begin{aligned}H(a)^2 &= H_0^2\\left[\\Omega_m a^{-3} + \\Omega_{\\mathrm{ph}}a^{-3(1+w)}\\right],\\\\ \\frac{\\ddot{a}}{a} &= -\\frac{H_0^2}{2}\\left[\\Omega_m a^{-3} + (1 + 3w)\\Omega_{\\mathrm{ph}}a^{-3(1+w)}\\right].\\end{aligned}$$Define the orbit to become unbound when $\\ddot{a}/a = \\Omega_{\\mathrm{orb}}^2$, where $\\Omega_{\\mathrm{orb}} = 2\\pi/(1\\,\\mathrm{yr})$. The remaining time to the Big Rip from scale factor $a_u$ is$$\\Delta t = \\int_{a_u}^{\\infty} \\frac{da}{aH(a)}.$$<strong>How long before the Big Rip does the orbit become unbound?</strong>",
        "options": [
            "$142$ days",
            "$221$ days",
            "$0.91$ years",
            "$5.4$ years"
        ],
        "answer": "B",
        "derivation": "<p>Near the Big Rip ($a_u \\gg 1$), the phantom term dominates ($-3(1+w) = +0.6$ for $w = -1.20$), so $H(a)^2 \\approx H_0^2\\Omega_{\\mathrm{ph}}a^{0.6}$ and:</p>$$\\frac{\\ddot{a}}{a} \\approx -\\frac{1 + 3w}{2}H(a)^2 = 1.3\\,H(a)^2.$$<p>Setting $\\ddot{a}/a = \\Omega_{\\mathrm{orb}}^2$ gives $H(a_u) = \\Omega_{\\mathrm{orb}}/\\sqrt{1.3}$. Integrating $\\Delta t = \\int_{a_u}^{\\infty} \\frac{da}{a H_0\\sqrt{\\Omega_{\\mathrm{ph}}}a^{0.3}}$ analytically:</p>$$\\Delta t = \\frac{1}{0.3\\,H(a_u)} = \\frac{\\sqrt{1.3}}{0.3\\,\\Omega_{\\mathrm{orb}}} = \\frac{\\sqrt{1.3}}{0.3\\times 2\\pi}\\ \\mathrm{yr} \\approx 0.605\\ \\mathrm{yr} \\approx 221\\ \\mathrm{days}.$$<p><strong>Answer: (B)</strong> $221$ days.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q44",
        "n": 44,
        "part": "Part III · Act IV: Kerem",
        "module": "T12",
        "topic": "Recombination & Sound Horizon",
        "difficulty": "hard",
        "weight": 9.5,
        "lore": "<strong>Act IV — Kerem:</strong> <em>Xavier hurls the pocket universe back toward recombination. Kerem follows the primordial sound waves: their comoving travel distance marks the scale of the largest acoustic structures that the early plasma could create.</em>",
        "statement": "<strong>The Primordial Fire.</strong><br>Neglect dark energy during this era. Take$$H(a) = H_0\\sqrt{\\Omega_r a^{-4} + \\Omega_m a^{-3}}, \\qquad c_s(a) = \\frac{c}{\\sqrt{3[1 + R(a)]}},$$where $R(a) = 3\\Omega_b a / (4\\Omega_\\gamma)$. Use $H_0 = 67.4\\,\\mathrm{km\\,s^{-1}\\,Mpc^{-1}}$, $\\Omega_m = 0.315$, $\\Omega_r = 9.2\\times10^{-5}$, $\\Omega_b = 0.049$, $\\Omega_\\gamma = 5.45\\times10^{-5}$, and $a_* = 1/1100$.<br><br><strong>What is the comoving sound horizon at $a_*$?</strong>$$r_s(a_*) = \\int_0^{a_*} \\frac{c_s(a)}{a^2 H(a)}\\,da.$$",
        "options": [
            "$112\\,\\mathrm{Mpc}$",
            "$135\\,\\mathrm{Mpc}$",
            "$143.6\\,\\mathrm{Mpc}$",
            "$168\\,\\mathrm{Mpc}$"
        ],
        "answer": "C",
        "derivation": "<p>Factor $a^{-4}$ out of $H(a)$ so $a^2 H(a) = H_0\\sqrt{\\Omega_r + \\Omega_m a}$, giving:</p>$$r_s(a_*) = \\frac{c}{H_0}\\int_0^{a_*} \\frac{da}{\\sqrt{3\\left(1 + \\frac{3\\Omega_b}{4\\Omega_\\gamma}a\\right)}\\sqrt{\\Omega_r + \\Omega_m a}}.$$<p>With $c/H_0 = (3.00\\times 10^5)/67.4 \\approx 4451\\,\\mathrm{Mpc}$, $3\\Omega_b/(4\\Omega_\\gamma) \\approx 674.3$, and $a_* = 1/1100$, the integral evaluates to $0.03228$, giving:</p>$$r_s(a_*) \\approx 4451 \\times 0.03228 \\approx 143.6\\,\\mathrm{Mpc}.$$<p><strong>Answer: (C)</strong> $143.6\\,\\mathrm{Mpc}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R3-Q45",
        "n": 45,
        "part": "Part III · Act IV: Kerem",
        "module": "T11",
        "topic": "Gravitational Waves & Eccentric Inspiral",
        "difficulty": "hard",
        "weight": 10,
        "lore": "<strong>Act IV — Kerem:</strong> <em>Kerem's last weapon is a compact binary whose gravitational-wave signal can resonate with Xavier's final shield. The binary is eccentric, so treating it as circular gives a disastrously late prediction.</em>",
        "statement": "<strong>The Final Chirp.</strong><br>Two neutron stars have masses $m_1 = m_2 = 1.4\\,M_\\odot$, initial semimajor axis $a_0 = 4.55\\times10^5\\,\\mathrm{m}$, and initial eccentricity $e_0 = 0.70$. Within the leading-order, orbit-averaged quadrupole-radiation model, define$$\\mathcal{B} = \\frac{64}{5}\\frac{G^3\\mu M^2}{c^5}, \\qquad M = m_1 + m_2, \\quad \\mu = \\frac{m_1 m_2}{M}.$$The coupled evolution equations are$$\\begin{aligned}\\dot{a} &= -\\frac{\\mathcal{B}}{a^3}\\frac{1 + \\tfrac{73}{24}e^2 + \\tfrac{37}{96}e^4}{(1 - e^2)^{7/2}},\\\\ \\dot{e} &= -\\frac{19\\mathcal{B}}{12a^4}\\frac{e\\left(1 + \\tfrac{121}{304}e^2\\right)}{(1 - e^2)^{5/2}}.\\end{aligned}$$Do not hold $e$ fixed: eliminate time between these equations, obtain the orbital invariant, and integrate the resulting evolution to the formal coalescence limit $a \\to 0$.<br><br><strong>What is the coalescence time from the stated initial orbit?</strong><br><br><em style=\"opacity:0.85;\"><strong>Epilogue:</strong> The final chirp passed through the pocket universe. Xavier's last defence shuddered and failed. His borrowed power spent, he fell to his knees. Alex, Robert and Kerem stood together as the universe settled around them. High above, Mihai, Albert and Matei watched in silence. Then, for the first time in the war, they applauded. \"Now that,\" said Matei, \"was not dull.\"</em>",
        "options": [
            "$14.9\\,\\mathrm{s}$",
            "$31.6\\,\\mathrm{s}$",
            "$79.0\\,\\mathrm{s}$",
            "$158\\,\\mathrm{s}$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Peters (1964) orbital invariant:</strong> Dividing $\\dot{a}$ by $\\dot{e}$ and integrating yields</p>$$a(e) = c_0\\,\\frac{e^{12/19}}{1 - e^2}\\left(1 + \\frac{121}{304}e^2\\right)^{870/2299},$$<p>where $c_0$ is fixed by $(a_0, e_0) = (4.55\\times 10^5\\,\\mathrm{m},\\ 0.70)$ to $c_0 \\approx 2.669\\times 10^5\\,\\mathrm{m}$.</p><p><strong>Step 2 — Integrate coalescence time</strong> ($M = 2.8\\,M_\\odot$, $\\mu = 0.7\\,M_\\odot$, $\\mathcal{B} = \\frac{64}{5}\\frac{G^3\\mu M^2}{c^5} \\approx 6.76\\times 10^{19}\\,\\mathrm{m^4/s}$):</p>$$t_{\\mathrm{coal}} = \\frac{12}{19}\\frac{c_0^4}{\\mathcal{B}}\\int_0^{e_0} \\frac{e^{29/19}\\left(1 + \\frac{121}{304}e^2\\right)^{1181/2299}}{(1 - e^2)^{3/2}}\\,de.$$<p>Evaluating numerically gives $t_{\\mathrm{coal}} \\approx 14.9\\,\\mathrm{s}$ (nearly $10.6\\times$ faster than the circular-orbit estimate $a_0^4/(4\\mathcal{B}) \\approx 158\\,\\mathrm{s}$).</p><p><strong>Answer: (A)</strong> $14.9\\,\\mathrm{s}$.</p>",
        "derivationSource": "unofficial"
    }
];

/** Paper variants keyed by id (see ROUND_META.variantLabels). */
export const VARIANTS = Object.freeze({ main: PAPER_MAIN });

/** Default paper for this round. */
export const QUESTIONS = VARIANTS.main;
