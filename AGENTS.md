# Supernova Guide — Workspace Rules

## Stack & Conventions
- Static HTML5, vanilla CSS, and ES Modules (`type="module"`). Do NOT introduce React, bundlers, or build steps unless explicitly asked.
- Firebase project: `supernova-auth-92414` (inspect `js/auth.js` before modifying any auth/database calls).
- Math rendering: Preserve existing LaTeX/MathJax/KaTeX delimiters used in `js/data/`.
- Design system: Dark deep-space theme (`#0A0A0C` / existing CSS variables in root stylesheets), clean academic UI, no decorative clutter.

## Strict Scope Guardrails (DO NOT TOUCH)
- Do NOT build or modify D1 / D2 interactive data-reduction workbenches yet (`practice/data_methods.html`, `practice/data_full.html`).
- Do NOT edit `courses.html` or embed/link lecture recordings right now.
- Do NOT delete or alter SAC 2026 sponsor logos (`assets/img/sponsors/`), past standings, or verified competitor records.

## Definition of Done
- Zero console errors or broken relative paths (`./` vs `../`) across root, `/practice/`, and `/handouts/`.
- Verify UI changes visually on desktop and mobile (`<800px`) using `/browser` before reporting completion.
