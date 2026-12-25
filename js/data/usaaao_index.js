// js/data/usaaao_index.js
// Unified USAAAO problem registry — single source of truth for problem counts.
//
// Every consumer (analytics.html, problems.html module pills, dashboard.html,
// js/render_problems.js, guest-preview copy in js/auth.js) should import from here
// instead of re-listing the per-year files or hardcoding totals.
//
// Year files keep their original schema; this module only normalizes & tags them.
// Adding a new year: create js/data/usaaao_<year>.js and append it to YEAR_SOURCES.

import { MODULES, MODULE_IDS } from './modules.js';
import { usaaao_2015_practice } from './usaaao_2015_practice.js';
import { usaaao_2015 } from './usaaao_2015.js';
import { usaaao_2016 } from './usaaao_2016.js';
import { usaaao_2017 } from './usaaao_2017.js';
import { usaaao_2018 } from './usaaao_2018.js';
import { usaaao_2019 } from './usaaao_2019.js';
import { usaaao_2020 } from './usaaao_2020.js';
import { usaaao_2021 } from './usaaao_2021.js';
import { usaaao_2022 } from './usaaao_2022.js';
import { usaaao_2023 } from './usaaao_2023.js';
import { usaaao_2024 } from './usaaao_2024.js';
import { usaaao_2025 } from './usaaao_2025.js';
import { usaaao_2026 } from './usaaao_2026.js';
import { usaaao_nao_2014 } from './usaaao_nao_2014.js';
import { usaaao_nao_2015 } from './usaaao_nao_2015.js';
import { usaaao_nao_2016 } from './usaaao_nao_2016.js';
import { usaaao_nao_2017 } from './usaaao_nao_2017.js';
import { usaaao_nao_2018 } from './usaaao_nao_2018.js';
import { usaaao_nao_2019 } from './usaaao_nao_2019.js';
import { usaaao_nao_2020 } from './usaaao_nao_2020.js';
import { usaaao_nao_2021 } from './usaaao_nao_2021.js';
import { usaaao_nao_2022 } from './usaaao_nao_2022.js';
import { usaaao_nao_2023 } from './usaaao_nao_2023.js';
import { usaaao_nao_2024 } from './usaaao_nao_2024.js';
import { usaaao_nao_2025 } from './usaaao_nao_2025.js';
import { usaaao_nao_2026 } from './usaaao_nao_2026.js';

/**
 * @typedef {'T1'|'T2'|'T3'|'T4'|'T5'|'T6'|'T7'|'T8'|'T9'|'T10'|'T11'|'T12'|'D1'|'D2'|'O1'|'O2'} ModuleId
 * @typedef {'easy'|'medium'|'hard'|'theory'} DifficultyClass
 *
 * @typedef {Object} RegistryProblem   Original year-file entry plus normalized tags.
 * @property {string}          uniqueId         Stable progress key, e.g. "q17_18_usaaao_2022" or "p1_usaaao_nao_2024".
 * @property {string}          id               Display label, e.g. "Q17" or "P1".
 * @property {string}          competition      "USAAAO" or "USAAAO Practice".
 * @property {number}          year             2014 … 2026.
 * @property {string}          round            Paper the problem comes from ("First Round", "Practice Round", or "NAO / Second Round").
 * @property {'mcq'|'free-response'} format     Question format.
 * @property {ModuleId}        module           Curriculum module code (legacy untagged → "T1").
 * @property {string}          moduleName
 * @property {DifficultyClass} difficulty       Same value as the original `difficultyClass`.
 * @property {number|null}     difficultyScore  Parsed from `difficultyText` ("1.1 / 10.0" → 1.1).
 * @property {number[]}        questionNumbers  Paper question numbers covered (multi-part → [17, 18]).
 */

// Module catalogue lives in a dependency-free file so lightweight pages (e.g. the
// SAC 2026 mock) can label topics without loading the whole USAAAO bank.
export { MODULES, MODULE_IDS };

export const DEFAULT_ROUND = 'First Round';
export const NAO_ROUND = 'NAO / Second Round';

const ROUND_ORDER_DESC = {
    'NAO / Second Round': 0,
    'First Round': 1,
    'Practice Round': 2
};

/**
 * Per-paper sources covering the complete USAAAO archive (2014–2026):
 * First Round & Practice (2015–2026) and NAO / Second Round (2014–2026).
 * Individual problems may override with their own `round` field.
 */
