// js/data/sac2026/round1.js
// SAC 2026 · Round 1 — Open Qualifier (30 MCQs · 60 min · 14 Nov 2026).
// Restored verbatim from the archived SAC 2026 exam terminal; answer keys are the
// official grader keys. Derivations are Supernova worked solutions (unofficial).
// Generated file layout — schema documented in ./schema.js.

export const ROUND_META = Object.freeze({
    "id": "SAC2026_R1",
    "round": 1,
    "title": "Open Qualifier",
    "phaseLabel": "Round 1 · Phase 1",
    "questionCount": 30,
    "durationMin": 60,
    "dateUTC": "2026-11-14",
    "status": "official",
    "scoring": "+1 per correct answer · 0 for blank or wrong (no negative marking)",
    "note": "Sat on Saturday 14 Nov 2026 as two parallel papers (Window A and Window B). The top 15 entries qualified for the Grand Final.",
    "variantLabels": {
        "A": "Window A",
        "B": "Window B"
    },
    "defaultVariant": "A"
});

/** @type {ReadonlyArray<import('./schema.js').SacConstant>} Official constants sheet for this paper. */
export const CONSTANTS = Object.freeze([
    {
        "quantity": "Gravitational Constant",
        "symbol": "$G$",
        "value": "$6.67 \\times 10^{-11}\\ \\mathrm{m^3\\,kg^{-1}\\,s^{-2}}$"
    },
    {
        "quantity": "Earth Mass",
        "symbol": "$M_E$",
        "value": "$5.97 \\times 10^{24}\\ \\mathrm{kg}$"
    },
    {
        "quantity": "Earth Radius",
        "symbol": "$R_E$",
        "value": "$6.37 \\times 10^6\\ \\mathrm{m}$"
    },
    {
        "quantity": "Earth Gravitational Parameter",
        "symbol": "$\\mu_E$",
        "value": "$3.986 \\times 10^{14}\\ \\mathrm{m^3/s^2}$"
    },
    {
        "quantity": "Standard Surface Gravity",
        "symbol": "$g_0$",
        "value": "$9.81\\ \\mathrm{m/s^2}$"
    },
    {
        "quantity": "Moon Mass",
        "symbol": "$M_M$",
        "value": "$7.35 \\times 10^{22}\\ \\mathrm{kg}$"
    },
    {
        "quantity": "Moon Radius",
        "symbol": "$R_M$",
        "value": "$1.74 \\times 10^6\\ \\mathrm{m}$"
    },
    {
        "quantity": "Solar Mass",
        "symbol": "$M_\\odot$",
        "value": "$1.99 \\times 10^{30}\\ \\mathrm{kg}$"
    },
    {
        "quantity": "Solar Absolute V-Band Magnitude",
        "symbol": "$M_\\odot$",
        "value": "$4.83$"
    },
    {
        "quantity": "Astronomical Unit",
        "symbol": "$1\\ \\mathrm{AU}$",
        "value": "$1.496 \\times 10^{11}\\ \\mathrm{m}$"
    },
    {
        "quantity": "Obliquity of the Ecliptic",
        "symbol": "$\\varepsilon$",
        "value": "$23.44^\\circ$"
    },
    {
        "quantity": "Speed of Light",
        "symbol": "$c$",
        "value": "$2.99792458 \\times 10^8\\ \\mathrm{m\\,s^{-1}}$"
    },
    {
        "quantity": "Stefan-Boltzmann Constant",
        "symbol": "$\\sigma$",
        "value": "$5.670374 \\times 10^{-8}\\ \\mathrm{W\\,m^{-2}\\,K^{-4}}$"
    },
    {
        "quantity": "Parsec",
        "symbol": "$1\\ \\mathrm{pc}$",
        "value": "$3.0857 \\times 10^{16}\\ \\mathrm{m} = 206,265\\ \\mathrm{AU}$"
    }
]);

