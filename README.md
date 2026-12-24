<div align="center">
  <img src="assets/img/supernova_logo.png" alt="Supernova Guide Logo" width="96" height="96" />
  <h1>Supernova Guide</h1>
  <p><strong>Zero-build, open-source Astronomy &amp; Astrophysics Olympiad training platform for IOAA and USAAAO preparation.</strong></p>

  <p>
    <a href="https://supernovaguide.com"><img src="https://img.shields.io/badge/Live-supernovaguide.com-35E6FF?style=flat-square&labelColor=101115" alt="Live Site: supernovaguide.com" /></a>
    <img src="https://img.shields.io/badge/Stack-HTML5%20%C2%B7%20CSS3%20%C2%B7%20ES6-2BE38A?style=flat-square&labelColor=101115" alt="Stack: Vanilla HTML5, CSS3, ES6" />
    <img src="https://img.shields.io/badge/Math-MathJax%20v3-B39CD0?style=flat-square&labelColor=101115" alt="MathJax v3" />
    <img src="https://img.shields.io/badge/Sync-Firebase%20RTDB-FFCF5C?style=flat-square&labelColor=101115" alt="Firebase Realtime Database" />
    <img src="https://img.shields.io/badge/Hosting-GitHub%20Pages-EDEDED?style=flat-square&labelColor=101115" alt="GitHub Pages" />
    <a href="https://discord.gg/KJATXYfan4"><img src="https://img.shields.io/badge/Discord-Join%20Community-5865F2?style=flat-square&labelColor=101115&logo=discord&logoColor=white" alt="Discord Community" /></a>
  </p>
</div>

---

## Platform Overview

Supernova Guide is a static web platform built by Olympiad students for structured theoretical, data-analysis, and observational astrophysics training. Across the repository, it ships **628 indexed problems** (**424** USAAAO archive entries covering all 385 First Round &amp; Practice Round questions from 2015–2026 plus **64** NAO / Second Round free-response problems from 2020–2026, **89** original 10-point rotation challenges, and **115** official SAC 2026 past-exam MCQs), a WebGL 3D planetarium, an interactive solar-tilt virtual lab, and cross-device progress tracking.

| Section | Entry Point | Scope &amp; Verified Contents | Status |
| :--- | :--- | :--- | :--- |
| **Landing &amp; Dashboard** | [`index.html`](index.html), [`dashboard.html`](dashboard.html) | Command hub surfacing active daily/weekly/monthly rotations, solved counters, rank progress, and quick navigation. | Live |
| **16-Module Olympiad Curriculum** | [`problems.html`](problems.html), [`practice/`](practice/), [`handouts/`](handouts/) | **12 Theory (`T1–T12`)**, **2 Data Analysis (`D1–D2`)**, and **2 Observational (`O1–O2`)** modules backed by **424 indexed USAAAO entries** (complete 2015 Practice + 2015–2026 First Round archive and 2020–2026 NAO / Second Round free-response archive) and 16 handout shells (`T1` Chapters 1–2 authored; `T1` Ch. 3–9, `T2–O2` handouts, and interactive `D1/D2` data-reduction workbenches in progress). | Practice live · Handouts &amp; D1/D2 in progress |
| **Rotations Calendar (`POTD · POTW · POTM`)** | [`challenges.html`](challenges.html), [`solar-lab.html`](solar-lab.html) | **89 original 10.0-point Olympiad problems** scheduled on UTC midnight cutoffs from `19.10.2026`: **77 POTDs** (`19.10.2026 – 03.01.2027`), **10 POTWs** (`19.10.2026 – 27.12.2026`), and **2 POTMs** (with the Chimera Flash 3D AGB simulator &amp; standalone 32-point Gauss–Legendre Solar Tilt Virtual Lab). Solutions unlock automatically once archived. | Live |
| **3D Observatory &amp; Planetarium** | [`planetarium.html`](planetarium.html) | Three.js WebGL celestial sphere &amp; 2D HUD loaded with **8,921 HYG stars**, **134 Messier/Caldwell/NGC DSOs**, and **88 IAU constellations** (stick figures + IAU boundaries), supporting blind-map/telescope drills, ELO leaderboards, and 1v1 Firebase RTDB lobbies. | Live |
| **Competitions &amp; SAC 2026 Mock** | [`competitions.html`](competitions.html), [`sac2026-mock.html`](sac2026-mock.html) | Official Supernova Astrophysics Cup (SAC 2026, 14–21 Nov 2026) results archive &amp; verified statistics (`data/sac2026_stats.json`), plus a timed/practice mock exam covering all **115 official MCQs** across Open Qualifier (30), Selection Round (40), and Grand Final (45). | Live |
| **Mistake Notebook** | [`notebook.html`](notebook.html) | Structured error log (`Physical Trap`, `Algebraic / Sign`, `Unit Mismatch`) with 3-stage spaced repetition (`1d Review`, `7d Review`, `30d Mastered`), synced to Firebase RTDB. | Live |
| **Diagnostic Analytics &amp; Profile** | [`analytics.html`](analytics.html), [`profile.html`](profile.html) | 16-module completion radar/breakdowns, timezone-safe daily streaks, difficulty counters (`easy`, `medium`, `hard`, `theory`), Chart.js activity timeline, and 13-tier rank progression (`Novice Observer` → `Astral Deity`). | Live |
| **Formula &amp; Constants Vault** | [`tools.html`](tools.html) | 4 interactive Olympiad calculators (Distance Modulus &amp; Extinction, Keplerian Vis-Viva, Telescope/CCD Plate Scale, Wien Peak &amp; Flux Ratio) and **16 one-click copy IAU/CODATA constants**. | Live |
| **Live Courses &amp; External Library** | [`courses.html`](courses.html), [`resources.html`](resources.html), [`community.html`](community.html) | November 2026 live lecture schedule (3 introductory sessions with local-time conversion and local RSVP; recordings not yet archived), curated external catalogs, and Discord community hub. | Live · Recordings planned |

