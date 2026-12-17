// js/data/sac2026/index.js
// Registry of the three SAC 2026 rounds. Banks are lazy-loaded with dynamic
// import() so the mock page only downloads the paper the student selects.

import { validateRound } from './schema.js';

/** Lightweight lobby metadata (kept in sync with each round's ROUND_META). */
export const SAC2026_ROUNDS = Object.freeze([
    { round: 1, slug: 'round1', title: 'Open Qualifier', questionCount: 30, durationMin: 60, dateUTC: '2026-11-14', status: 'official' },
    { round: 2, slug: 'round2', title: 'Selection Round', questionCount: 40, durationMin: 60, dateUTC: '2026-11-19', status: 'mock' },
    { round: 3, slug: 'round3', title: 'Grand Final — The POTD War', questionCount: 45, durationMin: 90, dateUTC: '2026-11-21', status: 'official' }
]);

const LOADERS = {
    1: () => import('./round1.js'),
    2: () => import('./round2.js'),
    3: () => import('./round3.js')
};

/**
 * Load a round bank.
 * @param {1|2|3} round
 * @returns {Promise<{ meta: import('./schema.js').SacRoundMeta, constants: import('./schema.js').SacConstant[], variants: Object<string, import('./schema.js').SacQuestion[]>, errors: string[] }>}
 */
export async function loadRound(round) {
    const loader = LOADERS[round];
    if (!loader) throw new Error(`Unknown SAC 2026 round: ${round}`);
    const mod = await loader();
    return {
        meta: mod.ROUND_META,
        constants: mod.CONSTANTS,
        variants: mod.VARIANTS,
        errors: validateRound(mod.ROUND_META, mod.VARIANTS)
    };
}