/** @type {import('./schema.js').SacQuestion[]} */
const PAPER_A = [
    {
        "id": "R1A-Q1",
        "n": 1,
        "part": "Part I · Fundamentals",
        "module": "T2",
        "topic": "Photometry & Magnitudes",
        "difficulty": "easy",
        "lore": "",
        "statement": "Two stars have apparent fluxes $F_A$ and $F_B$, with their ratio being $F_A / F_B = 100$. Calculate the difference between their apparent magnitudes, $m_A - m_B$.",
        "options": [
            "$-2.5$",
            "$-5.0$",
            "$+2.5$",
            "$+5.0$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Pogson's magnitude-flux relation:</strong></p>$$m_A - m_B = -2.5\\log_{10}\\left(\\frac{F_A}{F_B}\\right) = -2.5\\log_{10}(100) = -5.0.$$<p><strong>Answer: (B)</strong> $-5.0$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q2",
        "n": 2,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Gravitation",
        "difficulty": "easy",
        "lore": "",
        "statement": "A satellite of mass $500\\ \\mathrm{kg}$ is orbiting Earth at a distance of $7.0 \\times 10^6\\ \\mathrm{m}$ from its centre. Calculate the gravitational force exerted on the satellite by Earth.",
        "options": [
            "$4.07 \\times 10^3\\ \\mathrm{N}$",
            "$2.85 \\times 10^3\\ \\mathrm{N}$",
            "$5.12 \\times 10^3\\ \\mathrm{N}$",
            "$3.14 \\times 10^3\\ \\mathrm{N}$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Newton's law of universal gravitation:</strong></p>$$F = \\frac{G M_E m}{r^2} = \\frac{\\mu_E m}{r^2} = \\frac{(3.986\\times 10^{14})( 500 )}{(7.0\\times 10^6)^2} \\approx 4.07\\times 10^3\\ \\mathrm{N}.$$<p><strong>Answer: (A)</strong> $4.07\\times 10^3\\ \\mathrm{N}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q3",
        "n": 3,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "easy",
        "lore": "",
        "statement": "A star has a right ascension of $6^{\\mathrm{h}}40^{\\mathrm{m}}$. Express its right ascension in degrees.",
        "options": [
            "$90^\\circ$",
            "$100^\\circ$",
            "$110^\\circ$",
            "$120^\\circ$"
        ],
        "answer": "B",
        "derivation": "<p>Since $24^{\\mathrm{h}} = 360^\\circ$, each hour is $15^\\circ$ and each minute is $0.25^\\circ$:</p>$$\\alpha = \\left(6 + \\frac{40}{60}\\right)\\times 15^\\circ = 100^\\circ.$$<p><strong>Answer: (B)</strong> $100^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q4",
        "n": 4,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Orbital Mechanics",
        "difficulty": "easy",
        "lore": "",
        "statement": "A satellite is moving in a circular orbit around Earth at a distance of $7.0 \\times 10^6\\ \\mathrm{m}$ from Earth's centre. Calculate its orbital velocity.",
        "options": [
            "$6.25\\ \\mathrm{km/s}$",
            "$7.55\\ \\mathrm{km/s}$",
            "$8.12\\ \\mathrm{km/s}$",
            "$9.81\\ \\mathrm{km/s}$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Circular orbital velocity:</strong></p>$$v = \\sqrt{\\frac{\\mu_E}{r}} = \\sqrt{\\frac{3.986\\times 10^{14}}{7.0\\times 10^6}} \\approx 7546\\ \\mathrm{m/s} = 7.55\\ \\mathrm{km/s}.$$<p><strong>Answer: (B)</strong> $7.55\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q5",
        "n": 5,
        "part": "Part I · Fundamentals",
        "module": "T2",
        "topic": "Photometry & Magnitudes",
        "difficulty": "easy",
        "lore": "",
        "statement": "An astronomical object has an apparent magnitude of $-26.7$. Another object is observed to be $100$ times fainter. Calculate the apparent magnitude of the second object.",
        "options": [
            "$-31.7$",
            "$-29.2$",
            "$-24.2$",
            "$-21.7$"
        ],
        "answer": "D",
        "derivation": "<p>An object $100$ times fainter has a larger (less negative) apparent magnitude by $\\Delta m = 2.5\\log_{10}(100) = +5.0$:</p>$$m_2 = -26.7 + 5.0 = -21.7.$$<p><strong>Answer: (D)</strong> $-21.7$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q6",
        "n": 6,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Orbital Mechanics",
        "difficulty": "easy",
        "lore": "",
        "statement": "A satellite moves in a circular orbit around Earth with an orbital radius of $7.0 \\times 10^6\\ \\mathrm{m}$. Calculate its orbital period in minutes.",
        "options": [
            "$84.5\\ \\mathrm{min}$",
            "$105.3\\ \\mathrm{min}$",
            "$97.2\\ \\mathrm{min}$",
            "$120.0\\ \\mathrm{min}$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Kepler's third law for a circular Earth orbit:</strong></p>$$T = 2\\pi\\sqrt{\\frac{r^3}{\\mu_E}} = 2\\pi\\sqrt{\\frac{(7.0\\times 10^6)^3}{3.986\\times 10^{14}}} \\approx 5829\\ \\mathrm{s} \\approx 97.1\\ \\mathrm{min}.$$<p><strong>Answer: (C)</strong> $97.2\\ \\mathrm{min}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q7",
        "n": 7,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "easy",
        "lore": "",
        "statement": "At a certain moment, the local sidereal time is $14^{\\mathrm{h}}20^{\\mathrm{m}}$. A star has a right ascension of $11^{\\mathrm{h}}50^{\\mathrm{m}}$. Calculate its hour angle in hours and degrees.",
        "options": [
            "$+1^{\\mathrm{h}}30^{\\mathrm{m}} = 22.5^\\circ$",
            "$-2^{\\mathrm{h}}30^{\\mathrm{m}} = -37.5^\\circ$",
            "$+2^{\\mathrm{h}}30^{\\mathrm{m}} = 37.5^\\circ$",
            "$+3^{\\mathrm{h}}30^{\\mathrm{m}} = 52.5^\\circ$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Hour angle:</strong> $H = \\mathrm{LST} - \\alpha$.</p>$$H = 14^{\\mathrm{h}}20^{\\mathrm{m}} - 11^{\\mathrm{h}}50^{\\mathrm{m}} = +2^{\\mathrm{h}}30^{\\mathrm{m}} = +2.50\\ \\mathrm{h} \\times 15^\\circ/\\mathrm{h} = +37.5^\\circ.$$<p><strong>Answer: (C)</strong> $+2^{\\mathrm{h}}30^{\\mathrm{m}} = 37.5^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q8",
        "n": 8,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Gravitation",
        "difficulty": "easy",
        "lore": "",
        "statement": "An object is located at an altitude equal to Earth's radius above its surface. Calculate the gravitational acceleration at that altitude, assuming Earth's gravitational acceleration at the surface is $9.81\\ \\mathrm{m/s^2}$.",
        "options": [
            "$4.91\\ \\mathrm{m/s^2}$",
            "$1.23\\ \\mathrm{m/s^2}$",
            "$3.27\\ \\mathrm{m/s^2}$",
            "$2.45\\ \\mathrm{m/s^2}$"
        ],
        "answer": "D",
        "derivation": "<p>At altitude $h = 1\\,R_E$, the distance from Earth's centre is $r = R_E + h = 2\\,R_E$.</p>$$g(r) = g_0\\left(\\frac{R_E}{r}\\right)^2 = \\frac{9.81}{2^2} = \\frac{9.81}{4} \\approx 2.45\\ \\mathrm{m/s^2}.$$<p><strong>Answer: (D)</strong> $2.45\\ \\mathrm{m/s^2}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q9",
        "n": 9,
        "part": "Part I · Fundamentals",
        "module": "T4",
        "topic": "Distance Modulus",
        "difficulty": "easy",
        "lore": "",
        "statement": "A star has an absolute magnitude of $M = +2.0$ and is located at a distance of $100\\ \\mathrm{pc}$. Calculate its apparent magnitude, neglecting interstellar extinction.",
        "options": [
            "$+5.0$",
            "$+6.0$",
            "$+7.0$",
            "$+8.0$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Distance modulus (no extinction):</strong></p>$$m = M + 5\\log_{10}\\left(\\frac{d}{10\\ \\mathrm{pc}}\\right) = +2.0 + 5\\log_{10}(10) = +2.0 + 5.0 = +7.0.$$<p><strong>Answer: (C)</strong> $+7.0$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q10",
        "n": 10,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Orbital Mechanics",
        "difficulty": "easy",
        "lore": "",
        "statement": "Calculate the escape velocity from the surface of the Moon ($M_M = 7.35 \\times 10^{22}\\ \\mathrm{kg}$, $R_M = 1.74 \\times 10^6\\ \\mathrm{m}$).",
        "options": [
            "$1.68\\ \\mathrm{km/s}$",
            "$2.37\\ \\mathrm{km/s}$",
            "$3.14\\ \\mathrm{km/s}$",
            "$5.02\\ \\mathrm{km/s}$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Surface escape velocity:</strong></p>$$v_{\\mathrm{esc}} = \\sqrt{\\frac{2GM}{R}} = \\sqrt{\\frac{2(6.67\\times 10^{-11})(7.35\\times 10^{22})}{1.74\\times 10^6}} \\approx 2374\\ \\mathrm{m/s} = 2.37\\ \\mathrm{km/s}.$$<p><strong>Answer: (B)</strong> $2.37\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q11",
        "n": 11,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "easy",
        "lore": "",
        "statement": "An observer is located at latitude $\\varphi = 45^\\circ\\mathrm{N}$. A star has declination $\\delta = +20^\\circ$ and is crossing the upper meridian. Calculate the altitude of the star above the horizon at that moment.",
        "options": [
            "$45^\\circ$",
            "$55^\\circ$",
            "$65^\\circ$",
            "$75^\\circ$"
        ],
        "answer": "C",
        "derivation": "<p>At upper culmination, the zenith distance is $z = |\\varphi - \\delta| = |45^\\circ - 20^\\circ| = 25^\\circ$.</p>$$h = 90^\\circ - z = 90^\\circ - 25^\\circ = 65^\\circ.$$<p><strong>Answer: (C)</strong> $65^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q12",
        "n": 12,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Kepler's Laws",
        "difficulty": "easy",
        "lore": "",
        "statement": "A planet revolves around the Sun in an elliptical orbit with a semi-major axis of $4\\ \\mathrm{AU}$. Calculate its orbital period in Earth years. Assume Earth's orbital period is one year.",
        "options": [
            "$4\\ \\mathrm{years}$",
            "$6\\ \\mathrm{years}$",
            "$8\\ \\mathrm{years}$",
            "$16\\ \\mathrm{years}$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Kepler's third law in Solar System units</strong> ($T$ in years, $a$ in AU):</p>$$T^2 = a^3 \\implies T = a^{3/2} = 4^{3/2} = 8\\ \\mathrm{years}.$$<p><strong>Answer: (C)</strong> $8\\ \\mathrm{years}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q13",
        "n": 13,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Kepler's Laws",
        "difficulty": "easy",
        "lore": "",
        "statement": "Two satellites orbit the same planet in circular orbits. The orbital radius of the second satellite is four times greater than that of the first. If the first satellite has an orbital period of $90\\ \\mathrm{minutes}$, calculate the orbital period of the second satellite.",
        "options": [
            "$180\\ \\mathrm{min}$",
            "$360\\ \\mathrm{min}$",
            "$540\\ \\mathrm{min}$",
            "$720\\ \\mathrm{min}$"
        ],
        "answer": "D",
        "derivation": "<p>By Kepler's third law ($T \\propto r^{3/2}$):</p>$$T_2 = T_1\\left(\\frac{r_2}{r_1}\\right)^{3/2} = 90\\ \\mathrm{min} \\times 4^{3/2} = 90 \\times 8 = 720\\ \\mathrm{min}.$$<p><strong>Answer: (D)</strong> $720\\ \\mathrm{min}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q14",
        "n": 14,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Orbital Energy",
        "difficulty": "easy",
        "lore": "",
        "statement": "A satellite of mass $1000\\ \\mathrm{kg}$ moves in a circular orbit around Earth at a distance of $7.0 \\times 10^6\\ \\mathrm{m}$ from its centre. Calculate its total mechanical energy.",
        "options": [
            "$-1.42 \\times 10^{10}\\ \\mathrm{J}$",
            "$-5.69 \\times 10^{10}\\ \\mathrm{J}$",
            "$-2.85 \\times 10^{10}\\ \\mathrm{J}$",
            "$-8.54 \\times 10^{10}\\ \\mathrm{J}$"
        ],
        "answer": "C",
        "derivation": "<p>For a circular orbit, the virial theorem gives $E = K + U = -\\frac{GM_E m}{2r} = -\\frac{\\mu_E m}{2r}$:</p>$$E = -\\frac{(3.986\\times 10^{14})(1000)}{2(7.0\\times 10^6)} \\approx -2.85\\times 10^{10}\\ \\mathrm{J}.$$<p><strong>Answer: (C)</strong> $-2.85\\times 10^{10}\\ \\mathrm{J}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q15",
        "n": 15,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Synodic Configurations",
        "difficulty": "easy",
        "lore": "",
        "statement": "Two planets orbit the same star in the same direction. Their orbital periods are $1\\ \\mathrm{year}$ and $2\\ \\mathrm{years}$, respectively. Calculate their synodic period.",
        "options": [
            "$0.5\\ \\mathrm{years}$",
            "$1\\ \\mathrm{year}$",
            "$3\\ \\mathrm{years}$",
            "$2\\ \\mathrm{years}$"
        ],
        "answer": "D",
        "derivation": "<p><strong>Synodic period for prograde orbits:</strong></p>$$\\frac{1}{S} = \\left|\\frac{1}{T_1} - \\frac{1}{T_2}\\right| = \\frac{1}{1} - \\frac{1}{2} = \\frac{1}{2} \\implies S = 2.0\\ \\mathrm{years}.$$<p><strong>Answer: (D)</strong> $2\\ \\mathrm{years}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q16",
        "n": 16,
        "part": "Part II · Intermediate",
        "module": "T2",
        "topic": "Binary Photometry",
        "difficulty": "medium",
        "lore": "",
        "statement": "Two stars are observed simultaneously through the same photometric filter. Their apparent magnitudes are $m_1 = 1.5$ and $m_2 = 2.5$. What is the combined apparent magnitude of the system?",
        "options": [
            "$0.75$",
            "$1.14$",
            "$1.50$",
            "$2.00$"
        ],
        "answer": "B",
        "derivation": "<p>Add the fluxes ($F \\propto 10^{-0.4m}$) and convert back to magnitude:</p>$$m_{\\mathrm{tot}} = m_1 - 2.5\\log_{10}\\left(1 + 10^{-0.4(m_2 - m_1)}\\right) = 1.5 - 2.5\\log_{10}(1 + 10^{-0.4}) \\approx 1.5 - 0.364 = 1.14.$$<p><strong>Answer: (B)</strong> $1.14$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q17",
        "n": 17,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Spherical Trigonometry",
        "difficulty": "medium",
        "lore": "",
        "statement": "An observer is located at geographic latitude $\\varphi = 35^\\circ\\mathrm{N}$. At a certain moment, the local sidereal time is $5^{\\mathrm{h}}20^{\\mathrm{m}}$. A star has equatorial coordinates $\\alpha = 7^{\\mathrm{h}}20^{\\mathrm{m}}$ and $\\delta = +20^\\circ$.<br><br>Calculate the star's altitude above the horizon ($h$) and its azimuth ($A$), measured clockwise from the north.",
        "options": [
            "$h = 59.6^\\circ,\\ A = 111.7^\\circ$",
            "$h = 48.2^\\circ,\\ A = 135.0^\\circ$",
            "$h = 59.6^\\circ,\\ A = 248.3^\\circ$",
            "$h = 35.0^\\circ,\\ A = 111.7^\\circ$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Hour angle:</strong> $H = \\mathrm{LST} - \\alpha = -2^{\\mathrm{h}}00^{\\mathrm{m}} = -30^\\circ$ (star is east of the meridian, so $A < 180^\\circ$).</p><p><strong>Step 2 — Altitude:</strong></p>$$\\sin h = \\sin\\varphi\\sin\\delta + \\cos\\varphi\\cos\\delta\\cos H = \\sin(35^\\circ)\\sin(20^\\circ) + \\cos(35^\\circ)\\cos(20^\\circ)\\cos(-30^\\circ) \\approx 0.8628 \\implies h \\approx 59.6^\\circ.$$<p><strong>Step 3 — Azimuth (clockwise from North):</strong></p>$$\\cos A = \\frac{\\sin\\delta - \\sin\\varphi\\sin h}{\\cos\\varphi\\cos h} \\approx -0.3691, \\qquad \\sin A = -\\frac{\\cos\\delta\\sin H}{\\cos h} > 0 \\implies A \\approx 111.7^\\circ.$$<p><strong>Answer: (A)</strong> $h = 59.6^\\circ,\\ A = 111.7^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q18",
        "n": 18,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Elliptical Orbits",
        "difficulty": "medium",
        "lore": "",
        "statement": "A satellite revolves around Earth in an elliptical orbit. Its minimum and maximum distances from Earth's centre are $r_p = 7000\\ \\mathrm{km}$ and $r_a = 21000\\ \\mathrm{km}$, respectively.<br><br>Given Earth's gravitational parameter $\\mu_E = 3.986 \\times 10^{14}\\ \\mathrm{m^3/s^2}$, calculate the satellite's velocity at periapsis ($v_p$) and its orbital period ($T$).",
        "options": [
            "$v_p = 9.24\\ \\mathrm{km/s},\\ T = 4.58\\ \\mathrm{h}$",
            "$v_p = 7.55\\ \\mathrm{km/s},\\ T = 3.25\\ \\mathrm{h}$",
            "$v_p = 7.55\\ \\mathrm{km/s},\\ T = 2.29\\ \\mathrm{h}$",
            "$v_p = 5.32\\ \\mathrm{km/s},\\ T = 4.58\\ \\mathrm{h}$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Semi-major axis:</strong> $a = \\frac{r_p + r_a}{2} = \\frac{7000.0 + 21000.0}{2} = 14000\\ \\mathrm{km} = 1.4\\times 10^7\\ \\mathrm{m}$.</p><p><strong>Step 2 — Periapsis velocity (vis-viva):</strong></p>$$v_p = \\sqrt{\\mu_E\\left(\\frac{2}{r_p} - \\frac{1}{a}\\right)} = \\sqrt{3.986\\times 10^{14}\\left(\\frac{2}{7\\times 10^6} - \\frac{1}{1.4\\times 10^7}\\right)} \\approx 9.24\\ \\mathrm{km/s}.$$<p><strong>Step 3 — Orbital period:</strong></p>$$T = 2\\pi\\sqrt{\\frac{a^3}{\\mu_E}} \\approx 16486\\ \\mathrm{s} \\approx 4.58\\ \\mathrm{h}.$$<p><strong>Answer: (A)</strong> $v_p = 9.24\\ \\mathrm{km/s},\\ T = 4.58\\ \\mathrm{h}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q19",
        "n": 19,
        "part": "Part II · Intermediate",
        "module": "T6",
        "topic": "Extinction & Luminosity",
        "difficulty": "medium",
        "lore": "",
        "statement": "A star has an apparent magnitude of $m = 8.2$. Its distance from Earth is $250\\ \\mathrm{pc}$, and the interstellar extinction along the line of sight is $A_V = 0.40\\ \\mathrm{magnitudes}$.<br><br>Given that the absolute magnitude of the Sun is $M_\\odot = 4.83$ in the same photometric band, calculate the star's intrinsic absolute magnitude ($M$) and its luminosity relative to the Sun ($L/L_\\odot$). Assume both objects have the same bolometric correction.",
        "options": [
            "$M = 0.81,\\ L/L_\\odot = 40.5$",
            "$M = 1.21,\\ L/L_\\odot = 28.1$",
            "$M = 0.41,\\ L/L_\\odot = 58.7$",
            "$M = 2.00,\\ L/L_\\odot = 13.6$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Intrinsic absolute magnitude (including extinction $A_V$):</strong></p>$$M = m - 5\\log_{10}\\left(\\frac{d}{10\\ \\mathrm{pc}}\\right) - A_V = 8.2 - 5\\log_{10}(25) - 0.40 \\approx 0.81.$$<p><strong>Step 2 — Luminosity ratio relative to the Sun ($M_\\odot = 4.83$):</strong></p>$$\\frac{L}{L_\\odot} = 10^{0.4(M_\\odot - M)} = 10^{0.4(4.83 - 0.81)} \\approx 40.5.$$<p><strong>Answer: (A)</strong> $M = 0.81,\\ L/L_\\odot = 40.5$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q20",
        "n": 20,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Celestial Sphere",
        "difficulty": "medium",
        "lore": "",
        "statement": "Two stars have the following equatorial coordinates:<br>$$\\alpha_1 = 5^{\\mathrm{h}}20^{\\mathrm{m}},\\quad \\delta_1 = +22^\\circ$$ $$\\alpha_2 = 6^{\\mathrm{h}}40^{\\mathrm{m}},\\quad \\delta_2 = +10^\\circ$$ Calculate the angular separation between the two stars on the celestial sphere.",
        "options": [
            "$12.6^\\circ$",
            "$22.6^\\circ$",
            "$30.0^\\circ$",
            "$42.3^\\circ$"
        ],
        "answer": "B",
        "derivation": "<p>Convert right ascensions to degrees: $\\Delta\\alpha = 20^\\circ$. Apply the spherical law of cosines:</p>$$\\cos\\theta = \\sin\\delta_1\\sin\\delta_2 + \\cos\\delta_1\\cos\\delta_2\\cos\\Delta\\alpha = \\sin(22^\\circ)\\sin(10^\\circ) + \\cos(22^\\circ)\\cos(10^\\circ)\\cos(20^\\circ) \\approx 0.9231.$$$$\\theta = \\arccos(0.9231) \\approx 22.6^\\circ.$$<p><strong>Answer: (B)</strong> $22.6^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q21",
        "n": 21,
        "part": "Part III · The Mythical Adventures",
        "module": "T3",
        "topic": "CCD Photometry",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Adventures of Alex Barbu and Robert Badea:</strong> In the beginning, the universe was governed by three ancient and mythical beings: Mihai, Albert, and Matei—keepers of Creation, Time, and Theory. Only together do they possess the complete power of the universe. They supervise the adventures of two legendary astronomers, Alex and Robert, through five cosmic challenges.",
        "statement": "<strong>The Trial of the Two Telescopes</strong><br>Albert, Mihai, and Matei present Alex and Robert with two telescopes and challenge them to determine which observation corresponds to the brighter star. Both telescopes use the same detector and photometric filter, and both measurements use an aperture containing exactly $20\\ \\mathrm{pixels}$.<br><br>• <strong>Alex</strong> records a total of $24,000\\ \\mathrm{counts}$ from his star during an exposure of $20\\ \\mathrm{seconds}$. The sky background contributes $200\\ \\mathrm{counts\\ per\\ pixel}$.<br>• <strong>Robert</strong> records a total of $42,000\\ \\mathrm{counts}$ from his reference star during an exposure of $15\\ \\mathrm{seconds}$. The sky background contributes $100\\ \\mathrm{counts\\ per\\ pixel}$.<br><br>Assuming the net recorded count rate is proportional to the received flux, calculate the ratio of the stars' fluxes, $F_A / F_R$, and their apparent magnitude difference, $m_A - m_R$.",
        "options": [
            "$F_A / F_R = 0.375,\\ m_A - m_R = +1.065$",
            "$F_A / F_R = 1.500,\\ m_A - m_R = -0.440$",
            "$F_A / F_R = 0.750,\\ m_A - m_R = +0.312$",
            "$F_A / F_R = 2.667,\\ m_A - m_R = -1.065$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Subtract aperture sky background</strong> ($20$ pixels) and divide by exposure time:</p><ul><li>Alex: $R_A = \\frac{24,000 - 20\\times 200}{20\\ \\mathrm{s}} = \\frac{20,000}{20} = 1000.0\\ \\mathrm{counts/s}$.</li><li>Robert: $R_R = \\frac{42,000 - 20\\times 100}{15\\ \\mathrm{s}} = \\frac{40,000}{15} = 2666.7\\ \\mathrm{counts/s}$.</li></ul><p><strong>Step 2 — Flux ratio and magnitude difference:</strong></p>$$\\frac{F_A}{F_R} = \\frac{R_A}{R_R} = 0.375, \\qquad m_A - m_R = -2.5\\log_{10}(0.3750) \\approx +1.065.$$<p><strong>Answer: (A)</strong> $F_A/F_R = 0.375,\\ m_A - m_R = +1.065$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q22",
        "n": 22,
        "part": "Part III · The Mythical Adventures",
        "module": "T4",
        "topic": "Binary Star Dynamics",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Adventures of Alex Barbu and Robert Badea:</strong> In the beginning, the universe was governed by three ancient and mythical beings: Mihai, Albert, and Matei—keepers of Creation, Time, and Theory. Only together do they possess the complete power of the universe. They supervise the adventures of two legendary astronomers, Alex and Robert, through five cosmic challenges.",
        "statement": "<strong>The Birth of the Binary Stars</strong><br>Mihai, Albert, and Matei combine their powers to create a mythical binary star system. Two stars, Alexia and Robertia, orbit their common centre of mass with an orbital period of $T = 16\\ \\mathrm{years}$. Their individual orbital semi-major axes, measured relative to the centre of mass, are:<br>$$a_A = 3\\ \\mathrm{AU}, \\qquad a_R = 5\\ \\mathrm{AU}$$ Assuming Newtonian gravitational mechanics and that the binary system is isolated, calculate the total mass of the binary system and the individual masses of Alexia ($M_A$) and Robertia ($M_R$), expressed in solar masses.",
        "options": [
            "$M_A = 1.25,\\ M_R = 0.75,\\ M_{\\mathrm{total}} = 2.00$",
            "$M_A = 0.75,\\ M_R = 1.25,\\ M_{\\mathrm{total}} = 2.00$",
            "$M_A = 1.50,\\ M_R = 0.50,\\ M_{\\mathrm{total}} = 2.00$",
            "$M_A = 1.00,\\ M_R = 1.00,\\ M_{\\mathrm{total}} = 2.00$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Total mass from Kepler's third law</strong> ($a = a_A + a_R = 8\\ \\mathrm{AU}$, $T = 16\\ \\mathrm{yr}$):</p>$$M_{\\mathrm{total}} = M_A + M_R = \\frac{a^3}{T^2} = \\frac{8^3}{16^2} = \\frac{512}{256} = 2.00\\ M_\\odot.$$<p><strong>Step 2 — Centre-of-mass balance</strong> ($M_A a_A = M_R a_R$):</p>$$M_A = M_{\\mathrm{total}}\\frac{a_R}{a_A + a_R} = 2.00\\times\\frac{5}{8} = 1.25\\ M_\\odot, \\qquad M_R = 2.00 - 1.25 = 0.75\\ M_\\odot.$$<p><strong>Answer: (A)</strong> $M_A = 1.25,\\ M_R = 0.75,\\ M_{\\mathrm{total}} = 2.00$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q23",
        "n": 23,
        "part": "Part III · The Mythical Adventures",
        "module": "T1",
        "topic": "Coordinate Transformations",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Adventures of Alex Barbu and Robert Badea:</strong> In the beginning, the universe was governed by three ancient and mythical beings: Mihai, Albert, and Matei—keepers of Creation, Time, and Theory. Only together do they possess the complete power of the universe. They supervise the adventures of two legendary astronomers, Alex and Robert, through five cosmic challenges.",
        "statement": "<strong>The Celestial Scroll</strong><br>Matei reveals an ancient celestial map containing the equatorial coordinates of a newly created star:<br>$$\\alpha = 8^{\\mathrm{h}}30^{\\mathrm{m}}, \\qquad \\delta = +25^\\circ$$ Alex and Robert must translate these coordinates into the ecliptic coordinate system. Given that the obliquity of the ecliptic is $\\varepsilon = 23.44^\\circ$, determine the star's ecliptic longitude ($\\lambda$) and ecliptic latitude ($\\beta$).",
        "options": [
            "$\\lambda = 123.68^\\circ,\\ \\beta = +5.84^\\circ$",
            "$\\lambda = 127.50^\\circ,\\ \\beta = +25.00^\\circ$",
            "$\\lambda = 118.42^\\circ,\\ \\beta = -5.84^\\circ$",
            "$\\lambda = 135.00^\\circ,\\ \\beta = +10.00^\\circ$"
        ],
        "answer": "A",
        "derivation": "<p>Convert $\\alpha = 127.5^\\circ$ and apply the equatorial-to-ecliptic transformation ($\\varepsilon = 23.44^\\circ$):</p>$$\\sin\\beta = \\sin\\delta\\cos\\varepsilon - \\cos\\delta\\sin\\varepsilon\\sin\\alpha \\approx 0.1017 \\implies \\beta \\approx +5.84^\\circ.$$$$\\tan\\lambda = \\frac{\\sin\\alpha\\cos\\varepsilon + \\tan\\delta\\sin\\varepsilon}{\\cos\\alpha} \\implies \\lambda \\approx 123.68^\\circ$$<p>(using quadrant-aware $\\mathrm{atan2}$ since $\\cos\\alpha < 0$ places $\\lambda$ in the second quadrant).</p><p><strong>Answer: (A)</strong> $\\lambda = 123.68^\\circ,\\ \\beta = +5.84^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q24",
        "n": 24,
        "part": "Part III · The Mythical Adventures",
        "module": "T10",
        "topic": "Surface Brightness",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Adventures of Alex Barbu and Robert Badea:</strong> In the beginning, the universe was governed by three ancient and mythical beings: Mihai, Albert, and Matei—keepers of Creation, Time, and Theory. Only together do they possess the complete power of the universe. They supervise the adventures of two legendary astronomers, Alex and Robert, through five cosmic challenges.",
        "statement": "<strong>The Creation of a Galaxy</strong><br>Matei creates a perfectly circular galaxy with a uniform distribution of light. Alex and Robert observe the galaxy and measure its total integrated apparent magnitude to be $m = 9.0$. Its apparent angular diameter is $3.0'$.<br><br>Determine the galaxy's mean surface brightness, expressed in magnitudes per square arcsecond ($\\mathrm{mag/arcsec^2}$).",
        "options": [
            "$18.82\\ \\mathrm{mag/arcsec^2}$",
            "$20.01\\ \\mathrm{mag/arcsec^2}$",
            "$21.45\\ \\mathrm{mag/arcsec^2}$",
            "$22.76\\ \\mathrm{mag/arcsec^2}$"
        ],
        "answer": "B",
        "derivation": "<p>The angular radius is $r = 1.5' = 90''$, giving an area $A = \\pi r^2 = \\pi(90'')^2 \\approx 25446.9\\ \\mathrm{arcsec^2}$.</p><p><strong>Mean surface brightness:</strong></p>$$\\mu = m + 2.5\\log_{10}(A) = 9.0 + 2.5\\log_{10}(25446.9) \\approx 20.01\\ \\mathrm{mag/arcsec^2}.$$<p><strong>Answer: (B)</strong> $20.01\\ \\mathrm{mag/arcsec^2}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q25",
        "n": 25,
        "part": "Part III · The Mythical Adventures",
        "module": "T1",
        "topic": "Horizontal to Equatorial",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Adventures of Alex Barbu and Robert Badea:</strong> In the beginning, the universe was governed by three ancient and mythical beings: Mihai, Albert, and Matei—keepers of Creation, Time, and Theory. Only together do they possess the complete power of the universe. They supervise the adventures of two legendary astronomers, Alex and Robert, through five cosmic challenges.",
        "statement": "<strong>The Lost Astronomers</strong><br>Alex and Robert arrive at a mysterious observatory built through the combined powers of the three gods at latitude $\\varphi = 40^\\circ\\mathrm{N}$. One night, its telescope detects a mysterious star at an altitude of $h = 35^\\circ$ and an azimuth of $A = 110^\\circ$, measured clockwise from the north.<br><br>Determine the star's declination ($\\delta$) and hour angle ($H$), expressed in degrees. Consider positive hour angles to be west of the meridian.",
        "options": [
            "$\\delta = +8.86^\\circ,\\ H = -51.17^\\circ$",
            "$\\delta = +20.0^\\circ,\\ H = -35.0^\\circ$",
            "$\\delta = 8.86^\\circ,\\ H = +51.17^\\circ$",
            "$\\delta = +35.0^\\circ,\\ H = -40.0^\\circ$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Declination</strong> (horizontal-to-equatorial spherical cosine law):</p>$$\\sin\\delta = \\sin\\varphi\\sin h + \\cos\\varphi\\cos h\\cos A = \\sin(40^\\circ)\\sin(35^\\circ) + \\cos(40^\\circ)\\cos(35^\\circ)\\cos(110^\\circ) \\approx 0.1541 \\implies \\delta \\approx +8.86^\\circ.$$<p><strong>Step 2 — Hour angle</strong> (since $A = 110^\\circ < 180^\\circ$, the star is east of the meridian, so $H < 0$):</p>$$\\sin H = -\\frac{\\cos h\\sin A}{\\cos\\delta} \\approx -0.7791, \\quad \\cos H = \\frac{\\sin h - \\sin\\varphi\\sin\\delta}{\\cos\\varphi\\cos\\delta} \\approx 0.6270 \\implies H \\approx -51.17^\\circ.$$<p><strong>Answer: (A)</strong> $\\delta = +8.86^\\circ,\\ H = -51.17^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q26",
        "n": 26,
        "part": "Part IV · The POTD War",
        "module": "T1",
        "topic": "Radial Free-Fall",
        "difficulty": "hard",
        "lore": "<strong>Part IV — The POTD War (Astronomical Anomalies):</strong> Mihai, Albert, and Matei, the three primordial gods of Theory, Time, and Creation, watched the POTD War reach its climax. The mythical astronomer Alex and his brilliant sidekick Robert were locked in a desperate battle of wits against their nemesis, the Shadow Observer.",
        "statement": "<strong>I. The Gravity Trap</strong><br>The Shadow Observer struck first, tearing a rift in the spacetime continuum to instantly collapse a nearby star into a point-mass singularity of mass $M$. Alex and Robert's starcruiser, initially completely at rest at a distance $R_0$ from the singularity, immediately began to plummet toward the center.<br><br>\"We need to fire the emergency warp engines,\" Robert shouted, his hands flying across the terminal. \"But the engines need an exact countdown to synchronize with the singularity's event horizon!\"<br><br><strong>Which equation gives the exact free-fall time $t_{ff}$ it will take for the starcruiser to fall from rest at distance $R_0$ to the singularity at $r = 0$?</strong>",
        "options": [
            "$t_{ff} = \\pi \\sqrt{\\frac{R_0^3}{GM}}$",
            "$t_{ff} = \\frac{\\pi}{2} \\sqrt{\\frac{R_0^3}{2GM}}$",
            "$t_{ff} = \\frac{2\\pi}{3} \\sqrt{\\frac{R_0^3}{GM}}$",
            "$t_{ff} = \\frac{\\pi}{4} \\sqrt{\\frac{R_0^3}{GM}}$"
        ],
        "answer": "B",
        "derivation": "<p>Treat radial free-fall from rest at $R_0$ as the degenerate limit ($e \\to 1$) of a Keplerian ellipse with apoapsis $R_0$ and periapsis $0$, hence semi-major axis $a = R_0/2$.</p><p>The fall from apoapsis to periapsis takes exactly half an orbital period:</p>$$t_{ff} = \\frac{T}{2} = \\pi\\sqrt{\\frac{a^3}{GM}} = \\pi\\sqrt{\\frac{(R_0/2)^3}{GM}} = \\frac{\\pi}{2}\\sqrt{\\frac{R_0^3}{2GM}}.$$<p><strong>Answer: (B)</strong> $t_{ff} = \\frac{\\pi}{2}\\sqrt{\\frac{R_0^3}{2GM}}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q27",
        "n": 27,
        "part": "Part IV · The POTD War",
        "module": "T10",
        "topic": "Dark Matter Halo",
        "difficulty": "hard",
        "lore": "<strong>Part IV — The POTD War (Astronomical Anomalies):</strong> Mihai, Albert, and Matei, the three primordial gods of Theory, Time, and Creation, watched the POTD War reach its climax. The mythical astronomer Alex and his brilliant sidekick Robert were locked in a desperate battle of wits against their nemesis, the Shadow Observer.",
        "statement": "<strong>II. The Invisible Barricade</strong><br>Narrowly escaping the singularity, the duo found their path blocked by a colossal, invisible vortex. \"Dark matter,\" Albert said. \"Let's see if they understand the geometry of what they cannot see.\"<br><br>Robert analyzed the gravitational lensing around the vortex and determined it was a spherical dark matter halo whose density follows the profile:<br>$$\\rho(r) = \\frac{\\rho_0}{1 + (r/a)^2}$$ where $\\rho_0 = 0.05\\ M_\\odot/\\mathrm{pc}^3$ is the central density and $a = 5\\ \\mathrm{kpc}$ is the scale radius. To blast a tunnel through it, their deflector shields needed to be calibrated to the exact total mass $M(R)$ enclosed within their current distance $R = 2.5\\ \\mathrm{kpc}$ from the vortex core.<br><br>Mihai and Albert whisper to them: <em>\"You should know that $\\int \\frac{x^2}{1+x^2}\\,dx = x - \\arctan x + C$.\"</em><br><br><strong>What is the total enclosed mass $M(R)$ of the dark matter vortex within $R = 2.5\\ \\mathrm{kpc}$?</strong>",
        "options": [
            "$1.75 \\cdot 10^{10}\\ M_\\odot$",
            "$2.86 \\cdot 10^9\\ M_\\odot$",
            "$3.27 \\cdot 10^9\\ M_\\odot$",
            "$4.11 \\cdot 10^{10}\\ M_\\odot$"
        ],
        "answer": "B",
        "derivation": "<p>Integrate the spherical density profile $\\rho(r) = \\frac{\\rho_0}{1+(r/a)^2}$ with substitution $x = r/a$ ($a = 5000\\ \\mathrm{pc}$, upper limit $x_R = R/a = 2.5/5.0 = 0.5$):</p>$$M(R) = \\int_0^R 4\\pi r^2 \\rho(r)\\,dr = 4\\pi\\rho_0 a^3 \\int_0^{x_R} \\frac{x^2}{1+x^2}\\,dx = 4\\pi\\rho_0 a^3\\left(x_R - \\arctan x_R\\right).$$<p>Substituting $\\rho_0 = 0.05\\ M_\\odot/\\mathrm{pc}^3$, $a^3 = 1.25\\times 10^{11}\\ \\mathrm{pc}^3$, and $0.5 - \\arctan(0.5) \\approx 0.036352$:</p>$$M(R) = 4\\pi(0.05)(1.25\\times 10^{11})(0.036352) \\approx 2.86\\times 10^9\\ M_\\odot.$$<p><strong>Answer: (B)</strong> $2.86\\cdot 10^9\\ M_\\odot$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q28",
        "n": 28,
        "part": "Part IV · The POTD War",
        "module": "T2",
        "topic": "Radiative Cooling",
        "difficulty": "hard",
        "lore": "<strong>Part IV — The POTD War (Astronomical Anomalies):</strong> Mihai, Albert, and Matei, the three primordial gods of Theory, Time, and Creation, watched the POTD War reach its climax. The mythical astronomer Alex and his brilliant sidekick Robert were locked in a desperate battle of wits against their nemesis, the Shadow Observer.",
        "statement": "<strong>III. The Plasma Shield</strong><br>The Shadow Observer, infuriated by their progress, fired a beam of pure relativistic antimatter at their ship. \"I've got this!\" Robert yelled. Drawing upon the powers of creation bestowed by Matei, Robert conjured a massive sphere of perfectly opaque plasma in front of their ship to absorb the blast.<br><br>The plasma sphere had a constant radius $R$ and a constant heat capacity $C$. Upon absorbing the blast, it spiked to an initial temperature $T_0$. To drop the shields and resume their attack, Alex and Robert had to wait for the plasma sphere to cool down to a safe temperature $T_f$ purely by radiating energy away into the vacuum of space as a perfect blackbody.<br><br><strong>How much time $t$ will it take for the plasma sphere to cool from $T_0$ to $T_f$?</strong>",
        "options": [
            "$t = \\frac{C}{4\\pi R^2 \\sigma} \\left(T_f^{-4} - T_0^{-4}\\right)$",
            "$t = \\frac{C}{16\\pi R^2 \\sigma} \\left(T_f^{-2} - T_0^{-2}\\right)$",
            "$t = \\frac{C}{12\\pi R^2 \\sigma} \\left(T_f^{-3} - T_0^{-3}\\right)$",
            "$t = \\frac{C}{4\\pi R^2 \\sigma} \\ln\\left(\\frac{T_0}{T_f}\\right)$"
        ],
        "answer": "C",
        "derivation": "<p>By the Stefan–Boltzmann law, the sphere loses thermal energy at rate</p>$$C\\frac{dT}{dt} = -4\\pi R^2\\sigma T^4.$$<p>Separate variables and integrate from $T_0$ at $t=0$ to $T_f$ at time $t$:</p>$$\\int_{T_0}^{T_f} T^{-4}\\,dT = -\\frac{4\\pi R^2\\sigma}{C} t \\implies -\\frac{1}{3}\\left(T_f^{-3} - T_0^{-3}\\right) = -\\frac{4\\pi R^2\\sigma}{C} t \\implies t = \\frac{C}{12\\pi R^2\\sigma}\\left(T_f^{-3} - T_0^{-3}\\right).$$<p><strong>Answer: (C)</strong> $t = \\frac{C}{12\\pi R^2\\sigma}(T_f^{-3} - T_0^{-3})$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q29",
        "n": 29,
        "part": "Part IV · The POTD War",
        "module": "T5",
        "topic": "Limb Darkening & Specific Intensity",
        "difficulty": "hard",
        "lore": "<strong>Part IV — The POTD War (Astronomical Anomalies):</strong> Mihai, Albert, and Matei, the three primordial gods of Theory, Time, and Creation, watched the POTD War reach its climax. The mythical astronomer Alex and his brilliant sidekick Robert were locked in a desperate battle of wits against their nemesis, the Shadow Observer.",
        "statement": "<strong>IV. The Blinding Nova</strong><br>\"It's time to end this,\" Alex declared as the plasma shield finally dissipated. With the gods watching in approval, Alex and Robert engineered a synthetic star of radius $R$, custom-designed to unleash a blinding beam of light directly at the Shadow Observer's ship located at a vast distance $d \\gg R$.<br><br>To maximize the beam's focus, they gave the star a severe limb-darkening profile: the specific intensity of radiation emerging from the star's surface followed the law:<br>$$I(\\theta) = I_0 \\cos(\\theta)$$ where $\\theta$ is the angle between the surface normal and the line of sight to the observer.<br><br><strong>What is the exact total flux $F$ received by the Shadow Observer at distance $d$?</strong>",
        "options": [
            "$F = \\pi I_0 \\left(\\frac{R}{d}\\right)^2$",
            "$F = \\frac{2\\pi}{3} I_0 \\left(\\frac{R}{d}\\right)^2$",
            "$F = \\frac{4\\pi}{3} I_0 \\left(\\frac{R}{d}\\right)^2$",
            "$F = \\frac{\\pi}{2} I_0 \\left(\\frac{R}{d}\\right)^2$"
        ],
        "answer": "B",
        "derivation": "<p>At distance $d \\gg R$, an annular ring on the stellar disk at angle $\\theta$ from the sub-observer point has projected radius $b = R\\sin\\theta$ and subtends solid angle $d\\Omega = \\frac{2\\pi b\\,db}{d^2} = \\frac{2\\pi R^2}{d^2}\\sin\\theta\\cos\\theta\\,d\\theta$.</p><p>Integrating $dF = I(\\theta)\\,d\\Omega$ over the visible hemisphere ($0 \\le \\theta \\le \\pi/2$, substituting $\\mu = \\cos\\theta$):</p>$$F = \\int_0^{\\pi/2} (I_0\\cos\\theta)\\,\\frac{2\\pi R^2}{d^2}\\sin\\theta\\cos\\theta\\,d\\theta = 2\\pi I_0\\left(\\frac{R}{d}\\right)^2 \\int_0^1 \\mu^2\\,d\\mu = \\frac{2\\pi}{3} I_0\\left(\\frac{R}{d}\\right)^2.$$<p><strong>Answer: (B)</strong> $F = \\frac{2\\pi}{3}I_0(R/d)^2$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1A-Q30",
        "n": 30,
        "part": "Part IV · The POTD War",
        "module": "T12",
        "topic": "Cosmological Event Horizons",
        "difficulty": "hard",
        "lore": "<strong>Part IV — The POTD War (Astronomical Anomalies):</strong> Mihai, Albert, and Matei, the three primordial gods of Theory, Time, and Creation, watched the POTD War reach its climax. The mythical astronomer Alex and his brilliant sidekick Robert were locked in a desperate battle of wits against their nemesis, the Shadow Observer.",
        "statement": "<strong>V. The Pocket Universe</strong><br>Seeking to end the POTD War, the Shadow Observer opened a dimensional rift to banish Alex Barbu and Robert Badea into an endless void. However, a critical malfunction in his spatial targeting sensors caused the rift to backfire, sucking him into the empty pocket universe himself.<br><br>Above him, the colossal visages of Mihai, Albert, and Matei materialized to judge his hubris. The gods filled the void with an ethereal fluid having equation-of-state parameter $w = -1/2$. Let the present time be $t = t_0$. This universe is perfectly flat ($k = 0$), and its current scale factor is $a(t_0) = 1$.<br><br>Finally, the gods tore open a glowing white escape portal at a current proper distance $D_p(t_0) = 4ct_0$ away from the Shadow Observer and gifted him a ship capable of traveling at the speed of light, $c$, through local comoving space. <em>\"Reach the portal, and you are free,\"</em> the gods spoke in unison.<br><br><strong>What is the maximum comoving distance $\\chi_{\\max}$ the Shadow Observer can ever reach, and does he survive the gods' test?</strong>",
        "options": [
            "$\\chi_{\\max} = 3ct_0$. He does not survive, as the portal's comoving distance of $4ct_0$ lies forever beyond his event horizon.",
            "$\\chi_{\\max} = \\infty$. He survives, as the expansion of the universe decelerates, allowing him to eventually reach any finite comoving distance.",
            "$\\chi_{\\max} = 4ct_0$. He does not survive, as he would mathematically only reach the portal at $t = \\infty$, never actually crossing it.",
            "$\\chi_{\\max} = 5ct_0$. He survives, as the event horizon expands fast enough to encompass the portal, allowing him to cross the threshold."
        ],
        "answer": "A",
        "derivation": "<p>In a flat ($k=0$) FLRW universe dominated by a fluid with equation of state $w$, the scale factor grows as $a(t) \\propto t^{\\frac{2}{3(1+w)}}$. For $w = -1/2$ and $a(t_0) = 1$:</p>$$a(t) = \\left(\\frac{t}{t_0}\\right)^{\\frac{2}{3(1/2)}} = \\left(\\frac{t}{t_0}\\right)^{4/3}.$$<p>Because the universe accelerates ($w < -1/3$), a cosmological event horizon exists. The maximum comoving distance a light-speed signal leaving at $t_0$ can ever traverse is:</p>$$\\chi_{\\max} = \\int_{t_0}^\\infty \\frac{c\\,dt}{a(t)} = c t_0^{4/3} \\int_{t_0}^\\infty t^{-4/3}\\,dt = c t_0^{4/3}\\left[-3t^{-1/3}\\right]_{t_0}^\\infty = 3ct_0.$$<p>At $t_0$ with $a(t_0) = 1$, the portal's comoving coordinate is $\\chi_p = D_p(t_0) = 4ct_0 > 3ct_0$, so it lies forever outside his event horizon.</p><p><strong>Answer: (A)</strong> $\\chi_{\\max} = 3ct_0$; he does not survive.</p>",
        "derivationSource": "unofficial"
    }
];

/** @type {import('./schema.js').SacQuestion[]} */
const PAPER_B = [
    {
        "id": "R1B-Q1",
        "n": 1,
        "part": "Part I · Fundamentals",
        "module": "T2",
        "topic": "Photometry & Magnitudes",
        "difficulty": "easy",
        "lore": "",
        "statement": "Two stars have apparent fluxes $F_A$ and $F_B$, with their ratio being $F_A / F_B = 1000$. Calculate the difference between their apparent magnitudes, $m_A - m_B$.",
        "options": [
            "$-5.0$",
            "$-7.5$",
            "$+5.0$",
            "$+7.5$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Pogson's magnitude-flux relation:</strong></p>$$m_A - m_B = -2.5\\log_{10}\\left(\\frac{F_A}{F_B}\\right) = -2.5\\log_{10}(1000) = -7.5.$$<p><strong>Answer: (B)</strong> $-7.5$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q2",
        "n": 2,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Gravitation",
        "difficulty": "easy",
        "lore": "",
        "statement": "A satellite of mass $800\\ \\mathrm{kg}$ is orbiting Earth at a distance of $8.0 \\times 10^6\\ \\mathrm{m}$ from its centre. Calculate the gravitational force exerted on the satellite by Earth.",
        "options": [
            "$4.98 \\times 10^3\\ \\mathrm{N}$",
            "$3.74 \\times 10^3\\ \\mathrm{N}$",
            "$6.22 \\times 10^3\\ \\mathrm{N}$",
            "$2.49 \\times 10^3\\ \\mathrm{N}$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Newton's law of universal gravitation:</strong></p>$$F = \\frac{G M_E m}{r^2} = \\frac{\\mu_E m}{r^2} = \\frac{(3.986\\times 10^{14})( 800 )}{(8.0\\times 10^6)^2} \\approx 4.98\\times 10^3\\ \\mathrm{N}.$$<p><strong>Answer: (A)</strong> $4.98\\times 10^3\\ \\mathrm{N}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q3",
        "n": 3,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "easy",
        "lore": "",
        "statement": "A star has a right ascension of $8^{\\mathrm{h}}20^{\\mathrm{m}}$. Express its right ascension in degrees.",
        "options": [
            "$115^\\circ$",
            "$125^\\circ$",
            "$130^\\circ$",
            "$140^\\circ$"
        ],
        "answer": "B",
        "derivation": "<p>Since $24^{\\mathrm{h}} = 360^\\circ$, each hour is $15^\\circ$ and each minute is $0.25^\\circ$:</p>$$\\alpha = \\left(8 + \\frac{20}{60}\\right)\\times 15^\\circ = 125^\\circ.$$<p><strong>Answer: (B)</strong> $125^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q4",
        "n": 4,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Orbital Mechanics",
        "difficulty": "easy",
        "lore": "",
        "statement": "A satellite is moving in a circular orbit around Earth at a distance of $8.0 \\times 10^6\\ \\mathrm{m}$ from Earth's centre. Calculate its orbital velocity.",
        "options": [
            "$6.25\\ \\mathrm{km/s}$",
            "$7.06\\ \\mathrm{km/s}$",
            "$7.55\\ \\mathrm{km/s}$",
            "$8.42\\ \\mathrm{km/s}$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Circular orbital velocity:</strong></p>$$v = \\sqrt{\\frac{\\mu_E}{r}} = \\sqrt{\\frac{3.986\\times 10^{14}}{8.0\\times 10^6}} \\approx 7059\\ \\mathrm{m/s} = 7.06\\ \\mathrm{km/s}.$$<p><strong>Answer: (B)</strong> $7.06\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q5",
        "n": 5,
        "part": "Part I · Fundamentals",
        "module": "T2",
        "topic": "Photometry & Magnitudes",
        "difficulty": "easy",
        "lore": "",
        "statement": "An astronomical object has an apparent magnitude of $-12.6$. Another object is observed to be $1000$ times fainter. Calculate the apparent magnitude of the second object.",
        "options": [
            "$-20.1$",
            "$-17.6$",
            "$-5.1$",
            "$-2.6$"
        ],
        "answer": "C",
        "derivation": "<p>An object $1000$ times fainter has a larger (less negative) apparent magnitude by $\\Delta m = 2.5\\log_{10}(1000) = +7.5$:</p>$$m_2 = -12.6 + 7.5 = -5.1.$$<p><strong>Answer: (C)</strong> $-5.1$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q6",
        "n": 6,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Orbital Mechanics",
        "difficulty": "easy",
        "lore": "",
        "statement": "A satellite moves in a circular orbit around Earth with an orbital radius of $8.0 \\times 10^6\\ \\mathrm{m}$. Calculate its orbital period in minutes.",
        "options": [
            "$97.2\\ \\mathrm{min}$",
            "$118.7\\ \\mathrm{min}$",
            "$108.4\\ \\mathrm{min}$",
            "$132.5\\ \\mathrm{min}$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Kepler's third law for a circular Earth orbit:</strong></p>$$T = 2\\pi\\sqrt{\\frac{r^3}{\\mu_E}} = 2\\pi\\sqrt{\\frac{(8.0\\times 10^6)^3}{3.986\\times 10^{14}}} \\approx 7121\\ \\mathrm{s} \\approx 118.7\\ \\mathrm{min}.$$<p><strong>Answer: (B)</strong> $118.7\\ \\mathrm{min}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q7",
        "n": 7,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "easy",
        "lore": "",
        "statement": "At a certain moment, the local sidereal time is $16^{\\mathrm{h}}40^{\\mathrm{m}}$. A star has a right ascension of $13^{\\mathrm{h}}10^{\\mathrm{m}}$. Calculate its hour angle in hours and degrees.",
        "options": [
            "$+2^{\\mathrm{h}}30^{\\mathrm{m}} = 37.5^\\circ$",
            "$-3^{\\mathrm{h}}30^{\\mathrm{m}} = -52.5^\\circ$",
            "$+3^{\\mathrm{h}}30^{\\mathrm{m}} = 52.5^\\circ$",
            "$+4^{\\mathrm{h}}30^{\\mathrm{m}} = 67.5^\\circ$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Hour angle:</strong> $H = \\mathrm{LST} - \\alpha$.</p>$$H = 16^{\\mathrm{h}}40^{\\mathrm{m}} - 13^{\\mathrm{h}}10^{\\mathrm{m}} = +3^{\\mathrm{h}}30^{\\mathrm{m}} = +3.50\\ \\mathrm{h} \\times 15^\\circ/\\mathrm{h} = +52.5^\\circ.$$<p><strong>Answer: (C)</strong> $+3^{\\mathrm{h}}30^{\\mathrm{m}} = 52.5^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q8",
        "n": 8,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Gravitation",
        "difficulty": "easy",
        "lore": "",
        "statement": "An object is located at an altitude equal to twice Earth's radius above its surface. Calculate the gravitational acceleration at that altitude, assuming Earth's gravitational acceleration at the surface is $9.81\\ \\mathrm{m/s^2}$.",
        "options": [
            "$4.91\\ \\mathrm{m/s^2}$",
            "$2.45\\ \\mathrm{m/s^2}$",
            "$3.27\\ \\mathrm{m/s^2}$",
            "$1.09\\ \\mathrm{m/s^2}$"
        ],
        "answer": "D",
        "derivation": "<p>At altitude $h = 2\\,R_E$, the distance from Earth's centre is $r = R_E + h = 3\\,R_E$.</p>$$g(r) = g_0\\left(\\frac{R_E}{r}\\right)^2 = \\frac{9.81}{3^2} = \\frac{9.81}{9} \\approx 1.09\\ \\mathrm{m/s^2}.$$<p><strong>Answer: (D)</strong> $1.09\\ \\mathrm{m/s^2}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q9",
        "n": 9,
        "part": "Part I · Fundamentals",
        "module": "T4",
        "topic": "Distance Modulus",
        "difficulty": "easy",
        "lore": "",
        "statement": "A star has an absolute magnitude of $M = +3.5$ and is located at a distance of $1000\\ \\mathrm{pc}$. Calculate its apparent magnitude, neglecting interstellar extinction.",
        "options": [
            "$+8.5$",
            "$+11.0$",
            "$+13.5$",
            "$+16.0$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Distance modulus (no extinction):</strong></p>$$m = M + 5\\log_{10}\\left(\\frac{d}{10\\ \\mathrm{pc}}\\right) = +3.5 + 5\\log_{10}(100) = +3.5 + 10.0 = +13.5.$$<p><strong>Answer: (C)</strong> $+13.5$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q10",
        "n": 10,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Orbital Mechanics",
        "difficulty": "easy",
        "lore": "",
        "statement": "Calculate the escape velocity from the surface of the Earth ($M_E = 5.97 \\times 10^{24}\\ \\mathrm{kg}$, $R_E = 6.37 \\times 10^6\\ \\mathrm{m}$).",
        "options": [
            "$7.91\\ \\mathrm{km/s}$",
            "$11.18\\ \\mathrm{km/s}$",
            "$9.81\\ \\mathrm{km/s}$",
            "$14.05\\ \\mathrm{km/s}$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Surface escape velocity:</strong></p>$$v_{\\mathrm{esc}} = \\sqrt{\\frac{2GM}{R}} = \\sqrt{\\frac{2(6.67\\times 10^{-11})(5.97\\times 10^{24})}{6.37\\times 10^6}} \\approx 11181\\ \\mathrm{m/s} = 11.18\\ \\mathrm{km/s}.$$<p><strong>Answer: (B)</strong> $11.18\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q11",
        "n": 11,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "easy",
        "lore": "",
        "statement": "An observer is located at latitude $\\varphi = 50^\\circ\\mathrm{N}$. A star has declination $\\delta = +15^\\circ$ and is crossing the upper meridian. Calculate the altitude of the star above the horizon at that moment.",
        "options": [
            "$45^\\circ$",
            "$55^\\circ$",
            "$65^\\circ$",
            "$75^\\circ$"
        ],
        "answer": "B",
        "derivation": "<p>At upper culmination, the zenith distance is $z = |\\varphi - \\delta| = |50^\\circ - 15^\\circ| = 35^\\circ$.</p>$$h = 90^\\circ - z = 90^\\circ - 35^\\circ = 55^\\circ.$$<p><strong>Answer: (B)</strong> $55^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q12",
        "n": 12,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Kepler's Laws",
        "difficulty": "easy",
        "lore": "",
        "statement": "A planet revolves around the Sun in an elliptical orbit with a semi-major axis of $9\\ \\mathrm{AU}$. Calculate its orbital period in Earth years. Assume Earth's orbital period is one year.",
        "options": [
            "$9\\ \\mathrm{years}$",
            "$18\\ \\mathrm{years}$",
            "$27\\ \\mathrm{years}$",
            "$81\\ \\mathrm{years}$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Kepler's third law in Solar System units</strong> ($T$ in years, $a$ in AU):</p>$$T^2 = a^3 \\implies T = a^{3/2} = 9^{3/2} = 27\\ \\mathrm{years}.$$<p><strong>Answer: (C)</strong> $27\\ \\mathrm{years}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q13",
        "n": 13,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Kepler's Laws",
        "difficulty": "easy",
        "lore": "",
        "statement": "Two satellites orbit the same planet in circular orbits. The orbital radius of the second satellite is nine times greater than that of the first. If the first satellite has an orbital period of $60\\ \\mathrm{minutes}$, calculate the orbital period of the second satellite.",
        "options": [
            "$540\\ \\mathrm{min}$",
            "$1080\\ \\mathrm{min}$",
            "$1620\\ \\mathrm{min}$",
            "$2160\\ \\mathrm{min}$"
        ],
        "answer": "C",
        "derivation": "<p>By Kepler's third law ($T \\propto r^{3/2}$):</p>$$T_2 = T_1\\left(\\frac{r_2}{r_1}\\right)^{3/2} = 60\\ \\mathrm{min} \\times 9^{3/2} = 60 \\times 27 = 1620\\ \\mathrm{min}.$$<p><strong>Answer: (C)</strong> $1620\\ \\mathrm{min}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q14",
        "n": 14,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Orbital Energy",
        "difficulty": "easy",
        "lore": "",
        "statement": "A satellite of mass $1200\\ \\mathrm{kg}$ moves in a circular orbit around Earth at a distance of $8.0 \\times 10^6\\ \\mathrm{m}$ from its centre. Calculate its total mechanical energy.",
        "options": [
            "$-1.49 \\times 10^{10}\\ \\mathrm{J}$",
            "$-5.97 \\times 10^{10}\\ \\mathrm{J}$",
            "$-2.99 \\times 10^{10}\\ \\mathrm{J}$",
            "$-8.96 \\times 10^{10}\\ \\mathrm{J}$"
        ],
        "answer": "C",
        "derivation": "<p>For a circular orbit, the virial theorem gives $E = K + U = -\\frac{GM_E m}{2r} = -\\frac{\\mu_E m}{2r}$:</p>$$E = -\\frac{(3.986\\times 10^{14})(1200)}{2(8.0\\times 10^6)} \\approx -2.99\\times 10^{10}\\ \\mathrm{J}.$$<p><strong>Answer: (C)</strong> $-2.99\\times 10^{10}\\ \\mathrm{J}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q15",
        "n": 15,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Synodic Configurations",
        "difficulty": "easy",
        "lore": "",
        "statement": "Two planets orbit the same star in the same direction. Their orbital periods are $2\\ \\mathrm{years}$ and $6\\ \\mathrm{years}$, respectively. Calculate their synodic period.",
        "options": [
            "$1.5\\ \\mathrm{years}$",
            "$2.0\\ \\mathrm{years}$",
            "$4.0\\ \\mathrm{years}$",
            "$3.0\\ \\mathrm{years}$"
        ],
        "answer": "D",
        "derivation": "<p><strong>Synodic period for prograde orbits:</strong></p>$$\\frac{1}{S} = \\left|\\frac{1}{T_1} - \\frac{1}{T_2}\\right| = \\frac{1}{2} - \\frac{1}{6} = \\frac{4}{12} \\implies S = 3.0\\ \\mathrm{years}.$$<p><strong>Answer: (D)</strong> $3.0\\ \\mathrm{years}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q16",
        "n": 16,
        "part": "Part II · Intermediate",
        "module": "T2",
        "topic": "Binary Photometry",
        "difficulty": "medium",
        "lore": "",
        "statement": "Two stars are observed simultaneously through the same photometric filter. Their apparent magnitudes are $m_1 = 2.0$ and $m_2 = 3.0$. What is the apparent magnitude of the system?",
        "options": [
            "$1.25$",
            "$1.64$",
            "$2.00$",
            "$2.50$"
        ],
        "answer": "B",
        "derivation": "<p>Add the fluxes ($F \\propto 10^{-0.4m}$) and convert back to magnitude:</p>$$m_{\\mathrm{tot}} = m_1 - 2.5\\log_{10}\\left(1 + 10^{-0.4(m_2 - m_1)}\\right) = 2.0 - 2.5\\log_{10}(1 + 10^{-0.4}) \\approx 2.0 - 0.364 = 1.64.$$<p><strong>Answer: (B)</strong> $1.64$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q17",
        "n": 17,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Spherical Trigonometry",
        "difficulty": "medium",
        "lore": "",
        "statement": "An observer is located at geographic latitude $\\varphi = 40^\\circ\\mathrm{N}$. At a certain moment, the local sidereal time is $6^{\\mathrm{h}}40^{\\mathrm{m}}$. A star has equatorial coordinates $\\alpha = 8^{\\mathrm{h}}40^{\\mathrm{m}}$ and $\\delta = +25^\\circ$.<br><br>Calculate the star's altitude above the horizon ($h$) and its azimuth ($A$), measured clockwise from the north.",
        "options": [
            "$h = 60.8^\\circ,\\ A = 111.7^\\circ$",
            "$h = 50.2^\\circ,\\ A = 125.0^\\circ$",
            "$h = 60.4^\\circ,\\ A = 255.7^\\circ$",
            "$h = 40.0^\\circ,\\ A = 104.3^\\circ$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Hour angle:</strong> $H = \\mathrm{LST} - \\alpha = -2^{\\mathrm{h}}00^{\\mathrm{m}} = -30^\\circ$ (star is east of the meridian, so $A < 180^\\circ$).</p><p><strong>Step 2 — Altitude:</strong></p>$$\\sin h = \\sin\\varphi\\sin\\delta + \\cos\\varphi\\cos\\delta\\cos H = \\sin(40^\\circ)\\sin(25^\\circ) + \\cos(40^\\circ)\\cos(25^\\circ)\\cos(-30^\\circ) \\approx 0.8729 \\implies h \\approx 60.8^\\circ.$$<p><strong>Step 3 — Azimuth (clockwise from North):</strong></p>$$\\cos A = \\frac{\\sin\\delta - \\sin\\varphi\\sin h}{\\cos\\varphi\\cos h} \\approx -0.3705, \\qquad \\sin A = -\\frac{\\cos\\delta\\sin H}{\\cos h} > 0 \\implies A \\approx 111.7^\\circ.$$<p><strong>Answer: (A)</strong> $h = 60.8^\\circ,\\ A = 111.7^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q18",
        "n": 18,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Elliptical Orbits",
        "difficulty": "medium",
        "lore": "",
        "statement": "A satellite revolves around Earth in an elliptical orbit. Its minimum and maximum distances from Earth's centre are $r_p = 8000\\ \\mathrm{km}$ and $r_a = 24000\\ \\mathrm{km}$, respectively.<br><br>Given Earth's gravitational parameter $\\mu_E = 3.986 \\times 10^{14}\\ \\mathrm{m^3/s^2}$, calculate the satellite's velocity at periapsis ($v_p$) and its orbital period ($T$).",
        "options": [
            "$v_p = 8.64\\ \\mathrm{km/s},\\ T = 5.59\\ \\mathrm{h}$",
            "$v_p = 7.06\\ \\mathrm{km/s},\\ T = 4.12\\ \\mathrm{h}$",
            "$v_p = 7.06\\ \\mathrm{km/s},\\ T = 2.80\\ \\mathrm{h}$",
            "$v_p = 4.98\\ \\mathrm{km/s},\\ T = 5.59\\ \\mathrm{h}$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Semi-major axis:</strong> $a = \\frac{r_p + r_a}{2} = \\frac{8000.0 + 24000.0}{2} = 16000\\ \\mathrm{km} = 1.6\\times 10^7\\ \\mathrm{m}$.</p><p><strong>Step 2 — Periapsis velocity (vis-viva):</strong></p>$$v_p = \\sqrt{\\mu_E\\left(\\frac{2}{r_p} - \\frac{1}{a}\\right)} = \\sqrt{3.986\\times 10^{14}\\left(\\frac{2}{8\\times 10^6} - \\frac{1}{1.6\\times 10^7}\\right)} \\approx 8.65\\ \\mathrm{km/s}.$$<p><strong>Step 3 — Orbital period:</strong></p>$$T = 2\\pi\\sqrt{\\frac{a^3}{\\mu_E}} \\approx 20141\\ \\mathrm{s} \\approx 5.59\\ \\mathrm{h}.$$<p><strong>Answer: (A)</strong> $v_p = 8.65\\ \\mathrm{km/s},\\ T = 5.59\\ \\mathrm{h}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q19",
        "n": 19,
        "part": "Part II · Intermediate",
        "module": "T6",
        "topic": "Extinction & Luminosity",
        "difficulty": "medium",
        "lore": "",
        "statement": "A star has an apparent magnitude of $m = 9.5$. Its distance from Earth is $400\\ \\mathrm{pc}$, and the interstellar extinction along the line of sight is $A_V = 0.50\\ \\mathrm{magnitudes}$.<br><br>Given that the absolute magnitude of the Sun is $M_\\odot = 4.83$ in the same photometric band, calculate the star's intrinsic absolute magnitude ($M$) and its luminosity relative to the Sun ($L/L_\\odot$). Assume both objects have the same bolometric correction.",
        "options": [
            "$M = 1.49,\\ L/L_\\odot = 21.7$",
            "$M = 1.99,\\ L/L_\\odot = 13.7$",
            "$M = 0.99,\\ L/L_\\odot = 34.4$",
            "$M = 2.49,\\ L/L_\\odot = 8.6$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Step 1 — Intrinsic absolute magnitude (including extinction $A_V$):</strong></p>$$M = m - 5\\log_{10}\\left(\\frac{d}{10\\ \\mathrm{pc}}\\right) - A_V = 9.5 - 5\\log_{10}(40) - 0.50 \\approx 0.99.$$<p><strong>Step 2 — Luminosity ratio relative to the Sun ($M_\\odot = 4.83$):</strong></p>$$\\frac{L}{L_\\odot} = 10^{0.4(M_\\odot - M)} = 10^{0.4(4.83 - 0.99)} \\approx 34.4.$$<p><strong>Answer: (C)</strong> $M = 0.99,\\ L/L_\\odot = 34.4$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q20",
        "n": 20,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Celestial Sphere",
        "difficulty": "medium",
        "lore": "",
        "statement": "Two stars have the following equatorial coordinates:<br>$$\\alpha_1 = 4^{\\mathrm{h}}00^{\\mathrm{m}},\\quad \\delta_1 = +30^\\circ$$ $$\\alpha_2 = 6^{\\mathrm{h}}00^{\\mathrm{m}},\\quad \\delta_2 = +15^\\circ$$ Calculate the angular separation between the two stars on the celestial sphere.",
        "options": [
            "$21.5^\\circ$",
            "$31.4^\\circ$",
            "$38.4^\\circ$",
            "$45.0^\\circ$"
        ],
        "answer": "B",
        "derivation": "<p>Convert right ascensions to degrees: $\\Delta\\alpha = 30^\\circ$. Apply the spherical law of cosines:</p>$$\\cos\\theta = \\sin\\delta_1\\sin\\delta_2 + \\cos\\delta_1\\cos\\delta_2\\cos\\Delta\\alpha = \\sin(30^\\circ)\\sin(15^\\circ) + \\cos(30^\\circ)\\cos(15^\\circ)\\cos(30^\\circ) \\approx 0.8539.$$$$\\theta = \\arccos(0.8539) \\approx 31.4^\\circ.$$<p><strong>Answer: (B)</strong> $31.4^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q21",
        "n": 21,
        "part": "Part III · The Mythical Adventures",
        "module": "T3",
        "topic": "CCD Photometry",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Adventures of Alex Barbu and Robert Badea:</strong> In the beginning, the universe was governed by three ancient and mythical beings: Mihai, Albert, and Matei—keepers of Creation, Time, and Theory. Only together do they possess the complete power of the universe. They supervise the adventures of two legendary astronomers, Alex and Robert, through five cosmic challenges.",
        "statement": "<strong>The Trial of the Two Telescopes</strong><br>Albert, Mihai, and Matei present Alex and Robert with two telescopes and challenge them to determine which observation corresponds to the brighter star. Both telescopes use the same detector and photometric filter, and both measurements use an aperture containing exactly $30\\ \\mathrm{pixels}$.<br><br>• <strong>Alex</strong> records a total of $30,000\\ \\mathrm{counts}$ from his star during an exposure of $25\\ \\mathrm{seconds}$. The sky background contributes $200\\ \\mathrm{counts\\ per\\ pixel}$.<br>• <strong>Robert</strong> records a total of $55,000\\ \\mathrm{counts}$ from his reference star during an exposure of $20\\ \\mathrm{seconds}$. The sky background contributes $250\\ \\mathrm{counts\\ per\\ pixel}$.<br><br>Assuming the recorded counts are proportional to the received flux, calculate the ratio of the stars' fluxes, $F_A / F_R$, and their apparent magnitude difference, $m_A - m_R$.",
        "options": [
            "$F_A / F_R = 0.404,\\ m_A - m_R = +0.984$",
            "$F_A / F_R = 1.250,\\ m_A - m_R = -0.242$",
            "$F_A / F_R = 0.800,\\ m_A - m_R = +0.242$",
            "$F_A / F_R = 2.474,\\ m_A - m_R = -0.984$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Subtract aperture sky background</strong> ($30$ pixels) and divide by exposure time:</p><ul><li>Alex: $R_A = \\frac{30,000 - 30\\times 200}{25\\ \\mathrm{s}} = \\frac{24,000}{25} = 960.0\\ \\mathrm{counts/s}$.</li><li>Robert: $R_R = \\frac{55,000 - 30\\times 250}{20\\ \\mathrm{s}} = \\frac{47,500}{20} = 2375.0\\ \\mathrm{counts/s}$.</li></ul><p><strong>Step 2 — Flux ratio and magnitude difference:</strong></p>$$\\frac{F_A}{F_R} = \\frac{R_A}{R_R} = 0.404, \\qquad m_A - m_R = -2.5\\log_{10}(0.4042) \\approx +0.983.$$<p><strong>Answer: (A)</strong> $F_A/F_R = 0.404,\\ m_A - m_R = +0.983$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q22",
        "n": 22,
        "part": "Part III · The Mythical Adventures",
        "module": "T4",
        "topic": "Binary Star Dynamics",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Adventures of Alex Barbu and Robert Badea:</strong> In the beginning, the universe was governed by three ancient and mythical beings: Mihai, Albert, and Matei—keepers of Creation, Time, and Theory. Only together do they possess the complete power of the universe. They supervise the adventures of two legendary astronomers, Alex and Robert, through five cosmic challenges.",
        "statement": "<strong>The Birth of the Binary Stars</strong><br>Mihai, Albert, and Matei combine their powers to create a mythical binary star system. Two stars, Alexia and Robertia, orbit their common centre of mass with an orbital period of $T = 20\\ \\mathrm{years}$. Their individual orbital semi-major axes, measured relative to the centre of mass, are:<br>$$a_A = 4\\ \\mathrm{AU}, \\qquad a_R = 6\\ \\mathrm{AU}$$ Assuming Newtonian gravitational mechanics and that the binary system is isolated, calculate the total mass of the binary system and the individual masses of Alexia ($M_A$) and Robertia ($M_R$), expressed in solar masses.",
        "options": [
            "$M_A = 1.50,\\ M_R = 1.00,\\ M_{\\mathrm{total}} = 2.50$",
            "$M_A = 1.00,\\ M_R = 1.50,\\ M_{\\mathrm{total}} = 2.50$",
            "$M_A = 1.75,\\ M_R = 0.75,\\ M_{\\mathrm{total}} = 2.50$",
            "$M_A = 1.25,\\ M_R = 1.25,\\ M_{\\mathrm{total}} = 2.50$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Total mass from Kepler's third law</strong> ($a = a_A + a_R = 10\\ \\mathrm{AU}$, $T = 20\\ \\mathrm{yr}$):</p>$$M_{\\mathrm{total}} = M_A + M_R = \\frac{a^3}{T^2} = \\frac{10^3}{20^2} = \\frac{1000}{400} = 2.50\\ M_\\odot.$$<p><strong>Step 2 — Centre-of-mass balance</strong> ($M_A a_A = M_R a_R$):</p>$$M_A = M_{\\mathrm{total}}\\frac{a_R}{a_A + a_R} = 2.50\\times\\frac{6}{10} = 1.50\\ M_\\odot, \\qquad M_R = 2.50 - 1.50 = 1.00\\ M_\\odot.$$<p><strong>Answer: (A)</strong> $M_A = 1.50,\\ M_R = 1.00,\\ M_{\\mathrm{total}} = 2.50$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q23",
        "n": 23,
        "part": "Part III · The Mythical Adventures",
        "module": "T1",
        "topic": "Coordinate Transformations",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Adventures of Alex Barbu and Robert Badea:</strong> In the beginning, the universe was governed by three ancient and mythical beings: Mihai, Albert, and Matei—keepers of Creation, Time, and Theory. Only together do they possess the complete power of the universe. They supervise the adventures of two legendary astronomers, Alex and Robert, through five cosmic challenges.",
        "statement": "<strong>The Celestial Scroll</strong><br>Matei reveals an ancient celestial map containing the equatorial coordinates of a newly created star:<br>$$\\alpha = 10^{\\mathrm{h}}00^{\\mathrm{m}}, \\qquad \\delta = +20^\\circ$$ Alex and Robert must translate these coordinates into the ecliptic coordinate system. Given that the obliquity of the ecliptic is $\\varepsilon = 23.44^\\circ$, determine the star's ecliptic longitude ($\\lambda$) and ecliptic latitude ($\\beta$).",
        "options": [
            "$\\lambda = 145.12^\\circ,\\ \\beta = +7.29^\\circ$",
            "$\\lambda = 145.12^\\circ,\\ \\beta = +20.00^\\circ$",
            "$\\lambda = 138.42^\\circ,\\ \\beta = -7.29^\\circ$",
            "$\\lambda = 155.12^\\circ,\\ \\beta = +12.50^\\circ$"
        ],
        "answer": "A",
        "derivation": "<p>Convert $\\alpha = 150.0^\\circ$ and apply the equatorial-to-ecliptic transformation ($\\varepsilon = 23.44^\\circ$):</p>$$\\sin\\beta = \\sin\\delta\\cos\\varepsilon - \\cos\\delta\\sin\\varepsilon\\sin\\alpha \\approx 0.1269 \\implies \\beta \\approx +7.29^\\circ.$$$$\\tan\\lambda = \\frac{\\sin\\alpha\\cos\\varepsilon + \\tan\\delta\\sin\\varepsilon}{\\cos\\alpha} \\implies \\lambda \\approx 145.12^\\circ$$<p>(using quadrant-aware $\\mathrm{atan2}$ since $\\cos\\alpha < 0$ places $\\lambda$ in the second quadrant).</p><p><strong>Answer: (A)</strong> $\\lambda = 145.12^\\circ,\\ \\beta = +7.29^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q24",
        "n": 24,
        "part": "Part III · The Mythical Adventures",
        "module": "T10",
        "topic": "Surface Brightness",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Adventures of Alex Barbu and Robert Badea:</strong> In the beginning, the universe was governed by three ancient and mythical beings: Mihai, Albert, and Matei—keepers of Creation, Time, and Theory. Only together do they possess the complete power of the universe. They supervise the adventures of two legendary astronomers, Alex and Robert, through five cosmic challenges.",
        "statement": "<strong>The Creation of a Galaxy</strong><br>Matei creates a perfectly circular galaxy with a uniform distribution of light. Alex and Robert observe the galaxy and measure its total apparent magnitude to be $m = 10.5$. Its apparent angular diameter is $4.0'$.<br><br>Determine the galaxy's mean surface brightness, expressed in magnitudes per square arcsecond ($\\mathrm{mag/arcsec^2}$).",
        "options": [
            "$20.15\\ \\mathrm{mag/arcsec^2}$",
            "$22.14\\ \\mathrm{mag/arcsec^2}$",
            "$23.45\\ \\mathrm{mag/arcsec^2}$",
            "$24.89\\ \\mathrm{mag/arcsec^2}$"
        ],
        "answer": "B",
        "derivation": "<p>The angular radius is $r = 2.0' = 120''$, giving an area $A = \\pi r^2 = \\pi(120'')^2 \\approx 45238.9\\ \\mathrm{arcsec^2}$.</p><p><strong>Mean surface brightness:</strong></p>$$\\mu = m + 2.5\\log_{10}(A) = 10.5 + 2.5\\log_{10}(45238.9) \\approx 22.14\\ \\mathrm{mag/arcsec^2}.$$<p><strong>Answer: (B)</strong> $22.14\\ \\mathrm{mag/arcsec^2}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q25",
        "n": 25,
        "part": "Part III · The Mythical Adventures",
        "module": "T1",
        "topic": "Horizontal to Equatorial",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Adventures of Alex Barbu and Robert Badea:</strong> In the beginning, the universe was governed by three ancient and mythical beings: Mihai, Albert, and Matei—keepers of Creation, Time, and Theory. Only together do they possess the complete power of the universe. They supervise the adventures of two legendary astronomers, Alex and Robert, through five cosmic challenges.",
        "statement": "<strong>The Lost Astronomers</strong><br>Alex and Robert arrive at a mysterious observatory built through the combined powers of the three gods at latitude $\\varphi = 45^\\circ\\mathrm{N}$. One night, its telescope detects a mysterious star at an altitude of $h = 40^\\circ$ and an azimuth of $A = 120^\\circ$, measured clockwise from the north.<br><br>Determine the star's declination ($\\delta$) and hour angle ($H$), expressed in degrees. Consider positive hour angles to be west of the meridian.",
        "options": [
            "$\\delta = +10.58^\\circ,\\ H = -42.45^\\circ$",
            "$\\delta = +25.00^\\circ,\\ H = -40.00^\\circ$",
            "$\\delta = -10.58^\\circ,\\ H = +42.59^\\circ$",
            "$\\delta = +40.00^\\circ,\\ H = -45.00^\\circ$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Declination</strong> (horizontal-to-equatorial spherical cosine law):</p>$$\\sin\\delta = \\sin\\varphi\\sin h + \\cos\\varphi\\cos h\\cos A = \\sin(45^\\circ)\\sin(40^\\circ) + \\cos(45^\\circ)\\cos(40^\\circ)\\cos(120^\\circ) \\approx 0.1837 \\implies \\delta \\approx +10.58^\\circ.$$<p><strong>Step 2 — Hour angle</strong> (since $A = 120^\\circ < 180^\\circ$, the star is east of the meridian, so $H < 0$):</p>$$\\sin H = -\\frac{\\cos h\\sin A}{\\cos\\delta} \\approx -0.6749, \\quad \\cos H = \\frac{\\sin h - \\sin\\varphi\\sin\\delta}{\\cos\\varphi\\cos\\delta} \\approx 0.7379 \\implies H \\approx -42.45^\\circ.$$<p><strong>Answer: (A)</strong> $\\delta = +10.58^\\circ,\\ H = -42.45^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q26",
        "n": 26,
        "part": "Part IV · The POTD War",
        "module": "T1",
        "topic": "Radial Free-Fall",
        "difficulty": "hard",
        "lore": "<strong>Part IV — The POTD War (Astronomical Anomalies):</strong> Mihai, Albert, and Matei, the three primordial gods of Theory, Time, and Creation, watched the POTD War reach its climax. The mythical astronomer Alex and his brilliant sidekick Robert were locked in a desperate battle of wits against their nemesis, the Shadow Observer.",
        "statement": "<strong>I. The Gravity Trap</strong><br>The Shadow Observer struck first, tearing a rift in the spacetime continuum to instantly collapse a nearby star into a point-mass singularity of mass $M$. Alex and Robert's starcruiser, initially completely at rest at a distance $R_0$ from the singularity, immediately began to plummet toward the center.<br><br>\"We need to fire the emergency warp engines,\" Robert shouted, his hands flying across the terminal. \"But the engines need an exact countdown to synchronize with the singularity's event horizon!\"<br><br><strong>Which equation gives the exact time it will take for the starcruiser to fall from rest at distance $R_0$ to the singularity at $r = 0$?</strong>",
        "options": [
            "$t_{ff} = \\frac{2\\pi}{3} \\sqrt{\\frac{R_0^3}{GM}}$",
            "$t_{ff} = \\frac{\\pi}{4} \\sqrt{\\frac{R_0^3}{GM}}$",
            "$t_{ff} = \\pi \\sqrt{\\frac{R_0^3}{GM}}$",
            "$t_{ff} = \\frac{\\pi}{2} \\sqrt{\\frac{R_0^3}{2GM}}$"
        ],
        "answer": "D",
        "derivation": "<p>Treat radial free-fall from rest at $R_0$ as the degenerate limit ($e \\to 1$) of a Keplerian ellipse with apoapsis $R_0$ and periapsis $0$, hence semi-major axis $a = R_0/2$.</p><p>The fall from apoapsis to periapsis takes exactly half an orbital period:</p>$$t_{ff} = \\frac{T}{2} = \\pi\\sqrt{\\frac{a^3}{GM}} = \\pi\\sqrt{\\frac{(R_0/2)^3}{GM}} = \\frac{\\pi}{2}\\sqrt{\\frac{R_0^3}{2GM}}.$$<p><strong>Answer: (D)</strong> $t_{ff} = \\frac{\\pi}{2}\\sqrt{\\frac{R_0^3}{2GM}}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q27",
        "n": 27,
        "part": "Part IV · The POTD War",
        "module": "T10",
        "topic": "Dark Matter Halo",
        "difficulty": "hard",
        "lore": "<strong>Part IV — The POTD War (Astronomical Anomalies):</strong> Mihai, Albert, and Matei, the three primordial gods of Theory, Time, and Creation, watched the POTD War reach its climax. The mythical astronomer Alex and his brilliant sidekick Robert were locked in a desperate battle of wits against their nemesis, the Shadow Observer.",
        "statement": "<strong>II. The Invisible Barricade</strong><br>Narrowly escaping the singularity, the duo found their path blocked by a colossal, invisible vortex. \"Dark matter,\" Albert said. \"Let's see if they understand the geometry of what they cannot see.\"<br><br>Robert analyzed the gravitational lensing around the vortex and determined it was a spherical dark matter halo whose density follows the profile:<br>$$\\rho(r) = \\frac{\\rho_0}{1 + (r/a)^2}$$ where $\\rho_0 = 0.05\\ M_\\odot/\\mathrm{pc}^3$ is the central density and $a = 5\\ \\mathrm{kpc}$ is the scale radius. To blast a tunnel through it, their deflector shields needed to be calibrated to the exact total mass $M(R)$ enclosed within their current distance $R = 2.5\\ \\mathrm{kpc}$ from the vortex core.<br><br>Mihai and Albert whisper to them: <em>\"You should know that $\\int \\frac{x^2}{1+x^2}\\,dx = x - \\arctan x + C$.\"</em><br><br><strong>What is the total enclosed mass $M(R)$ of the dark matter vortex?</strong>",
        "options": [
            "$2.86 \\cdot 10^9\\ M_\\odot$",
            "$4.11 \\cdot 10^{10}\\ M_\\odot$",
            "$1.75 \\cdot 10^{10}\\ M_\\odot$",
            "$3.27 \\cdot 10^9\\ M_\\odot$"
        ],
        "answer": "A",
        "derivation": "<p>Integrate the spherical density profile $\\rho(r) = \\frac{\\rho_0}{1+(r/a)^2}$ with substitution $x = r/a$ ($a = 5000\\ \\mathrm{pc}$, upper limit $x_R = R/a = 2.5/5.0 = 0.5$):</p>$$M(R) = \\int_0^R 4\\pi r^2 \\rho(r)\\,dr = 4\\pi\\rho_0 a^3 \\int_0^{x_R} \\frac{x^2}{1+x^2}\\,dx = 4\\pi\\rho_0 a^3\\left(x_R - \\arctan x_R\\right).$$<p>Substituting $\\rho_0 = 0.05\\ M_\\odot/\\mathrm{pc}^3$, $a^3 = 1.25\\times 10^{11}\\ \\mathrm{pc}^3$, and $0.5 - \\arctan(0.5) \\approx 0.036352$:</p>$$M(R) = 4\\pi(0.05)(1.25\\times 10^{11})(0.036352) \\approx 2.86\\times 10^9\\ M_\\odot.$$<p><strong>Answer: (A)</strong> $2.86\\cdot 10^9\\ M_\\odot$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q28",
        "n": 28,
        "part": "Part IV · The POTD War",
        "module": "T2",
        "topic": "Radiative Cooling",
        "difficulty": "hard",
        "lore": "<strong>Part IV — The POTD War (Astronomical Anomalies):</strong> Mihai, Albert, and Matei, the three primordial gods of Theory, Time, and Creation, watched the POTD War reach its climax. The mythical astronomer Alex and his brilliant sidekick Robert were locked in a desperate battle of wits against their nemesis, the Shadow Observer.",
        "statement": "<strong>III. The Plasma Shield</strong><br>The Shadow Observer, infuriated by their progress, fired a beam of pure relativistic antimatter at their ship. \"I've got this!\" Robert yelled. Drawing upon the powers of creation bestowed by Matei, Robert conjured a massive sphere of perfectly opaque plasma in front of their ship to absorb the blast.<br><br>The plasma sphere had a constant radius $R$ and a constant heat capacity $C$. Upon absorbing the blast, it spiked to an initial temperature $T_0$. To drop the shields and resume their attack, Alex and Robert had to wait for the plasma sphere to cool down to a safe temperature $T_f$ purely by radiating energy away into the vacuum of space as a perfect blackbody.<br><br><strong>How much time $t$ will it take for the plasma sphere to cool from $T_0$ to $T_f$?</strong>",
        "options": [
            "$t = \\frac{C}{4\\pi R^2 \\sigma} \\ln\\left(\\frac{T_0}{T_f}\\right)$",
            "$t = \\frac{C}{12\\pi R^2 \\sigma} \\left(T_f^{-3} - T_0^{-3}\\right)$",
            "$t = \\frac{C}{4\\pi R^2 \\sigma} \\left(T_f^{-4} - T_0^{-4}\\right)$",
            "$t = \\frac{C}{16\\pi R^2 \\sigma} \\left(T_f^{-2} - T_0^{-2}\\right)$"
        ],
        "answer": "B",
        "derivation": "<p>By the Stefan–Boltzmann law, the sphere loses thermal energy at rate</p>$$C\\frac{dT}{dt} = -4\\pi R^2\\sigma T^4.$$<p>Separate variables and integrate from $T_0$ at $t=0$ to $T_f$ at time $t$:</p>$$\\int_{T_0}^{T_f} T^{-4}\\,dT = -\\frac{4\\pi R^2\\sigma}{C} t \\implies -\\frac{1}{3}\\left(T_f^{-3} - T_0^{-3}\\right) = -\\frac{4\\pi R^2\\sigma}{C} t \\implies t = \\frac{C}{12\\pi R^2\\sigma}\\left(T_f^{-3} - T_0^{-3}\\right).$$<p><strong>Answer: (B)</strong> $t = \\frac{C}{12\\pi R^2\\sigma}(T_f^{-3} - T_0^{-3})$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q29",
        "n": 29,
        "part": "Part IV · The POTD War",
        "module": "T5",
        "topic": "Limb Darkening & Specific Intensity",
        "difficulty": "hard",
        "lore": "<strong>Part IV — The POTD War (Astronomical Anomalies):</strong> Mihai, Albert, and Matei, the three primordial gods of Theory, Time, and Creation, watched the POTD War reach its climax. The mythical astronomer Alex and his brilliant sidekick Robert were locked in a desperate battle of wits against their nemesis, the Shadow Observer.",
        "statement": "<strong>IV. The Blinding Nova</strong><br>\"It's time to end this,\" Alex declared as the plasma shield finally dissipated. With the gods watching in approval, Alex and Robert engineered a synthetic star of radius $R$, custom-designed to unleash a blinding beam of light directly at the Shadow Observer's ship located at a vast distance $d \\gg R$.<br><br>To maximize the beam's focus, they gave the star a severe limb-darkening profile: the specific intensity of radiation emerging from the star's surface followed the law:<br>$$I(\\theta) = I_0 \\cos(\\theta)$$ where $\\theta$ is the angle between the surface normal and the line of sight to the observer.<br><br><strong>What is the exact total flux $F$ received by the Shadow Observer at distance $d$?</strong>",
        "options": [
            "$F = \\frac{4\\pi}{3} I_0 \\left(\\frac{R}{d}\\right)^2$",
            "$F = \\pi I_0 \\left(\\frac{R}{d}\\right)^2$",
            "$F = \\frac{2\\pi}{3} I_0 \\left(\\frac{R}{d}\\right)^2$",
            "$F = \\frac{\\pi}{2} I_0 \\left(\\frac{R}{d}\\right)^2$"
        ],
        "answer": "C",
        "derivation": "<p>At distance $d \\gg R$, an annular ring on the stellar disk at angle $\\theta$ from the sub-observer point has projected radius $b = R\\sin\\theta$ and subtends solid angle $d\\Omega = \\frac{2\\pi b\\,db}{d^2} = \\frac{2\\pi R^2}{d^2}\\sin\\theta\\cos\\theta\\,d\\theta$.</p><p>Integrating $dF = I(\\theta)\\,d\\Omega$ over the visible hemisphere ($0 \\le \\theta \\le \\pi/2$, substituting $\\mu = \\cos\\theta$):</p>$$F = \\int_0^{\\pi/2} (I_0\\cos\\theta)\\,\\frac{2\\pi R^2}{d^2}\\sin\\theta\\cos\\theta\\,d\\theta = 2\\pi I_0\\left(\\frac{R}{d}\\right)^2 \\int_0^1 \\mu^2\\,d\\mu = \\frac{2\\pi}{3} I_0\\left(\\frac{R}{d}\\right)^2.$$<p><strong>Answer: (C)</strong> $F = \\frac{2\\pi}{3}I_0(R/d)^2$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R1B-Q30",
        "n": 30,
        "part": "Part IV · The POTD War",
        "module": "T12",
        "topic": "Cosmological Event Horizons",
        "difficulty": "hard",
        "lore": "<strong>Part IV — The POTD War (Astronomical Anomalies):</strong> Mihai, Albert, and Matei, the three primordial gods of Theory, Time, and Creation, watched the POTD War reach its climax. The mythical astronomer Alex and his brilliant sidekick Robert were locked in a desperate battle of wits against their nemesis, the Shadow Observer.",
        "statement": "<strong>V. The Pocket Universe</strong><br>Seeking to end the POTD War, the Shadow Observer opened a dimensional rift to banish Alex Barbu and Robert Badea into an endless void. However, a critical malfunction in his spatial targeting sensors caused the rift to backfire, sucking him into the empty pocket universe himself.<br><br>Above him, the colossal visages of Mihai, Albert, and Matei materialized to judge his hubris. The gods filled the void with an ethereal fluid having equation-of-state parameter $w = -1/2$. Let the present time be $t = t_0$. This universe is perfectly flat ($k = 0$), and its current scale factor is $a(t_0) = 1$.<br><br>Finally, the gods tore open a glowing white escape portal at a current proper distance $D_p(t_0) = 4ct_0$ away from the Shadow Observer and gifted him a ship capable of traveling at the speed of light, $c$, through local comoving space. <em>\"Reach the portal, and you are free,\"</em> the gods spoke in unison.<br><br><strong>What is the maximum comoving distance $\\chi_{\\max}$ the Shadow Observer can ever reach, and does he survive the gods' test?</strong>",
        "options": [
            "$\\chi_{\\max} = 4ct_0$. He does not survive, as he would mathematically only reach the portal at $t = \\infty$, never actually crossing it.",
            "$\\chi_{\\max} = 5ct_0$. He survives, as the event horizon expands fast enough to encompass the portal, allowing him to cross the threshold.",
            "$\\chi_{\\max} = 3ct_0$. He does not survive, as the portal's comoving distance of $4ct_0$ lies forever beyond his event horizon.",
            "$\\chi_{\\max} = \\infty$. He survives, as the expansion of the universe decelerates, allowing him to eventually reach any finite comoving distance."
        ],
        "answer": "C",
        "derivation": "<p>In a flat ($k=0$) FLRW universe dominated by a fluid with equation of state $w$, the scale factor grows as $a(t) \\propto t^{\\frac{2}{3(1+w)}}$. For $w = -1/2$ and $a(t_0) = 1$:</p>$$a(t) = \\left(\\frac{t}{t_0}\\right)^{\\frac{2}{3(1/2)}} = \\left(\\frac{t}{t_0}\\right)^{4/3}.$$<p>Because the universe accelerates ($w < -1/3$), a cosmological event horizon exists. The maximum comoving distance a light-speed signal leaving at $t_0$ can ever traverse is:</p>$$\\chi_{\\max} = \\int_{t_0}^\\infty \\frac{c\\,dt}{a(t)} = c t_0^{4/3} \\int_{t_0}^\\infty t^{-4/3}\\,dt = c t_0^{4/3}\\left[-3t^{-1/3}\\right]_{t_0}^\\infty = 3ct_0.$$<p>At $t_0$ with $a(t_0) = 1$, the portal's comoving coordinate is $\\chi_p = D_p(t_0) = 4ct_0 > 3ct_0$, so it lies forever outside his event horizon.</p><p><strong>Answer: (C)</strong> $\\chi_{\\max} = 3ct_0$; he does not survive.</p>",
        "derivationSource": "unofficial"
    }
];

/** Paper variants keyed by id (see ROUND_META.variantLabels). */
export const VARIANTS = Object.freeze({ A: PAPER_A, B: PAPER_B });

/** Default paper for this round. */
export const QUESTIONS = VARIANTS.A;
