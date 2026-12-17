// js/data/sac2026/schema.js
// Shared schema, helpers and validation for the SAC 2026 past-exam question banks
// (round1.js · round2.js · round3.js). Dependency-free.
//
// Source of truth: questions & official answer keys restored from the archived
// SAC 2026 exam terminal (former js/sac2026_exam_data.js + admin grader keys).
// Statement/option text is preserved verbatim (MathJax `$…$` / `$$…$$` delimiters).

/**
 * @typedef {'A'|'B'|'C'|'D'} OptionLetter
 * @typedef {'easy'|'medium'|'hard'} SacDifficulty
 *
 * @typedef {Object} SacQuestion
 * @property {string}        id               Globally unique, e.g. "R3-Q12" or "R1A-Q7".
 * @property {number}        n                1-based number within its paper.
 * @property {string}        part             Original exam section label.
 * @property {string}        module           Curriculum module code (T1–T12, D1–D2, O1–O2).
 * @property {string}        topic            Sub-topic from the original module tag.
 * @property {SacDifficulty} difficulty
 * @property {number}        [weight]         Official tie-break difficulty weight (Grand Final only).
 * @property {string}        lore             Optional narrative preface (HTML), may be ''.
 * @property {string}        statement        Problem statement (HTML + LaTeX).
 * @property {string[]}      options          Exactly four options, in A–D order.
 * @property {OptionLetter}  answer           Official answer key letter.
 * @property {string}        derivation       Worked solution (HTML + LaTeX); '' if not yet written.
 * @property {'unofficial'|'pending'} derivationSource
 *
 * @typedef {Object} SacRoundMeta
 * @property {string}  id               e.g. "SAC2026_R3".
 * @property {1|2|3}   round
 * @property {string}  title
 * @property {string}  phaseLabel       Short label shown on cards.
 * @property {number}  questionCount
 * @property {number}  durationMin
 * @property {string}  dateUTC          ISO date the paper was sat.
 * @property {'official'|'mock'} status
 * @property {string}  scoring
 * @property {string}  note             Archive note shown in the lobby.
 * @property {Object<string,string>} variantLabels  Paper variant id → label.
 * @property {string}  defaultVariant
 *
 * @typedef {Object} SacConstant
 * @property {string} [quantity]
 * @property {string} [symbol]
 * @property {string} value     LaTeX value string.
 */

export const OPTION_LETTERS = Object.freeze(['A', 'B', 'C', 'D']);

/**
 * Split an archived module tag ("T1 · Kepler's Laws") into code + topic.
 * @param {string} tag
 * @returns {{ code: string, topic: string }}
 */
export function parseModuleTag(tag) {
    const m = /^\s*([TDO]\d{1,2})\s*[·:\-–]?\s*(.*)$/.exec(String(tag || ''));
    if (!m) return { code: 'T1', topic: String(tag || '').trim() };
    return { code: m[1], topic: m[2].trim() };
}

/**
 * Validate a round module's exports. Returns a list of human-readable problems
 * (empty array = valid). Used by the mock page in dev and by CI-style node checks.
 * @param {SacRoundMeta} meta
 * @param {Object<string, SacQuestion[]>} variants
 * @returns {string[]}
 */
export function validateRound(meta, variants) {
    const errors = [];
    const ids = new Set();
    Object.entries(variants).forEach(([variant, questions]) => {
        if (questions.length !== meta.questionCount) {
            errors.push(`${meta.id}/${variant}: expected ${meta.questionCount} questions, found ${questions.length}`);
        }
        questions.forEach((q, i) => {
            const where = `${meta.id}/${variant}/${q.id || i + 1}`;
            if (q.n !== i + 1) errors.push(`${where}: n=${q.n} out of order`);
            if (ids.has(q.id)) errors.push(`${where}: duplicate id`);
            ids.add(q.id);
            if (!Array.isArray(q.options) || q.options.length !== 4) errors.push(`${where}: needs exactly 4 options`);
            if (!OPTION_LETTERS.includes(q.answer)) errors.push(`${where}: invalid answer "${q.answer}"`);
            if (!/^[TDO]\d{1,2}$/.test(q.module)) errors.push(`${where}: invalid module "${q.module}"`);
            if (!['easy', 'medium', 'hard'].includes(q.difficulty)) errors.push(`${where}: invalid difficulty`);
            if (!q.statement) errors.push(`${where}: empty statement`);
        });
    });
    if (!variants[meta.defaultVariant]) errors.push(`${meta.id}: defaultVariant "${meta.defaultVariant}" missing`);
    return errors;
}