---

## Tech Stack &amp; Architecture

Supernova Guide intentionally avoids bundlers, frameworks, and transpilation steps. Every page serves static HTML5, vanilla CSS3 on the canonical `#0A0A0C` dark deep-space theme (`Bricolage Grotesque`, `Inter`, `Space Mono`), and native browser ES Modules (`type="module"`).

- **Shared Navigation Shell ([`js/layout.js`](js/layout.js), [`js/quick_search.js`](js/quick_search.js), [`css/layout.css`](css/layout.css)):** Mounts the unified desktop sidebar, `<= 800px` sticky mobile header + slide-out drawer, active route states (handling root vs. `/practice/` and `/handouts/` relative prefixes), and the `Ctrl+K` / `Cmd+K` quick-search modal.
- **Auth &amp; Cross-Device Progress Sync ([`js/auth.js`](js/auth.js), [`js/progress.js`](js/progress.js), [`database.rules.json`](database.rules.json)):** Connects to Firebase project `supernova-auth-92414` (Firebase Auth + Realtime Database in `europe-west1`) to synchronize solved problem IDs, daily streaks, Mistake Notebook cards, Planetarium ELO ratings, and 1v1 lobbies. Unauthenticated visitors get an anti-abuse **Guest Preview** (3 whitelisted sample problems + 1 timed 60-second Planetarium drill).
- **Structured Data Modules ([`js/data/`](js/data/)):**
  - [`js/data/modules.js`](js/data/modules.js) — Canonical 16-module syllabus catalogue (`T1–T12`, `D1–D2`, `O1–O2`).
  - [`js/data/rotations_data.js`](js/data/rotations_data.js) — Date-indexed `potdByDate`, ISO-week-indexed `potwByWeek`, and month-indexed `potmByMonth` catalog anchored to `EPOCH_UTC = Date.UTC(2026, 9, 19)` (`19.10.2026 00:00 UT`), with deterministic UTC status helpers (`archived`, `active`, `upcoming`).
  - [`js/data/usaaao_index.js`](js/data/usaaao_index.js) + `usaaao_2015_practice.js`, `usaaao_2015.js`…`usaaao_2026.js`, `usaaao_nao_2020.js`…`usaaao_nao_2026.js` — Normalized USAAAO problem bank (424 entries covering all 13 First Round &amp; Practice papers from 2015–2026 and 7 NAO / Second Round papers from 2020–2026).
  - [`js/data/sac2026/`](js/data/sac2026/) — Schema-validated Round 1, Round 2, and Round 3 papers for `sac2026-mock.html`.
- **Math &amp; Graphics:** MathJax v3 (`tex-mml-chtml.js`) for LaTeX derivations across practice sets, handouts, and rotations; Three.js `r128` for the WebGL planetarium; Chart.js for progress analytics; custom 32-point Gauss–Legendre quadrature engine ([`js/solar_lab/`](js/solar_lab/)) for POTM #2.
- **CI / Firebase Rules Automation ([`.github/workflows/deploy-firebase-rules.yml`](.github/workflows/deploy-firebase-rules.yml)):** Validates `firebase.json`, `.firebaserc`, and `database.rules.json` on pull requests and deploys RTDB rules automatically on `main` when `FIREBASE_SERVICE_ACCOUNT` is configured.

### Repository Layout

