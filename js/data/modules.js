// js/data/modules.js
// Supernova curriculum module catalogue (T1–T12 theory, D1–D2 data analysis,
// O1–O2 observational). Dependency-free; shared by js/data/usaaao_index.js,
// analytics.html, and the SAC 2026 mock topic breakdown.

/** Curriculum modules in display order. `file` lives under practice/. */
export const MODULES = [
    { code: 'T1', name: 'Positional & Celestial Mechanics', file: 'positional_celestial_mechanics.html', group: 'theory', color: '#B39CD0' },
    { code: 'T2', name: 'Radiation Physics & Relativity', file: 'radiation_relativity.html', group: 'theory', color: '#B39CD0' },
    { code: 'T3', name: 'Astronomical Instrumentation', file: 'astronomical_instrumentation.html', group: 'theory', color: '#B39CD0' },
    { code: 'T4', name: 'Stellar Parameters & Spectra', file: 'stellar_parameters.html', group: 'theory', color: '#B39CD0' },
    { code: 'T5', name: 'Stellar Structure & Atmospheres', file: 'stellar_structure.html', group: 'theory', color: '#B39CD0' },
    { code: 'T6', name: 'Interstellar Medium & Star Formation', file: 'interstellar_medium.html', group: 'theory', color: '#B39CD0' },
    { code: 'T7', name: 'Stellar Evolution', file: 'stellar_evolution.html', group: 'theory', color: '#B39CD0' },
    { code: 'T8', name: 'Stellar Remnants & GR', file: 'stellar_remnants.html', group: 'theory', color: '#B39CD0' },
    { code: 'T9', name: 'Planetary Systems & Exoplanets', file: 'planetary_systems.html', group: 'theory', color: '#B39CD0' },
    { code: 'T10', name: 'Galactic Structure', file: 'galactic_structure.html', group: 'theory', color: '#B39CD0' },
    { code: 'T11', name: 'Galactic Evolution & AGN', file: 'galactic_evolution.html', group: 'theory', color: '#B39CD0' },
    { code: 'T12', name: 'Cosmology & Universe Structure', file: 'cosmology.html', group: 'theory', color: '#B39CD0' },
    { code: 'D1', name: 'Data Analysis: Methods & Plotting', file: 'data_methods_plotting.html', group: 'data', color: '#35E6FF' },
    { code: 'D2', name: 'Data Analysis: Full Data Sets', file: 'data_full_sets.html', group: 'data', color: '#35E6FF' },
    { code: 'O1', name: 'Observational: Blind Map Practice', file: 'obs_blind_map.html', group: 'observational', color: '#FFC1CC' },
    { code: 'O2', name: 'Observational: Telescope Practice', file: 'obs_telescope.html', group: 'observational', color: '#FFC1CC' }
];

export const MODULE_IDS = MODULES.map((m) => m.code);

/** Map of module code → catalogue entry. */
export const MODULE_BY_CODE = Object.fromEntries(MODULES.map((m) => [m.code, m]));
