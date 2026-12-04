// js/data/sac2026/round2.js
// SAC 2026 · Round 2 — Selection Round (40 MCQs · 60 min · 19 Nov 2026).
// Restored verbatim from the archived SAC 2026 exam terminal; answer keys are the
// official grader keys. Derivations are Supernova worked solutions (unofficial).
// Generated file layout — schema documented in ./schema.js.

export const ROUND_META = Object.freeze({
    "id": "SAC2026_R2",
    "round": 2,
    "title": "Selection Round",
    "phaseLabel": "Round 2 · Selection",
    "questionCount": 40,
    "durationMin": 60,
    "dateUTC": "2026-11-19",
    "status": "mock",
    "scoring": "+1 per correct answer · 0 for blank or wrong (no negative marking)",
    "note": "Administered as the SAC 2026 Official Mock Exam on 19 Nov 2026; the standalone Selection stage was consolidated into the Grand Final.",
    "variantLabels": {
        "main": "Official Mock Exam Paper"
    },
    "defaultVariant": "main"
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
const PAPER_MAIN = [
    {
        "id": "R2-Q1",
        "n": 1,
        "part": "Part I · Fundamentals",
        "module": "T2",
        "topic": "Photometry & Magnitudes",
        "difficulty": "easy",
        "lore": "",
        "statement": "Two stars have apparent magnitudes $m_P = +2.50$ and $m_Q = +6.25$. Calculate the flux ratio $F_P/F_Q$.",
        "options": [
            "$3.75$",
            "$15.0$",
            "$31.6$",
            "$100$"
        ],
        "answer": "C",
        "derivation": "<p>By Pogson's relation, $m_Q - m_P = 2.5\\log_{10}(F_P/F_Q)$:</p>$$\\frac{F_P}{F_Q} = 10^{0.4(m_Q - m_P)} = 10^{0.4(6.25 - 2.50)} = 10^{1.5} \\approx 31.6.$$<p><strong>Answer: (C)</strong> $31.6$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q2",
        "n": 2,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Kepler's Laws",
        "difficulty": "easy",
        "lore": "",
        "statement": "An asteroid orbits the Sun with a semi-major axis of $0.25\\ \\mathrm{AU}$. Calculate its orbital period in years.",
        "options": [
            "$0.0625\\ \\mathrm{years}$",
            "$0.125\\ \\mathrm{years}$",
            "$0.250\\ \\mathrm{years}$",
            "$0.500\\ \\mathrm{years}$"
        ],
        "answer": "B",
        "derivation": "<p>By Kepler's third law in Solar System units ($T$ in years, $a$ in AU):</p>$$T = a^{3/2} = (0.25)^{3/2} = (0.5)^3 = 0.125\\ \\mathrm{years}.$$<p><strong>Answer: (B)</strong> $0.125\\ \\mathrm{years}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q3",
        "n": 3,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Gravitation",
        "difficulty": "easy",
        "lore": "",
        "statement": "The Moon orbits Earth at a mean distance of $3.84\\times10^{8}\\ \\mathrm{m}$. Calculate the gravitational force between Earth and the Moon.",
        "options": [
            "$1.98\\times10^{20}\\ \\mathrm{N}$",
            "$4.95\\times10^{19}\\ \\mathrm{N}$",
            "$7.92\\times10^{20}\\ \\mathrm{N}$",
            "$1.98\\times10^{22}\\ \\mathrm{N}$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Newton's law of universal gravitation:</strong></p>$$F = \\frac{G M_E M_M}{r^2} = \\frac{(6.67\\times 10^{-11})(5.97\\times 10^{24})(7.35\\times 10^{22})}{(3.84\\times 10^8)^2} \\approx 1.98\\times 10^{20}\\ \\mathrm{N}.$$<p><strong>Answer: (A)</strong> $1.98\\times 10^{20}\\ \\mathrm{N}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q4",
        "n": 4,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Gravitation",
        "difficulty": "easy",
        "lore": "",
        "statement": "Calculate the gravitational acceleration at the surface of the Moon.",
        "options": [
            "$0.81\\ \\mathrm{m\\,s^{-2}}$",
            "$2.43\\ \\mathrm{m\\,s^{-2}}$",
            "$3.24\\ \\mathrm{m\\,s^{-2}}$",
            "$1.62\\ \\mathrm{m\\,s^{-2}}$"
        ],
        "answer": "D",
        "derivation": "<p><strong>Lunar surface gravity:</strong></p>$$g_M = \\frac{G M_M}{R_M^2} = \\frac{(6.67\\times 10^{-11})(7.35\\times 10^{22})}{(1.74\\times 10^6)^2} \\approx 1.62\\ \\mathrm{m\\,s^{-2}}.$$<p><strong>Answer: (D)</strong> $1.62\\ \\mathrm{m\\,s^{-2}}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q5",
        "n": 5,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Orbital Mechanics",
        "difficulty": "easy",
        "lore": "",
        "statement": "Mars has a mass of $6.42\\times10^{23}\\ \\mathrm{kg}$ and a radius of $3.39\\times10^{6}\\ \\mathrm{m}$. Calculate the escape velocity from its surface.",
        "options": [
            "$3.55\\ \\mathrm{km/s}$",
            "$7.11\\ \\mathrm{km/s}$",
            "$5.03\\ \\mathrm{km/s}$",
            "$11.2\\ \\mathrm{km/s}$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Escape velocity from Mars's surface:</strong></p>$$v_{\\mathrm{esc}} = \\sqrt{\\frac{2 G M_{\\mathrm{Mars}}}{R_{\\mathrm{Mars}}}} = \\sqrt{\\frac{2(6.67\\times 10^{-11})(6.42\\times 10^{23})}{3.39\\times 10^6}} \\approx 5.03\\times 10^3\\ \\mathrm{m/s} = 5.03\\ \\mathrm{km/s}.$$<p><strong>Answer: (C)</strong> $5.03\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q6",
        "n": 6,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "easy",
        "lore": "",
        "statement": "At a certain moment, the local sidereal time is $9^{\\mathrm{h}}15^{\\mathrm{m}}$. A star has a right ascension of $4^{\\mathrm{h}}45^{\\mathrm{m}}$. Calculate its hour angle in hours and degrees.",
        "options": [
            "$+4^{\\mathrm{h}}30^{\\mathrm{m}} = +67.5^\\circ$",
            "$-4^{\\mathrm{h}}30^{\\mathrm{m}} = -67.5^\\circ$",
            "$+14^{\\mathrm{h}}00^{\\mathrm{m}} = +210^\\circ$",
            "$+3^{\\mathrm{h}}45^{\\mathrm{m}} = +56.25^\\circ$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Hour angle:</strong> $H = \\mathrm{LST} - \\alpha$.</p>$$H = 9^{\\mathrm{h}}15^{\\mathrm{m}} - 4^{\\mathrm{h}}45^{\\mathrm{m}} = +4^{\\mathrm{h}}30^{\\mathrm{m}} = +4.5\\ \\mathrm{h} \\times 15^\\circ/\\mathrm{h} = +67.5^\\circ.$$<p><strong>Answer: (A)</strong> $+4^{\\mathrm{h}}30^{\\mathrm{m}} = +67.5^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q7",
        "n": 7,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "easy",
        "lore": "",
        "statement": "A star has a right ascension of $14^{\\mathrm{h}}24^{\\mathrm{m}}$. Express its right ascension in degrees.",
        "options": [
            "$196^\\circ$",
            "$206^\\circ$",
            "$226^\\circ$",
            "$216^\\circ$"
        ],
        "answer": "D",
        "derivation": "<p>Convert hours and minutes to degrees using $1^{\\mathrm{h}} = 15^\\circ$ and $1^{\\mathrm{m}} = 0.25^\\circ$:</p>$$\\alpha = \\left(14 + \\frac{24}{60}\\right)\\times 15^\\circ = 14.4 \\times 15^\\circ = 216^\\circ.$$<p><strong>Answer: (D)</strong> $216^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q8",
        "n": 8,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Positional Astronomy",
        "difficulty": "easy",
        "lore": "",
        "statement": "An observer at latitude $\\varphi = 52^\\circ\\mathrm{N}$ observes a star of declination $\\delta = +18^\\circ$ as it crosses the upper meridian. Calculate the altitude of the star above the horizon at that moment.",
        "options": [
            "$34^\\circ$",
            "$52^\\circ$",
            "$56^\\circ$",
            "$70^\\circ$"
        ],
        "answer": "C",
        "derivation": "<p>At upper culmination, the zenith distance is $z = |\\varphi - \\delta| = |52^\\circ - 18^\\circ| = 34^\\circ$:</p>$$h = 90^\\circ - z = 90^\\circ - 34^\\circ = 56^\\circ.$$<p><strong>Answer: (C)</strong> $56^\\circ$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q9",
        "n": 9,
        "part": "Part I · Fundamentals",
        "module": "T4",
        "topic": "Distance Modulus",
        "difficulty": "easy",
        "lore": "",
        "statement": "A star has an apparent magnitude $m = 9.50$ and an absolute magnitude $M = +2.00$. Calculate its distance, neglecting interstellar extinction.",
        "options": [
            "$158\\ \\mathrm{pc}$",
            "$316\\ \\mathrm{pc}$",
            "$750\\ \\mathrm{pc}$",
            "$3160\\ \\mathrm{pc}$"
        ],
        "answer": "B",
        "derivation": "<p>Invert the distance modulus $m - M = 5\\log_{10}(d/10\\ \\mathrm{pc})$:</p>$$d = 10\\ \\mathrm{pc} \\times 10^{(m - M)/5} = 10 \\times 10^{(9.50 - 2.00)/5} = 10 \\times 10^{1.5} \\approx 316\\ \\mathrm{pc}.$$<p><strong>Answer: (B)</strong> $316\\ \\mathrm{pc}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q10",
        "n": 10,
        "part": "Part I · Fundamentals",
        "module": "T3",
        "topic": "Telescopes & Optics",
        "difficulty": "easy",
        "lore": "",
        "statement": "A telescope has an aperture of $0.20\\ \\mathrm{m}$ and observes at a wavelength of $550\\ \\mathrm{nm}$. Using the Rayleigh criterion $\\theta = 1.22\\,\\lambda/D$, calculate its diffraction-limited angular resolution in arcseconds.",
        "options": [
            "$0.69^{\\prime\\prime}$",
            "$1.38^{\\prime\\prime}$",
            "$0.35^{\\prime\\prime}$",
            "$3.36^{\\prime\\prime}$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Rayleigh diffraction limit:</strong></p>$$\\theta = 1.22\\,\\frac{\\lambda}{D} = 1.22\\,\\frac{550\\times 10^{-9}\\ \\mathrm{m}}{0.20\\ \\mathrm{m}} = 3.355\\times 10^{-6}\\ \\mathrm{rad}.$$<p>Convert to arcseconds ($1\\ \\mathrm{rad} \\approx 206{,}265''$):</p>$$\\theta \\approx 3.355\\times 10^{-6} \\times 206{,}265'' \\approx 0.69''.$$<p><strong>Answer: (A)</strong> $0.69''$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q11",
        "n": 11,
        "part": "Part I · Fundamentals",
        "module": "T2",
        "topic": "Blackbody Radiation",
        "difficulty": "easy",
        "lore": "",
        "statement": "A star radiates as a blackbody with a surface temperature of $4140\\ \\mathrm{K}$. Calculate the wavelength at which its emission peaks.",
        "options": [
            "$350\\ \\mathrm{nm}$",
            "$490\\ \\mathrm{nm}$",
            "$700\\ \\mathrm{nm}$",
            "$1400\\ \\mathrm{nm}$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Wien's displacement law</strong> ($b \\approx 2.898\\times 10^{-3}\\ \\mathrm{m\\,K}$):</p>$$\\lambda_{\\max} = \\frac{b}{T} = \\frac{2.898\\times 10^{-3}}{4140} \\approx 7.00\\times 10^{-7}\\ \\mathrm{m} = 700\\ \\mathrm{nm}.$$<p><strong>Answer: (C)</strong> $700\\ \\mathrm{nm}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q12",
        "n": 12,
        "part": "Part I · Fundamentals",
        "module": "T2",
        "topic": "Stellar Luminosity",
        "difficulty": "easy",
        "lore": "",
        "statement": "A star has a radius of $2R_\\odot$ and a surface temperature of $5000\\ \\mathrm{K}$. Treating it as a blackbody, calculate its luminosity.",
        "options": [
            "$2.16\\times10^{26}\\ \\mathrm{W}$",
            "$8.63\\times10^{26}\\ \\mathrm{W}$",
            "$4.32\\times10^{26}\\ \\mathrm{W}$",
            "$1.73\\times10^{27}\\ \\mathrm{W}$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Stefan–Boltzmann luminosity</strong> with $R = 2R_\\odot = 1.392\\times 10^9\\ \\mathrm{m}$ and $T = 5000\\ \\mathrm{K}$:</p>$$L = 4\\pi R^2\\sigma T^4 = 4\\pi(1.392\\times 10^9)^2(5.670\\times 10^{-8})(5000)^4 \\approx 8.63\\times 10^{26}\\ \\mathrm{W}.$$<p><strong>Answer: (B)</strong> $8.63\\times 10^{26}\\ \\mathrm{W}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q13",
        "n": 13,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Orbital Mechanics",
        "difficulty": "easy",
        "lore": "",
        "statement": "Mars moves on a circular orbit of radius $1.52\\ \\mathrm{AU}$ around the Sun. Calculate its orbital speed.",
        "options": [
            "$19.6\\ \\mathrm{km/s}$",
            "$29.8\\ \\mathrm{km/s}$",
            "$36.7\\ \\mathrm{km/s}$",
            "$24.2\\ \\mathrm{km/s}$"
        ],
        "answer": "D",
        "derivation": "<p><strong>Circular heliocentric speed</strong> ($r = 1.52\\ \\mathrm{AU} = 2.274\\times 10^{11}\\ \\mathrm{m}$):</p>$$v = \\sqrt{\\frac{GM_\\odot}{r}} = \\sqrt{\\frac{(6.67\\times 10^{-11})(1.99\\times 10^{30})}{2.274\\times 10^{11}}} \\approx 24.2\\ \\mathrm{km/s}.$$<p><strong>Answer: (D)</strong> $24.2\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q14",
        "n": 14,
        "part": "Part I · Fundamentals",
        "module": "T2",
        "topic": "Doppler Shift & Redshift",
        "difficulty": "easy",
        "lore": "",
        "statement": "The $\\mathrm{H}\\alpha$ line has a laboratory wavelength of $656.3\\ \\mathrm{nm}$. In the spectrum of a distant galaxy it is observed at $660.2\\ \\mathrm{nm}$. Calculate the galaxy's recession velocity (take $z\\ll1$).",
        "options": [
            "$1780\\ \\mathrm{km/s}$",
            "$890\\ \\mathrm{km/s}$",
            "$2670\\ \\mathrm{km/s}$",
            "$3560\\ \\mathrm{km/s}$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Non-relativistic Doppler shift</strong> ($z \\ll 1$):</p>$$z = \\frac{\\lambda_{\\mathrm{obs}} - \\lambda_0}{\\lambda_0} = \\frac{660.2 - 656.3}{656.3} \\approx 5.942\\times 10^{-3}, \\qquad v = c z \\approx (2.998\\times 10^5\\ \\mathrm{km/s})(5.942\\times 10^{-3}) \\approx 1780\\ \\mathrm{km/s}.$$<p><strong>Answer: (A)</strong> $1780\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q15",
        "n": 15,
        "part": "Part I · Fundamentals",
        "module": "T1",
        "topic": "Angular Size",
        "difficulty": "easy",
        "lore": "",
        "statement": "Using $R_M = 1.74\\times10^{6}\\ \\mathrm{m}$ and a mean Earth–Moon distance of $3.84\\times10^{8}\\ \\mathrm{m}$, calculate the angular diameter of the Moon as seen from Earth.",
        "options": [
            "$15.6^{\\prime}$",
            "$31.2^{\\prime}$",
            "$62.4^{\\prime}$",
            "$9.06^{\\prime}$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Small-angle angular diameter:</strong></p>$$\\theta = \\frac{2 R_M}{d} = \\frac{2(1.74\\times 10^6)}{3.84\\times 10^8} \\approx 9.063\\times 10^{-3}\\ \\mathrm{rad} \\times \\frac{180\\times 60'}{\\pi} \\approx 31.2'.$$<p><strong>Answer: (B)</strong> $31.2'$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q16",
        "n": 16,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Vis-Viva & Orbits",
        "difficulty": "medium",
        "lore": "",
        "statement": "A space probe moves on an elliptical orbit around the Sun with a semi-major axis of $1.5\\ \\mathrm{AU}$. Calculate its speed when its heliocentric distance is $2.0\\ \\mathrm{AU}$.",
        "options": [
            "$14.9\\ \\mathrm{km/s}$",
            "$21.1\\ \\mathrm{km/s}$",
            "$24.3\\ \\mathrm{km/s}$",
            "$17.2\\ \\mathrm{km/s}$"
        ],
        "answer": "D",
        "derivation": "<p><strong>Vis-viva equation</strong> with $r = 2.0\\ \\mathrm{AU}$, $a = 1.5\\ \\mathrm{AU}$, and $v_\\oplus = \\sqrt{GM_\\odot/\\mathrm{AU}} \\approx 29.79\\ \\mathrm{km/s}$:</p>$$v = \\sqrt{GM_\\odot\\left(\\frac{2}{r} - \\frac{1}{a}\\right)} = 29.79\\sqrt{\\frac{2}{2.0} - \\frac{1}{1.5}} = 29.79\\sqrt{\\frac{1}{3}} \\approx 17.2\\ \\mathrm{km/s}.$$<p><strong>Answer: (D)</strong> $17.2\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q17",
        "n": 17,
        "part": "Part II · Intermediate",
        "module": "T4",
        "topic": "Binary Stars",
        "difficulty": "medium",
        "lore": "",
        "statement": "A visual binary has an angular semi-major axis of $0.50^{\\prime\\prime}$ for its relative orbit, a parallax of $0.050^{\\prime\\prime}$ and an orbital period of $20\\ \\mathrm{years}$. Calculate the total mass of the system.",
        "options": [
            "$2.5\\,M_\\odot$",
            "$1.25\\,M_\\odot$",
            "$5.0\\,M_\\odot$",
            "$0.50\\,M_\\odot$"
        ],
        "answer": "A",
        "derivation": "<p>The physical semi-major axis in AU is $a = \\alpha''/p'' = 0.50''/0.050'' = 10\\ \\mathrm{AU}$. By Kepler's third law:</p>$$M_{\\mathrm{total}} = \\frac{a^3}{P^2} = \\frac{10^3}{20^2} = \\frac{1000}{400} = 2.5\\,M_\\odot.$$<p><strong>Answer: (A)</strong> $2.5\\,M_\\odot$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q18",
        "n": 18,
        "part": "Part II · Intermediate",
        "module": "T9",
        "topic": "Exoplanet Transits",
        "difficulty": "medium",
        "lore": "",
        "statement": "A dark planet transits a Sun-like star ($R_\\star = R_\\odot$) and blocks $1.0\\%$ of its light at mid-transit. Assuming a uniformly bright stellar disc, calculate the planet's radius in Earth radii.",
        "options": [
            "$1.09\\,R_E$",
            "$5.5\\,R_E$",
            "$10.9\\,R_E$",
            "$109\\,R_E$"
        ],
        "answer": "C",
        "derivation": "<p>For a uniform stellar disc, the transit depth is $\\Delta F/F = (R_p/R_\\star)^2 = 0.010$:</p>$$R_p = 0.10\\,R_\\odot = 0.10 \\times \\frac{6.96\\times 10^8\\ \\mathrm{m}}{6.37\\times 10^6\\ \\mathrm{m}}\\,R_E \\approx 10.9\\,R_E.$$<p><strong>Answer: (C)</strong> $10.9\\,R_E$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q19",
        "n": 19,
        "part": "Part II · Intermediate",
        "module": "T9",
        "topic": "Planetary Equilibrium",
        "difficulty": "medium",
        "lore": "",
        "statement": "A rapidly rotating planet orbits the Sun at $1.52\\ \\mathrm{AU}$ and has a Bond albedo of $0.25$. It absorbs sunlight on its cross-section and re-radiates as a blackbody from its whole surface. Calculate its equilibrium temperature.",
        "options": [
            "$149\\ \\mathrm{K}$",
            "$210\\ \\mathrm{K}$",
            "$226\\ \\mathrm{K}$",
            "$297\\ \\mathrm{K}$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Isothermal blackbody equilibrium</strong> (absorbing over $\\pi R_p^2$, radiating over $4\\pi R_p^2$):</p>$$T_{\\mathrm{eq}} = \\left[\\frac{L_\\odot(1 - A)}{16\\pi\\sigma d^2}\\right]^{1/4} = \\left[\\frac{(3.83\\times 10^{26})(0.75)}{16\\pi(5.670\\times 10^{-8})(1.52\\times 1.496\\times 10^{11})^2}\\right]^{1/4} \\approx 210\\ \\mathrm{K}.$$<p><strong>Answer: (B)</strong> $210\\ \\mathrm{K}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q20",
        "n": 20,
        "part": "Part II · Intermediate",
        "module": "T12",
        "topic": "Hubble's Law",
        "difficulty": "medium",
        "lore": "",
        "statement": "The $[\\mathrm{O\\,\\textsc{iii}}]$ line (rest wavelength $500.7\\ \\mathrm{nm}$) of a distant galaxy is observed at $513.2\\ \\mathrm{nm}$. The galaxy has an angular diameter of $5.0^{\\prime\\prime}$. Using Hubble's law and $z\\ll1$, calculate the galaxy's physical diameter.",
        "options": [
            "$1.3\\ \\mathrm{kpc}$",
            "$5.2\\ \\mathrm{kpc}$",
            "$26\\ \\mathrm{kpc}$",
            "$2.6\\ \\mathrm{kpc}$"
        ],
        "answer": "D",
        "derivation": "<p><strong>Step 1 — Redshift and Hubble distance</strong> (using $H_0 = 70\\ \\mathrm{km\\,s^{-1}\\,Mpc^{-1}}$):</p>$$z = \\frac{513.2 - 500.7}{500.7} \\approx 0.02497, \\qquad d = \\frac{cz}{H_0} \\approx \\frac{7484\\ \\mathrm{km/s}}{70} \\approx 106.9\\ \\mathrm{Mpc}.$$<p><strong>Step 2 — Physical diameter:</strong></p>$$D = d\\,\\theta = (106.9\\times 10^3\\ \\mathrm{kpc})\\,\\frac{5.0''}{206{,}265''} \\approx 2.59\\ \\mathrm{kpc} \\approx 2.6\\ \\mathrm{kpc}.$$<p><strong>Answer: (D)</strong> $2.6\\ \\mathrm{kpc}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q21",
        "n": 21,
        "part": "Part II · Intermediate",
        "module": "T10",
        "topic": "Galactic Dynamics",
        "difficulty": "medium",
        "lore": "",
        "statement": "Gas orbits the centre of a galaxy on a circular orbit of radius $0.10\\ \\mathrm{pc}$ at a speed of $2000\\ \\mathrm{km/s}$. Assuming the orbit is governed by a central point mass, calculate that mass.",
        "options": [
            "$4.7\\times10^{7}\\,M_\\odot$",
            "$1.9\\times10^{8}\\,M_\\odot$",
            "$9.3\\times10^{7}\\,M_\\odot$",
            "$9.3\\times10^{9}\\,M_\\odot$"
        ],
        "answer": "C",
        "derivation": "<p>For circular motion around a central point mass ($r = 0.10\\ \\mathrm{pc} = 3.086\\times 10^{15}\\ \\mathrm{m}$, $v = 2.0\\times 10^6\\ \\mathrm{m/s}$):</p>$$M = \\frac{v^2 r}{G} = \\frac{(2.0\\times 10^6)^2(3.086\\times 10^{15})}{6.67\\times 10^{-11}} \\approx 1.85\\times 10^{38}\\ \\mathrm{kg} \\approx 9.3\\times 10^7\\,M_\\odot.$$<p><strong>Answer: (C)</strong> $9.3\\times 10^7\\,M_\\odot$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q22",
        "n": 22,
        "part": "Part II · Intermediate",
        "module": "T5",
        "topic": "Stellar Evolution",
        "difficulty": "medium",
        "lore": "",
        "statement": "A main-sequence star of mass $2.5\\,M_\\odot$ follows $L\\propto M^{3.5}$. The Sun's main-sequence lifetime is $10\\ \\mathrm{Gyr}$. Assuming lifetime $\\propto M/L$, calculate the lifetime of the $2.5\\,M_\\odot$ star.",
        "options": [
            "$1.0\\ \\mathrm{Gyr}$",
            "$0.4\\ \\mathrm{Gyr}$",
            "$2.5\\ \\mathrm{Gyr}$",
            "$4.0\\ \\mathrm{Gyr}$"
        ],
        "answer": "A",
        "derivation": "<p>With $L \\propto M^{3.5}$, main-sequence lifetime scales as $\\tau \\propto M/L \\propto M^{-2.5}$:</p>$$\\tau = 10\\ \\mathrm{Gyr}\\times (2.5)^{-2.5} \\approx 10 \\times 0.1012 \\approx 1.0\\ \\mathrm{Gyr}.$$<p><strong>Answer: (A)</strong> $1.0\\ \\mathrm{Gyr}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q23",
        "n": 23,
        "part": "Part II · Intermediate",
        "module": "T4",
        "topic": "Stellar Kinematics",
        "difficulty": "medium",
        "lore": "",
        "statement": "A nearby star has a proper motion of $0.80^{\\prime\\prime}/\\mathrm{yr}$, a parallax of $0.100^{\\prime\\prime}$ and a radial velocity of $30\\ \\mathrm{km/s}$. Calculate its total space velocity.",
        "options": [
            "$23\\ \\mathrm{km/s}$",
            "$48\\ \\mathrm{km/s}$",
            "$68\\ \\mathrm{km/s}$",
            "$38\\ \\mathrm{km/s}$"
        ],
        "answer": "B",
        "derivation": "<p>The tangential velocity is $v_t = 4.74\\,\\frac{\\mu''}{p''} = 4.74\\,\\frac{0.80}{0.100} = 37.9\\ \\mathrm{km/s}$. Combine with $v_r = 30\\ \\mathrm{km/s}$:</p>$$v = \\sqrt{v_t^2 + v_r^2} = \\sqrt{37.9^2 + 30^2} \\approx 48.4\\ \\mathrm{km/s} \\approx 48\\ \\mathrm{km/s}.$$<p><strong>Answer: (B)</strong> $48\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q24",
        "n": 24,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Geostationary Orbits",
        "difficulty": "medium",
        "lore": "",
        "statement": "A satellite orbits Earth once per sidereal day ($86164\\ \\mathrm{s}$) in a circular, equatorial orbit. Calculate its altitude above Earth's surface.",
        "options": [
            "$2.02\\times10^{4}\\ \\mathrm{km}$",
            "$4.22\\times10^{4}\\ \\mathrm{km}$",
            "$3.58\\times10^{4}\\ \\mathrm{km}$",
            "$8.46\\times10^{4}\\ \\mathrm{km}$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Geostationary radius</strong> ($T = 86164\\ \\mathrm{s}$):</p>$$r = \\left(\\frac{\\mu_E T^2}{4\\pi^2}\\right)^{1/3} = \\left(\\frac{3.986\\times 10^{14}\\times 86164^2}{4\\pi^2}\\right)^{1/3} \\approx 4.216\\times 10^4\\ \\mathrm{km}.$$<p>Subtract Earth's radius $R_E = 6.37\\times 10^3\\ \\mathrm{km}$:</p>$$h = r - R_E \\approx 3.58\\times 10^4\\ \\mathrm{km}.$$<p><strong>Answer: (C)</strong> $3.58\\times 10^4\\ \\mathrm{km}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q25",
        "n": 25,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Synodic Period",
        "difficulty": "medium",
        "lore": "",
        "statement": "Seen from Earth, a planet that orbits inside Earth's orbit returns to the same configuration every $400\\ \\mathrm{days}$. Given Earth's sidereal period of $365.25\\ \\mathrm{days}$, calculate the sidereal period of the planet.",
        "options": [
            "$382\\ \\mathrm{days}$",
            "$765\\ \\mathrm{days}$",
            "$4200\\ \\mathrm{days}$",
            "$191\\ \\mathrm{days}$"
        ],
        "answer": "D",
        "derivation": "<p>For an inferior planet ($P < P_\\oplus$), $\\frac{1}{S} = \\frac{1}{P} - \\frac{1}{P_\\oplus}$:</p>$$\\frac{1}{P} = \\frac{1}{P_\\oplus} + \\frac{1}{S} = \\frac{1}{365.25} + \\frac{1}{400} \\implies P \\approx 191\\ \\mathrm{days}.$$<p><strong>Answer: (D)</strong> $191\\ \\mathrm{days}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q26",
        "n": 26,
        "part": "Part II · Intermediate",
        "module": "T2",
        "topic": "Multiple Star Photometry",
        "difficulty": "medium",
        "lore": "",
        "statement": "Three stars lie so close together on the sky that they are seen as one point source. Their apparent magnitudes are $3.00$, $3.00$ and $5.00$. Calculate the apparent magnitude of the combined source.",
        "options": [
            "$1.50$",
            "$2.16$",
            "$2.25$",
            "$3.67$"
        ],
        "answer": "B",
        "derivation": "<p>Sum the fluxes using $F \\propto 10^{-0.4m}$:</p>$$m_{\\mathrm{tot}} = -2.5\\log_{10}\\left(10^{-1.2} + 10^{-1.2} + 10^{-2.0}\\right) = 3.00 - 2.5\\log_{10}(2 + 10^{-0.8}) \\approx 3.00 - 0.835 = 2.16.$$<p><strong>Answer: (B)</strong> $2.16$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q27",
        "n": 27,
        "part": "Part II · Intermediate",
        "module": "T5",
        "topic": "Stefan-Boltzmann Law",
        "difficulty": "medium",
        "lore": "",
        "statement": "A star has a luminosity of $100\\,L_\\odot$ and an effective temperature of $10\\,000\\ \\mathrm{K}$. Calculate its radius.",
        "options": [
            "$3.33\\,R_\\odot$",
            "$1.67\\,R_\\odot$",
            "$5.77\\,R_\\odot$",
            "$10.0\\,R_\\odot$"
        ],
        "answer": "A",
        "derivation": "<p>From $L/L_\\odot = (R/R_\\odot)^2(T/T_\\odot)^4$ with $T_\\odot \\approx 5778\\ \\mathrm{K}$:</p>$$\\frac{R}{R_\\odot} = \\sqrt{\\frac{L}{L_\\odot}}\\left(\\frac{T_\\odot}{T}\\right)^2 = 10\\left(\\frac{5778}{10000}\\right)^2 \\approx 3.33.$$<p><strong>Answer: (A)</strong> $3.33\\,R_\\odot$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q28",
        "n": 28,
        "part": "Part II · Intermediate",
        "module": "T3",
        "topic": "CCD Signal-to-Noise",
        "difficulty": "medium",
        "lore": "",
        "statement": "A CCD records $400\\ \\mathrm{electrons\\ per\\ second}$ from a star and $100\\ \\mathrm{electrons\\ per\\ second}$ from the sky background inside the aperture. Assuming photon noise only (no read noise, no dark current), calculate the exposure time needed to reach a signal-to-noise ratio of $50$.",
        "options": [
            "$3.9\\ \\mathrm{s}$",
            "$6.25\\ \\mathrm{s}$",
            "$7.8\\ \\mathrm{s}$",
            "$15.6\\ \\mathrm{s}$"
        ],
        "answer": "C",
        "derivation": "<p>In the photon-noise limit with source rate $S = 400\\ \\mathrm{e^-/s}$ and sky rate $B = 100\\ \\mathrm{e^-/s}$:</p>$$\\mathrm{SNR} = \\frac{St}{\\sqrt{(S + B)t}} = \\frac{S\\sqrt{t}}{\\sqrt{S+B}} \\implies t = \\frac{\\mathrm{SNR}^2(S+B)}{S^2} = \\frac{50^2(500)}{400^2} = 7.8125\\ \\mathrm{s} \\approx 7.8\\ \\mathrm{s}.$$<p><strong>Answer: (C)</strong> $7.8\\ \\mathrm{s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q29",
        "n": 29,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Lagrange Points",
        "difficulty": "medium",
        "lore": "",
        "statement": "The Sun–Earth L1 point lies at a distance $r \\approx a\\,(m/3M)^{1/3}$ from Earth, where $a = 1\\ \\mathrm{AU}$ is the Earth–Sun distance, $m$ is Earth's mass and $M$ is the Sun's mass. Calculate $r$.",
        "options": [
            "$1.5\\times10^{6}\\ \\mathrm{km}$",
            "$1.5\\times10^{5}\\ \\mathrm{km}$",
            "$2.2\\times10^{6}\\ \\mathrm{km}$",
            "$3.8\\times10^{5}\\ \\mathrm{km}$"
        ],
        "answer": "A",
        "derivation": "<p>Substitute $a = 1.496\\times 10^8\\ \\mathrm{km}$, $m = M_E = 5.97\\times 10^{24}\\ \\mathrm{kg}$, and $M = M_\\odot = 1.99\\times 10^{30}\\ \\mathrm{kg}$:</p>$$r \\approx a\\left(\\frac{M_E}{3M_\\odot}\\right)^{1/3} = 1.496\\times 10^8\\left(\\frac{5.97\\times 10^{24}}{3\\times 1.99\\times 10^{30}}\\right)^{1/3} = 1.496\\times 10^8\\times 10^{-2} \\approx 1.5\\times 10^6\\ \\mathrm{km}.$$<p><strong>Answer: (A)</strong> $1.5\\times 10^6\\ \\mathrm{km}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q30",
        "n": 30,
        "part": "Part II · Intermediate",
        "module": "T1",
        "topic": "Diurnal Motion",
        "difficulty": "medium",
        "lore": "",
        "statement": "An observer at latitude $\\varphi = 48^\\circ\\mathrm{N}$ watches a star of declination $\\delta = -35^\\circ$. Ignoring refraction, for how long is the star above the horizon during one rotation of the sky?",
        "options": [
            "$2^{\\mathrm{h}}36^{\\mathrm{m}}$",
            "$5^{\\mathrm{h}}12^{\\mathrm{m}}$",
            "$10^{\\mathrm{h}}24^{\\mathrm{m}}$",
            "$18^{\\mathrm{h}}48^{\\mathrm{m}}$"
        ],
        "answer": "B",
        "derivation": "<p>At rising and setting ($h = 0$), $\\cos H_0 = -\\tan\\varphi\\tan\\delta$:</p>$$\\cos H_0 = -\\tan(48^\\circ)\\tan(-35^\\circ) \\approx 0.7777 \\implies H_0 \\approx 38.95^\\circ.$$<p>The total time above the horizon is $2H_0 / (15^\\circ/\\mathrm{h}) \\approx 5.194\\ \\mathrm{h} = 5^{\\mathrm{h}}12^{\\mathrm{m}}$.</p><p><strong>Answer: (B)</strong> $5^{\\mathrm{h}}12^{\\mathrm{m}}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q31",
        "n": 31,
        "part": "Part III · The Intermission",
        "module": "T1",
        "topic": "Rotating Bodies & Escape",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Intermission (The Games of the Gods):</strong> The POTD War was on pause. Alex and Robert finally dared to sit down. The three gods, Mihai, Albert and Matei, the keepers of Theory, Time and Creation, did not rest. With no war to watch, the silence was unbearable. <em>\"I am bored,\"</em> said Matei. <em>\"So am I,\"</em> said Mihai. <em>\"Then let us play,\"</em> said Albert, and the universe became their game board. They appointed Alex and Robert as referees and made them check every move with a calculator. Nine games and one grand finale followed.",
        "statement": "<strong>Game 1: Spin the Top.</strong><br>Matei builds a spherical asteroid of radius $10.0\\ \\mathrm{km}$ from loose rubble with a uniform density of $2000\\ \\mathrm{kg\\,m^{-3}}$, held together only by its own gravity (no cohesion). He sets it spinning with a period of $4.00\\ \\mathrm{h}$. \"Now try to throw something off it,\" he teases Mihai. Mihai stands on the equator and launches a rock <em>horizontally, towards the east</em>, with speed $u$ measured relative to the ground.<br><br><strong>What is the minimum $u$ for the rock to escape the asteroid completely?</strong>",
        "options": [
            "$3.1\\ \\mathrm{m/s}$",
            "$10.6\\ \\mathrm{m/s}$",
            "$14.9\\ \\mathrm{m/s}$",
            "$6.2\\ \\mathrm{m/s}$"
        ],
        "answer": "D",
        "derivation": "<p><strong>Step 1 — Inertial escape speed at the surface</strong> ($M = \\frac{4}{3}\\pi R^3\\rho$):</p>$$v_{\\mathrm{esc}} = \\sqrt{\\frac{2GM}{R}} = R\\sqrt{\\frac{8\\pi G\\rho}{3}} = 10^4\\sqrt{\\frac{8\\pi(6.67\\times 10^{-11})(2000)}{3}} \\approx 10.57\\ \\mathrm{m/s}.$$<p><strong>Step 2 — Equatorial rotation speed</strong> ($P = 4.00\\ \\mathrm{h} = 14400\\ \\mathrm{s}$):</p>$$v_{\\mathrm{rot}} = \\frac{2\\pi R}{P} = \\frac{2\\pi(10^4)}{14400} \\approx 4.36\\ \\mathrm{m/s}.$$<p>Launching eastwards adds to the asteroid's rotation, so the minimum ground-relative speed is:</p>$$u = v_{\\mathrm{esc}} - v_{\\mathrm{rot}} = 10.57 - 4.36 \\approx 6.2\\ \\mathrm{m/s}.$$<p><strong>Answer: (D)</strong> $6.2\\ \\mathrm{m/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q32",
        "n": 32,
        "part": "Part III · The Intermission",
        "module": "T1",
        "topic": "Hohmann Transfers & Synodic Timing",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Intermission (The Games of the Gods):</strong> The POTD War was on pause. Alex and Robert finally dared to sit down. The three gods, Mihai, Albert and Matei, the keepers of Theory, Time and Creation, did not rest. With no war to watch, the silence was unbearable. <em>\"I am bored,\"</em> said Matei. <em>\"So am I,\"</em> said Mihai. <em>\"Then let us play,\"</em> said Albert, and the universe became their game board. They appointed Alex and Robert as referees and made them check every move with a calculator. Nine games and one grand finale followed.",
        "statement": "<strong>Game 2: The Race to Mars.</strong><br>Earth and Mars move on circular, coplanar orbits of radii $1.000\\ \\mathrm{AU}$ and $1.524\\ \\mathrm{AU}$ in the same direction. Today the two planets are exactly at opposition (same heliocentric longitude). Albert wants to send a probe on a Hohmann transfer, leaving Earth tangentially and arriving at Mars after exactly half an ellipse, and he will launch at the <em>first</em> moment from today at which the geometry is right.<br><br><strong>How many days from today until the probe arrives at Mars?</strong>",
        "options": [
            "$943\\ \\mathrm{d}$",
            "$355\\ \\mathrm{d}$",
            "$684\\ \\mathrm{d}$",
            "$1202\\ \\mathrm{d}$"
        ],
        "answer": "A",
        "derivation": "<p><strong>Step 1 — Transfer time</strong> ($a_H = \\frac{1.000 + 1.524}{2} = 1.262\\ \\mathrm{AU}$):</p>$$t_{\\mathrm{trans}} = \\frac{1}{2}\\,a_H^{3/2}\\,T_\\oplus = 0.5(1.262)^{3/2}(365.25\\ \\mathrm{d}) \\approx 258.9\\ \\mathrm{d}.$$<p><strong>Step 2 — Required phase lead at launch:</strong> Mars has period $T_M = 1.524^{3/2}T_\\oplus \\approx 687.0\\ \\mathrm{d}$ and sweeps $\\omega_M t_{\\mathrm{trans}} \\approx 135.6^\\circ$ during the transfer, so Mars must lead Earth by $\\phi_{\\mathrm{lead}} = 180^\\circ - 135.6^\\circ = 44.4^\\circ$ at launch.</p><p><strong>Step 3 — Waiting time from opposition:</strong> Today $\\theta_M - \\theta_E = 0^\\circ$. Because Earth moves faster, $\\theta_M - \\theta_E$ decreases at the synodic rate $\\omega_E - \\omega_M = 360^\\circ/779.9\\ \\mathrm{d}$, so Earth must lap Mars by $360^\\circ - 44.4^\\circ = 315.6^\\circ$:</p>$$t_{\\mathrm{wait}} = \\frac{315.6^\\circ}{360^\\circ}\\times 779.9\\ \\mathrm{d} \\approx 683.6\\ \\mathrm{d} \\implies t_{\\mathrm{total}} = t_{\\mathrm{wait}} + t_{\\mathrm{trans}} \\approx 942.5\\ \\mathrm{d} \\approx 943\\ \\mathrm{d}.$$<p><strong>Answer: (A)</strong> $943\\ \\mathrm{d}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q33",
        "n": 33,
        "part": "Part III · The Intermission",
        "module": "T9",
        "topic": "Radial Velocity & Astrometry",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Intermission (The Games of the Gods):</strong> The POTD War was on pause. Alex and Robert finally dared to sit down. The three gods, Mihai, Albert and Matei, the keepers of Theory, Time and Creation, did not rest. With no war to watch, the silence was unbearable. <em>\"I am bored,\"</em> said Matei. <em>\"So am I,\"</em> said Mihai. <em>\"Then let us play,\"</em> said Albert, and the universe became their game board. They appointed Alex and Robert as referees and made them check every move with a calculator. Nine games and one grand finale followed.",
        "statement": "<strong>Game 3: The Treasure Hunt (Mihai).</strong><br>Mihai hides a planet. Alex and Robert may only watch the star: a $1.00\\,M_\\odot$ star whose radial velocity oscillates with a semi-amplitude of $12.0\\ \\mathrm{m/s}$ and a period of $4.00\\ \\mathrm{years}$. A sky-plane astrometric survey shows that the star's apparent orbit around the barycentre is an ellipse whose minor axis is $0.600$ times its major axis (only the shape is known, not the scale). The planet's orbit is circular, and the planet's mass is negligible compared to the star's when applying Kepler's third law.<br><br><strong>What is the true mass of the hidden planet in Jupiter masses?</strong>",
        "options": [
            "$0.67\\,M_J$",
            "$0.54\\,M_J$",
            "$0.84\\,M_J$",
            "$1.12\\,M_J$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Step 1 — Inclination from the astrometric projection:</strong> A circular orbit inclined by $i$ projects on the sky to an ellipse with axis ratio $b/a = \\cos i = 0.600$, so $\\sin i = \\sqrt{1 - 0.600^2} = 0.800$.</p><p><strong>Step 2 — Planet mass from radial-velocity amplitude:</strong> With $M_\\star = 1.00\\,M_\\odot$, $P = 4.00\\ \\mathrm{yr} = 1.262\\times 10^8\\ \\mathrm{s}$, the planet's orbital speed is $v_p = (2\\pi GM_\\star/P)^{1/3} \\approx 1.875\\times 10^4\\ \\mathrm{m/s}$. By momentum conservation $M_p v_p \\sin i = M_\\star K$:</p>$$M_p\\sin i = M_\\star\\frac{K}{v_p} \\approx 0.671\\,M_J \\implies M_p = \\frac{0.671\\,M_J}{0.800} \\approx 0.84\\,M_J.$$<p><strong>Answer: (C)</strong> $0.84\\,M_J$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q34",
        "n": 34,
        "part": "Part III · The Intermission",
        "module": "T10",
        "topic": "Virial Theorem & Tidal Radius",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Intermission (The Games of the Gods):</strong> The POTD War was on pause. Alex and Robert finally dared to sit down. The three gods, Mihai, Albert and Matei, the keepers of Theory, Time and Creation, did not rest. With no war to watch, the silence was unbearable. <em>\"I am bored,\"</em> said Matei. <em>\"So am I,\"</em> said Mihai. <em>\"Then let us play,\"</em> said Albert, and the universe became their game board. They appointed Alex and Robert as referees and made them check every move with a calculator. Nine games and one grand finale followed.",
        "statement": "<strong>Game 4: Tug of War.</strong><br>Albert and Mihai play tug of war with a star cluster: Albert pulls with gravity and Mihai with the motion of the stars. The cluster is modelled as a uniform sphere of radius $20\\ \\mathrm{pc}$ whose stars have a one-dimensional velocity dispersion of $\\sigma = 10\\ \\mathrm{km/s}$. It is in virial equilibrium. The cluster orbits the Galactic centre on a circular orbit at $R_g = 8.0\\ \\mathrm{kpc}$ in a galaxy with a flat rotation curve of $220\\ \\mathrm{km/s}$.<br><br><strong>What is the tidal radius of the cluster?</strong>",
        "options": [
            "$149\\ \\mathrm{pc}$",
            "$164\\ \\mathrm{pc}$",
            "$236\\ \\mathrm{pc}$",
            "$188\\ \\mathrm{pc}$"
        ],
        "answer": "D",
        "derivation": "<p><strong>Step 1 — Cluster mass from the virial theorem:</strong> For a uniform sphere, $U = -\\frac{3}{5}\\frac{GM^2}{R}$ and $K = \\frac{1}{2}M(3\\sigma^2)$ (isotropic 3D dispersion $\\langle v^2\\rangle = 3\\sigma^2$). Setting $2K + U = 0$:</p>$$M = \\frac{5 R\\sigma^2}{G} = \\frac{5(20\\ \\mathrm{pc})(10^4\\ \\mathrm{m/s})^2}{G} \\approx 2.33\\times 10^6\\,M_\\odot.$$<p><strong>Step 2 — Tidal radius in a flat rotation curve:</strong> For $V_c = \\text{const}$, $\\Phi(R) = V_c^2\\ln R$, so the radial tidal gradient is $\\Omega^2 - \\frac{d^2\\Phi}{dR^2} = \\frac{V_c^2}{R_g^2} - \\left(-\\frac{V_c^2}{R_g^2}\\right) = 2\\Omega^2$. Equating cluster gravity $GM/r_t^2 = 2\\Omega^2 r_t$:</p>$$r_t = \\left(\\frac{GM}{2\\Omega^2}\\right)^{1/3} = \\left(\\frac{5 R\\sigma^2 R_g^2}{2 V_c^2}\\right)^{1/3} = \\left(\\frac{5(20)(10)^2(8000)^2}{2(220)^2}\\right)^{1/3}\\ \\mathrm{pc} \\approx 188\\ \\mathrm{pc}.$$<p><strong>Answer: (D)</strong> $188\\ \\mathrm{pc}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q35",
        "n": 35,
        "part": "Part III · The Intermission",
        "module": "T1",
        "topic": "Hyperbolic Encounter & Impact Speed",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Intermission (The Games of the Gods):</strong> The POTD War was on pause. Alex and Robert finally dared to sit down. The three gods, Mihai, Albert and Matei, the keepers of Theory, Time and Creation, did not rest. With no war to watch, the silence was unbearable. <em>\"I am bored,\"</em> said Matei. <em>\"So am I,\"</em> said Mihai. <em>\"Then let us play,\"</em> said Albert, and the universe became their game board. They appointed Alex and Robert as referees and made them check every move with a calculator. Nine games and one grand finale followed.",
        "statement": "<strong>Game 5: Cosmic Pinball.</strong><br>Matei fires a rock at Earth: an asteroid on a prograde heliocentric orbit in the ecliptic plane, with semi-major axis $2.50\\ \\mathrm{AU}$ and eccentricity $0.700$. Earth's orbit is circular with radius $1.000\\ \\mathrm{AU}$. The asteroid crosses Earth's orbit and happens to collide with Earth at the crossing point. Ignore the atmosphere, the Moon, Earth's rotation and the Sun's gravity during the encounter itself.<br><br><strong>What is the rock's speed relative to Earth's surface at the instant of impact?</strong>",
        "options": [
            "$17.4\\ \\mathrm{km/s}$",
            "$20.7\\ \\mathrm{km/s}$",
            "$13.7\\ \\mathrm{km/s}$",
            "$37.7\\ \\mathrm{km/s}$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Step 1 — Asteroid heliocentric velocity at $r = r_\\oplus = 1.000\\ \\mathrm{AU}$:</strong> With $v_\\oplus = 29.79\\ \\mathrm{km/s}$, vis-viva gives</p>$$v_{\\mathrm{ast}} = v_\\oplus\\sqrt{\\frac{2}{1} - \\frac{1}{2.50}} = v_\\oplus\\sqrt{1.6} \\approx 37.68\\ \\mathrm{km/s}.$$<p>From specific angular momentum $h = \\sqrt{GM_\\odot a(1 - e^2)} = r_\\oplus v_t$:</p>$$v_t = v_\\oplus\\sqrt{a(1 - e^2)/r_\\oplus} = v_\\oplus\\sqrt{2.50(1 - 0.49)} \\approx 33.63\\ \\mathrm{km/s}, \\qquad v_r = \\sqrt{v_{\\mathrm{ast}}^2 - v_t^2} \\approx 16.98\\ \\mathrm{km/s}.$$<p><strong>Step 2 — Hyperbolic approach speed $v_\\infty$ and impact speed:</strong></p>$$v_\\infty = \\sqrt{(v_t - v_\\oplus)^2 + v_r^2} = \\sqrt{(3.85)^2 + (16.98)^2} \\approx 17.41\\ \\mathrm{km/s}.$$<p>Adding Earth's gravitational well ($v_{\\mathrm{esc},\\oplus} = \\sqrt{2\\mu_E/R_E} \\approx 11.19\\ \\mathrm{km/s}$):</p>$$v_{\\mathrm{imp}} = \\sqrt{v_\\infty^2 + v_{\\mathrm{esc},\\oplus}^2} = \\sqrt{17.41^2 + 11.19^2} \\approx 20.7\\ \\mathrm{km/s}.$$<p><strong>Answer: (B)</strong> $20.7\\ \\mathrm{km/s}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q36",
        "n": 36,
        "part": "Part III · The Intermission",
        "module": "T8",
        "topic": "Radiation Pressure & Dust Orbits",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Intermission (The Games of the Gods):</strong> The POTD War was on pause. Alex and Robert finally dared to sit down. The three gods, Mihai, Albert and Matei, the keepers of Theory, Time and Creation, did not rest. With no war to watch, the silence was unbearable. <em>\"I am bored,\"</em> said Matei. <em>\"So am I,\"</em> said Mihai. <em>\"Then let us play,\"</em> said Albert, and the universe became their game board. They appointed Alex and Robert as referees and made them check every move with a calculator. Nine games and one grand finale followed.",
        "statement": "<strong>Game 6: The Dust Storm.</strong><br>Mihai shatters a small body on a circular heliocentric orbit of radius $1.00\\ \\mathrm{AU}$. A spherical dust grain of radius $0.80\\ \\mu\\mathrm{m}$ and density $2500\\ \\mathrm{kg\\,m^{-3}}$, a perfect absorber, is released with exactly the parent body's velocity. It feels the Sun's gravity and radiation pressure ($L=L_\\odot$); ignore Poynting–Robertson drag and all other forces.<br><br><strong>What is the aphelion distance of the grain's new orbit?</strong>",
        "options": [
            "$1.57\\ \\mathrm{AU}$",
            "$1.67\\ \\mathrm{AU}$",
            "$2.35\\ \\mathrm{AU}$",
            "$3.70\\ \\mathrm{AU}$"
        ],
        "answer": "C",
        "derivation": "<p><strong>Step 1 — Radiation-to-gravity force ratio $\\beta$:</strong> For a perfectly absorbing sphere of radius $s = 0.80\\,\\mu\\mathrm{m}$ and density $\\rho = 2500\\ \\mathrm{kg\\,m^{-3}}$:</p>$$\\beta = \\frac{F_{\\mathrm{rad}}}{F_{\\mathrm{grav}}} = \\frac{3 L_\\odot}{16\\pi c G M_\\odot \\rho s} \\approx 0.2872.$$<p><strong>Step 2 — New orbit under reduced effective gravity</strong> $\\mu_{\\mathrm{eff}} = (1 - \\beta)GM_\\odot$: The grain starts at $r_p = 1.00\\ \\mathrm{AU}$ with perpendicular speed $v_0 = \\sqrt{GM_\\odot/r_p}$. Setting $v_0^2 = \\frac{\\mu_{\\mathrm{eff}}(1+e)}{r_p}$ gives $1 + e = \\frac{1}{1-\\beta} \\implies e = \\frac{\\beta}{1-\\beta} \\approx 0.403$.</p><p><strong>Step 3 — Aphelion distance:</strong></p>$$r_a = r_p\\,\\frac{1+e}{1-e} = \\frac{r_p}{1 - 2\\beta} = \\frac{1.00\\ \\mathrm{AU}}{1 - 2(0.2872)} \\approx 2.35\\ \\mathrm{AU}.$$<p><strong>Answer: (C)</strong> $2.35\\ \\mathrm{AU}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q37",
        "n": 37,
        "part": "Part III · The Intermission",
        "module": "T5",
        "topic": "Saha Ionisation Equation",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Intermission (The Games of the Gods):</strong> The POTD War was on pause. Alex and Robert finally dared to sit down. The three gods, Mihai, Albert and Matei, the keepers of Theory, Time and Creation, did not rest. With no war to watch, the silence was unbearable. <em>\"I am bored,\"</em> said Matei. <em>\"So am I,\"</em> said Mihai. <em>\"Then let us play,\"</em> said Albert, and the universe became their game board. They appointed Alex and Robert as referees and made them check every move with a calculator. Nine games and one grand finale followed.",
        "statement": "<strong>Game 7: Fire and Ice.</strong><br>Matei heats a cloud of pure hydrogen in local thermodynamic equilibrium at $T = 9000\\ \\mathrm{K}$, with a total hydrogen nucleus density (neutral plus ionised) of $n = 1.0\\times10^{21}\\ \\mathrm{m^{-3}}$. Consider only the hydrogen ground state ($g_H = 2$; also $g_p = 1$, $g_e = 2$) and ignore all other species. Use the Saha equation<br>$$\\frac{n_e n_p}{n_H} = \\frac{g_e g_p}{g_H}\\left(\\frac{2\\pi m_e kT}{h^2}\\right)^{3/2}e^{-\\chi/kT},$$<br>with $m_e = 9.109\\times10^{-31}\\ \\mathrm{kg}$, $k = 1.381\\times10^{-23}\\ \\mathrm{J/K}$, $h = 6.626\\times10^{-34}\\ \\mathrm{J\\,s}$, $\\chi = 13.6\\ \\mathrm{eV}$ and $1\\ \\mathrm{eV} = 1.602\\times10^{-19}\\ \\mathrm{J}$.<br><br><strong>What fraction of the hydrogen is ionised?</strong>",
        "options": [
            "$0.15$",
            "$0.27$",
            "$0.50$",
            "$0.20$"
        ],
        "answer": "D",
        "derivation": "<p>Let $x = n_p/n = n_e/n$ be the ionisation fraction so $n_H = (1-x)n$. With $g_e g_p / g_H = (2)(1)/2 = 1$, $T = 9000\\ \\mathrm{K}$, and $\\chi/(kT) = (13.6\\times 1.602\\times 10^{-19})/(1.381\\times 10^{-23}\\times 9000) \\approx 17.530$:</p>$$K = \\left(\\frac{2\\pi m_e kT}{h^2}\\right)^{3/2} e^{-\\chi/kT} \\approx (2.062\\times 10^{27})(2.437\\times 10^{-8}) \\approx 5.029\\times 10^{19}\\ \\mathrm{m^{-3}}.$$<p>Then $\\frac{x^2}{1 - x} = \\frac{K}{n} \\approx 0.0503$. Solving $x^2 + 0.0503 x - 0.0503 = 0$:</p>$$x = \\frac{-0.0503 + \\sqrt{0.0503^2 + 4(0.0503)}}{2} \\approx 0.200.$$<p><strong>Answer: (D)</strong> $0.20$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q38",
        "n": 38,
        "part": "Part III · The Intermission",
        "module": "T11",
        "topic": "Relativistic Jets",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Intermission (The Games of the Gods):</strong> The POTD War was on pause. Alex and Robert finally dared to sit down. The three gods, Mihai, Albert and Matei, the keepers of Theory, Time and Creation, did not rest. With no war to watch, the silence was unbearable. <em>\"I am bored,\"</em> said Matei. <em>\"So am I,\"</em> said Mihai. <em>\"Then let us play,\"</em> said Albert, and the universe became their game board. They appointed Alex and Robert as referees and made them check every move with a calculator. Nine games and one grand finale followed.",
        "statement": "<strong>Game 8: The Jets of Creation.</strong><br>Matei lights a quasar with a two-sided relativistic jet. Blobs of the same intrinsic speed are ejected in both directions, along a jet axis at an angle $\\theta$ to the line of sight. Radio observations measure apparent transverse speeds of $3.40\\,c$ for the blob in the approaching jet and $0.22\\,c$ for the blob in the receding jet. Ignore cosmological effects.<br><br><strong>What is the bulk Lorentz factor $\\gamma$ of the blobs?</strong>",
        "options": [
            "$4.17$",
            "$3.54$",
            "$2.09$",
            "$1.10$"
        ],
        "answer": "A",
        "derivation": "<p>For symmetric approaching and receding jet components, $\\beta_{\\mathrm{app},1} = \\frac{\\beta\\sin\\theta}{1 - \\beta\\cos\\theta} = 3.40$ and $\\beta_{\\mathrm{app},2} = \\frac{\\beta\\sin\\theta}{1 + \\beta\\cos\\theta} = 0.22$.</p><p>Eliminating $\\theta$ gives:</p>$$\\beta\\cos\\theta = \\frac{\\beta_{\\mathrm{app},1} - \\beta_{\\mathrm{app},2}}{\\beta_{\\mathrm{app},1} + \\beta_{\\mathrm{app},2}} = \\frac{3.18}{3.62} \\approx 0.8785, \\qquad \\beta\\sin\\theta = \\frac{2\\beta_{\\mathrm{app},1}\\beta_{\\mathrm{app},2}}{\\beta_{\\mathrm{app},1} + \\beta_{\\mathrm{app},2}} = \\frac{1.496}{3.62} \\approx 0.4133.$$<p>Thus $\\beta = \\sqrt{(\\beta\\cos\\theta)^2 + (\\beta\\sin\\theta)^2} \\approx 0.9708$, giving bulk Lorentz factor:</p>$$\\gamma = \\frac{1}{\\sqrt{1 - \\beta^2}} \\approx 4.17.$$<p><strong>Answer: (A)</strong> $4.17$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q39",
        "n": 39,
        "part": "Part III · The Intermission",
        "module": "T12",
        "topic": "Gravitational Microlensing",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Intermission (The Games of the Gods):</strong> The POTD War was on pause. Alex and Robert finally dared to sit down. The three gods, Mihai, Albert and Matei, the keepers of Theory, Time and Creation, did not rest. With no war to watch, the silence was unbearable. <em>\"I am bored,\"</em> said Matei. <em>\"So am I,\"</em> said Mihai. <em>\"Then let us play,\"</em> said Albert, and the universe became their game board. They appointed Alex and Robert as referees and made them check every move with a calculator. Nine games and one grand finale followed.",
        "statement": "<strong>Game 9: The Lens of Time.</strong><br>Albert bends light. A point-mass lens of $0.30\\,M_\\odot$ lies at $4.0\\ \\mathrm{kpc}$, and a background source at $8.0\\ \\mathrm{kpc}$. During a microlensing event the lens and source reach a minimum angular separation of $0.30\\ \\mathrm{mas}$. The point-lens magnification is $A(u) = (u^2+2)/\\left(u\\sqrt{u^2+4}\\right)$, with $u$ the angular separation in units of the Einstein radius. Only $50\\%$ of the baseline flux comes from the lensed source; the other $50\\%$ is unlensed blended light.<br><br><strong>By how many magnitudes does the total brightness increase at peak?</strong>",
        "options": [
            "$0.27\\ \\mathrm{mag}$",
            "$0.68\\ \\mathrm{mag}$",
            "$0.77\\ \\mathrm{mag}$",
            "$0.45\\ \\mathrm{mag}$"
        ],
        "answer": "D",
        "derivation": "<p><strong>Step 1 — Einstein angular radius</strong> ($M = 0.30\\,M_\\odot$, $D_L = 4.0\\ \\mathrm{kpc}$, $D_S = 8.0\\ \\mathrm{kpc}$):</p>$$\\theta_E = \\sqrt{\\frac{4GM}{c^2}\\frac{D_S - D_L}{D_L D_S}} = \\sqrt{\\frac{4(6.67\\times 10^{-11})(0.30\\times 1.99\\times 10^{30})}{(2.998\\times 10^8)^2}\\frac{1}{8.0\\ \\mathrm{kpc}}} \\approx 0.553\\ \\mathrm{mas}.$$<p><strong>Step 2 — Magnification and blended flux:</strong> At minimum separation $0.30\\ \\mathrm{mas}$, $u = 0.30/0.553 \\approx 0.543$, giving</p>$$A(u) = \\frac{u^2 + 2}{u\\sqrt{u^2 + 4}} \\approx 2.040.$$<p>With $50\\%$ lensed source and $50\\%$ unlensed blend, the total flux ratio is $F_{\\mathrm{peak}}/F_0 = 0.5 A + 0.5 \\approx 1.520$, so:</p>$$\\Delta m = 2.5\\log_{10}(1.520) \\approx 0.45\\ \\mathrm{mag}.$$<p><strong>Answer: (D)</strong> $0.45\\ \\mathrm{mag}$.</p>",
        "derivationSource": "unofficial"
    },
    {
        "id": "R2-Q40",
        "n": 40,
        "part": "Part III · The Intermission",
        "module": "T1",
        "topic": "Gravity Assist & Inclination Crank",
        "difficulty": "hard",
        "lore": "<strong>Part III — The Intermission (The Games of the Gods):</strong> The POTD War was on pause. Alex and Robert finally dared to sit down. The three gods, Mihai, Albert and Matei, the keepers of Theory, Time and Creation, did not rest. With no war to watch, the silence was unbearable. <em>\"I am bored,\"</em> said Matei. <em>\"So am I,\"</em> said Mihai. <em>\"Then let us play,\"</em> said Albert, and the universe became their game board. They appointed Alex and Robert as referees and made them check every move with a calculator. Nine games and one grand finale followed.",
        "statement": "<strong>Grand Finale: The Ulysses Run.</strong><br>For the finale, the three gods turn Jupiter into a gateway out of the ecliptic. A probe leaves Earth (circular orbit, $1.00\\ \\mathrm{AU}$) on a Hohmann transfer to Jupiter's circular orbit of radius $5.20\\ \\mathrm{AU}$, reaching Jupiter's orbit at aphelion exactly when Jupiter is there. Jupiter has $GM_J = 1.27\\times10^{17}\\ \\mathrm{m^3\\,s^{-2}}$ and $R_J = 7.15\\times10^{7}\\ \\mathrm{m}$. The probe passes Jupiter at a closest-approach distance of $10.0\\,R_J$. Treat the encounter as a hyperbolic two-body flyby in Jupiter's frame, ignoring the Sun's gravity during the encounter. The gods choose the orientation of the flyby plane so that the inclination of the probe's post-encounter heliocentric orbit to the ecliptic is as large as possible.<br><br><strong>What is that inclination?</strong>",
        "options": [
            "$25.6^\\circ$",
            "$18.1^\\circ$",
            "$21.2^\\circ$",
            "$13.0^\\circ$"
        ],
        "answer": "B",
        "derivation": "<p><strong>Step 1 — Arrival speed relative to Jupiter:</strong> On the Hohmann transfer ($a_H = 3.10\\ \\mathrm{AU}$), at aphelion $r_J = 5.20\\ \\mathrm{AU}$:</p>$$v_J = \\sqrt{\\frac{GM_\\odot}{r_J}} \\approx 13.06\\ \\mathrm{km/s}, \\qquad v_{\\mathrm{ap}} = \\sqrt{GM_\\odot\\left(\\frac{2}{r_J} - \\frac{1}{a_H}\\right)} \\approx 7.42\\ \\mathrm{km/s}.$$<p>Hence the incoming hyperbolic excess speed is $v_\\infty = v_J - v_{\\mathrm{ap}} \\approx 5.64\\ \\mathrm{km/s}$, directed opposite to $\\vec{v}_J$.</p><p><strong>Step 2 — Hyperbolic deflection angle</strong> at $r_p = 10.0 R_J = 7.15\\times 10^8\\ \\mathrm{m}$:</p>$$e_{\\mathrm{hyp}} = 1 + \\frac{r_p v_\\infty^2}{GM_J} = 1 + \\frac{(7.15\\times 10^8)(5643)^2}{1.27\\times 10^{17}} \\approx 1.179 \\implies \\delta = 2\\arcsin\\left(\\frac{1}{e_{\\mathrm{hyp}}}\\right) \\approx 116.0^\\circ.$$<p><strong>Step 3 — Maximum inclination:</strong> Rotating $\\vec{v}_{\\infty,\\mathrm{in}} = (-v_\\infty, 0, 0)$ by $\\delta$ straight out of the ecliptic plane puts all transverse deflection into $v_z$:</p>$$v_x = v_J - v_\\infty\\cos\\delta \\approx 13.06 - 5.64\\cos(116.0^\\circ) \\approx 15.54\\ \\mathrm{km/s}, \\qquad v_z = v_\\infty\\sin\\delta \\approx 5.07\\ \\mathrm{km/s}.$$$$i = \\arctan\\left(\\frac{v_z}{v_x}\\right) = \\arctan\\left(\\frac{5.07}{15.54}\\right) \\approx 18.1^\\circ.$$<p><strong>Answer: (B)</strong> $18.1^\\circ$.</p>",
        "derivationSource": "unofficial"
    }
];

/** Paper variants keyed by id (see ROUND_META.variantLabels). */
export const VARIANTS = Object.freeze({ main: PAPER_MAIN });

/** Default paper for this round. */
export const QUESTIONS = VARIANTS.main;