const YEAR_SOURCES = [
    { year: 2015, round: 'Practice Round', problems: usaaao_2015_practice },
    { year: 2015, round: DEFAULT_ROUND, problems: usaaao_2015 },
    { year: 2016, round: DEFAULT_ROUND, problems: usaaao_2016 },
    { year: 2017, round: DEFAULT_ROUND, problems: usaaao_2017 },
    { year: 2018, round: DEFAULT_ROUND, problems: usaaao_2018 },
    { year: 2019, round: DEFAULT_ROUND, problems: usaaao_2019 },
    { year: 2020, round: DEFAULT_ROUND, problems: usaaao_2020 },
    { year: 2021, round: DEFAULT_ROUND, problems: usaaao_2021 },
    { year: 2022, round: DEFAULT_ROUND, problems: usaaao_2022 },
    { year: 2023, round: DEFAULT_ROUND, problems: usaaao_2023 },
    { year: 2024, round: DEFAULT_ROUND, problems: usaaao_2024 },
    { year: 2025, round: DEFAULT_ROUND, problems: usaaao_2025 },
    { year: 2026, round: DEFAULT_ROUND, problems: usaaao_2026 },
    { year: 2014, round: NAO_ROUND, problems: usaaao_nao_2014 },
    { year: 2015, round: NAO_ROUND, problems: usaaao_nao_2015 },
    { year: 2016, round: NAO_ROUND, problems: usaaao_nao_2016 },
    { year: 2017, round: NAO_ROUND, problems: usaaao_nao_2017 },
    { year: 2018, round: NAO_ROUND, problems: usaaao_nao_2018 },
    { year: 2019, round: NAO_ROUND, problems: usaaao_nao_2019 },
    { year: 2020, round: NAO_ROUND, problems: usaaao_nao_2020 },
    { year: 2021, round: NAO_ROUND, problems: usaaao_nao_2021 },
    { year: 2022, round: NAO_ROUND, problems: usaaao_nao_2022 },
    { year: 2023, round: NAO_ROUND, problems: usaaao_nao_2023 },
    { year: 2024, round: NAO_ROUND, problems: usaaao_nao_2024 },
    { year: 2025, round: NAO_ROUND, problems: usaaao_nao_2025 },
    { year: 2026, round: NAO_ROUND, problems: usaaao_nao_2026 }
];

function parseDifficultyScore(text) {
    const n = parseFloat(String(text || '').split('/')[0]);
    return Number.isFinite(n) ? n : null;
}

function parseQuestionNumbers(uniqueId, id) {
    const m = /^[qp](\d+)(?:_(\d+))?_/i.exec(uniqueId || '');
    if (m) {
        const start = Number(m[1]);
        const end = m[2] ? Number(m[2]) : start;
        const out = [];
        for (let i = start; i <= Math.max(start, end); i++) out.push(i);
        return out;
    }
    const n = parseInt(String(id || '').replace(/\D+/g, ''), 10);
    return Number.isFinite(n) ? [n] : [];
}

function normalize(problem, source) {
    const module = MODULE_IDS.includes(problem.module) ? problem.module : 'T1';
    const round = problem.round || source.round;
    const format = problem.format || (round === NAO_ROUND ? 'free-response' : 'mcq');
    return Object.freeze({
        ...problem,
        competition: problem.competition || 'USAAAO',
        year: Number(problem.year) || source.year,
        round,
        format,
        module,
        difficulty: problem.difficultyClass || 'easy',
        difficultyScore: parseDifficultyScore(problem.difficultyText),
        questionNumbers: parseQuestionNumbers(problem.uniqueId, problem.id)
    });
}

/** @type {ReadonlyArray<RegistryProblem>} Newest year first (NAO → First Round → Practice Round on same-year ties), paper order within a paper. */
export const USAAAO_PROBLEMS = Object.freeze(
    [...YEAR_SOURCES]
        .sort((a, b) => (b.year - a.year) || ((ROUND_ORDER_DESC[a.round] ?? 9) - (ROUND_ORDER_DESC[b.round] ?? 9)))
        .flatMap((src) => src.problems.map((p) => normalize(p, src)))
);

export const USAAAO_YEARS = [...new Set(YEAR_SOURCES.map((s) => s.year))];
export const INDEXED_YEARS = [...new Set(YEAR_SOURCES.filter((s) => s.problems.length > 0).map((s) => s.year))];
export const TOTAL_PROBLEMS = USAAAO_PROBLEMS.length;

const BY_ID = new Map(USAAAO_PROBLEMS.map((p) => [p.uniqueId, p]));

/** Look up a problem by its uniqueId. */
export function getProblemById(uniqueId) {
    return BY_ID.get(uniqueId) || null;
}

/**
 * Filter the registry. Every criterion is optional; arrays mean "any of".
 * @param {{year?: number|number[], round?: string|string[], module?: string|string[], difficulty?: string|string[]}} [filters]
 * @returns {RegistryProblem[]}
 */
export function getProblems(filters = {}) {
    const match = (value, want) => want === undefined || want === null || want === 'all'
        || (Array.isArray(want) ? want.includes(value) : value === want);
    return USAAAO_PROBLEMS.filter((p) =>
        match(p.year, filters.year)
        && match(p.round, filters.round)
        && match(p.module, filters.module)
        && match(p.difficulty, filters.difficulty)
    );
}

/**
 * Count problems grouped by a tag.
 * @param {'year'|'round'|'module'|'difficulty'} key
 * @param {RegistryProblem[]} [list]
 * @returns {Record<string, number>}
 */
export function countBy(key, list = USAAAO_PROBLEMS) {
    return list.reduce((acc, p) => {
        const k = p[key];
        acc[k] = (acc[k] || 0) + 1;
        return acc;
    }, {});
}

/** Number of indexed problems for a module code (0 if none). */
export function getModuleCount(code) {
    return getProblems({ module: code }).length;
}

/** Problems for one module, solved count against a Set of solved uniqueIds. */
export function getModuleProgress(code, solvedSet = new Set()) {
    const list = getProblems({ module: code });
    const solved = list.filter((p) => solvedSet.has(p.uniqueId)).length;
    return { total: list.length, solved };
}