```text
supernova.github.io/
├── index.html, dashboard.html, challenges.html, planetarium.html
├── problems.html, analytics.html, notebook.html, tools.html, profile.html
├── competitions.html, sac2026-mock.html, solar-lab.html, courses.html
├── resources.html, community.html
├── css/
│   ├── layout.css                  # Unified shell, sidebar & <=800px mobile drawer
│   ├── planetarium.css             # 3D observatory & drill HUD styles
│   └── solar_lab.css               # POTM #2 Solar Tilt Virtual Lab styles
├── js/
│   ├── auth.js                     # Firebase Auth, difficultyMap, ranks & auth modal
│   ├── progress.js                 # Cross-device Firebase RTDB sync & Guest Preview store
│   ├── layout.js                   # Shared sidebar/mobile shell & route highlighting
│   ├── quick_search.js             # Ctrl+K / Cmd+K global search modal
│   ├── render_problems.js          # Module practice renderer, Round filter & NAO support
│   ├── handout_reader.js           # TOC + single-subchapter / continuous reader
│   ├── sac2026_mock.js             # SAC 2026 timed/practice mock exam engine
│   ├── data/
│   │   ├── modules.js              # 16-module curriculum metadata (T1–T12, D1–D2, O1–O2)
│   │   ├── rotations_data.js       # 77 POTDs, 10 POTWs, 2 POTMs + UTC calendar helpers
│   │   ├── usaaao_index.js         # Unified index over 424 USAAAO archive entries
│   │   ├── usaaao_2015_practice.js # 2015 Practice Round (20 MCQs)
│   │   ├── usaaao_2015..2026.js    # Complete 2015–2026 USAAAO First Round sets
│   │   ├── usaaao_nao_2020..2026.js# Complete 2020–2026 USAAAO NAO / Second Round sets
│   │   └── sac2026/                # Round 1 (30), Round 2 (40), Round 3 (45) MCQ papers
│   ├── planetarium/                # Three.js engine, HYG/DSO catalogs, drills, lobbies
│   └── solar_lab/                  # 32-pt Gauss–Legendre simulator & virtual station
├── practice/                       # 16 module practice pages (T1–T12, D1–D2, O1–O2)
├── handouts/                       # 16 module handout pages + t1_chapters/ (ch1–ch2 live)
├── data/                           # hyg_catalog.csv (8,921 stars), sac2026_stats.json
├── assets/img/                     # Logo, problem diagrams, team & SAC 2026 sponsors
├── potm/                           # Standalone LaTeX source & red-team audit for POTM #2
├── database.rules.json             # Firebase RTDB security & schema validation rules
├── .github/workflows/              # deploy-firebase-rules.yml (JSON check + RTDB deploy)
└── AGENTS.md                       # Workspace conventions & strict scope guardrails
```

---

## Local Development &amp; Authoring Standards

Because the site relies on native ES6 modules (`import` / `export`) and relative `fetch()` calls (e.g., `data/hyg_catalog.csv` and `handouts/t1_chapters/`), serve the repository over HTTP rather than opening HTML files directly with `file://`:

```bash
# Option 1: Python 3 built-in HTTP server
python3 -m http.server 8000

# Option 2: Node static server
npx serve -l 8000 .
```

Then open `http://localhost:8000/`.

### Previewing Upcoming Rotations

`challenges.html` enforces strict UTC midnight release windows (`EPOCH_UTC = 2026-10-19T00:00:00Z`) so future problems stay hidden in normal browsing. To inspect scheduled future POTDs, POTWs, and POTMs locally before their unlock date, append `?preview=true`:

```text
http://localhost:8000/challenges.html?preview=true
```

### Quality &amp; Authoring Checklist

All contributions must adhere to [`AGENTS.md`](AGENTS.md):

1. **Zero-Build Discipline:** Keep HTML5, vanilla CSS3 (`#0A0A0C` palette and existing CSS variables), and ES6 modules free of React, bundlers, or build steps.
2. **Rotation Problem Authoring ([`js/data/rotations_data.js`](js/data/rotations_data.js) &amp; [`js/auth.js`](js/auth.js)):**
   - Every POTD, POTW, and POTM totals **10.0 points** with matching subpart point allocations in both `description` and `solutionHtml`.
   - Verify all analytical derivations, unit conversions, and final numerical answers numerically using standard IAU/CODATA constants (matching [`tools.html`](tools.html)).
   - Keep every `uniqueId` synced in `difficultyMap` inside [`js/auth.js`](js/auth.js) (`'easy'`, `'medium'`, `'hard'`, `'theory'`).
   - Preserve MathJax v3 delimiters (`\\( ... \\)`, `$$ ... $$`) with properly double-escaped LaTeX backslashes inside JS template literals (`\\frac`, `\\odot`, `\\mathrm`, etc.).
3. **Syntax &amp; Browser Verification:**
   ```bash
   node --check js/data/rotations_data.js
   node --check js/auth.js
   ```
   Verify zero console errors, zero broken relative paths (`./` vs. `../` across root, `/practice/`, and `/handouts/`), and clean layout rendering on both **desktop** and **mobile (`< 800px`)** viewports.

---

## Community, Contact &amp; Links

- **Live Platform:** [supernovaguide.com](https://supernovaguide.com)
- **Discord Server:** [discord.gg/KJATXYfan4](https://discord.gg/KJATXYfan4) — submit active POTD/POTW/POTM solutions, join study discussions, and follow competition announcements.
- **Contact &amp; Submissions:** `contact@supernovaguide.com`
