// js/progress.js
// Unified Cross-Device Progress, Streak, Mistake Notebook Sync (Firebase RTDB)
// and Anti-Abuse Guest Preview Trial state store for Supernova Guide.

import { getApp } from "https://www.gstatic.com/firebasejs/10.8.0/firebase-app.js";
import {
    getDatabase,
    ref,
    get,
    update,
    onValue
} from "https://www.gstatic.com/firebasejs/10.8.0/firebase-database.js";

// --- WHITELISTED ANTI-ABUSE GUEST PREVIEW CONFIG ---
export const GUEST_SAMPLE_PROBLEMS = [
    {
        uniqueId: 'q10_usaaao_2026',
        track: 'Theory',
        moduleCode: 'T1',
        moduleLabel: 'Theory · T1',
        title: 'Geostationary Satellite Altitude',
        source: 'USAAAO 2026 · Q10',
        practiceFile: 'practice/positional_celestial_mechanics.html'
    },
    {
        uniqueId: 'q17_18_usaaao_2022',
        track: 'Data / Astro',
        moduleCode: 'T4',
        moduleLabel: 'Data / Astro · T4',
        title: 'Eclipsing Binary Mass & Stellar Radius Ratio',
        source: 'USAAAO 2022 · Q17-18',
        practiceFile: 'practice/stellar_parameters.html'
    },
    {
        uniqueId: 'q16_usaaao_2023',
        track: 'Observational',
        moduleCode: 'O1',
        moduleLabel: 'Observational · O1',
        title: 'Blind Sky Map Constellation Identification',
        source: 'USAAAO 2023 · Q16',
        practiceFile: 'practice/obs_blind_map.html'
    }
];

export const GUEST_SAMPLE_LIMIT = GUEST_SAMPLE_PROBLEMS.length;
export const GUEST_PLANETARIUM_DRILL_LIMIT = 1;
export const GUEST_PLANETARIUM_DRILL_SECONDS = 60;
export const GUEST_PLANETARIUM_DRILL_MAX_TARGETS = 5;

const GUEST_SAMPLE_ID_SET = new Set(GUEST_SAMPLE_PROBLEMS.map((s) => s.uniqueId));
const GUEST_SAMPLES_STORAGE_KEY = 'supernova_guest_samples_viewed';
const GUEST_PLANETARIUM_DRILL_KEY = 'supernova_guest_planetarium_drill_used';
const LEGACY_MISTAKE_KEY = 'supernova_mistake_notebook';
const PLACEHOLDER_MISTAKE_IDS = new Set(['m1', 'm2', 'm3']);

const VALID_ID_REGEX = /^[a-zA-Z0-9_-]{1,64}$/;
const VALID_MISTAKE_CATEGORIES = new Set(['Physical Trap', 'Algebraic / Sign', 'Unit Mismatch']);
export const MISTAKE_STAGES = ['1d Review', '7d Review', '30d Mastered'];
const VALID_MISTAKE_STAGES = new Set(MISTAKE_STAGES);

// --- INTERNAL MODULE STATE ---
let configuredApp = null;
let rtdbInstance = null;
let activeUser = null;
let activeUid = null;
let authReady = false;
let syncStatus = 'idle'; // 'idle' | 'syncing' | 'synced' | 'local-only'
let sessionSeq = 0;
let progressUnsub = null;

let state = createEmptyProgressState();
const listeners = new Set();

function createEmptyProgressState() {
    return {
        solved: {},
        streak: { current: 0, longest: 0, lastActiveDate: '' },
        mistakes: {},
        migratedAt: '',
        updatedAt: ''
    };
}

export function configureProgressApp(firebaseApp) {
    configuredApp = firebaseApp || null;
    rtdbInstance = null;
}

function getDb() {
    if (rtdbInstance) return rtdbInstance;
    try {
        const app = configuredApp || getApp();
        rtdbInstance = getDatabase(app);
        return rtdbInstance;
    } catch {
        return null;
    }
}

// --- PURE NORMALIZATION & STREAK HELPERS ---
export function normalizeProblemId(rawId) {
    if (typeof rawId !== 'string') return '';
    let id = rawId.trim();
    if (!id) return '';
    if (id === 'q1_mech') id = 'q1_usaaao_2025';
    // Normalize legacy hyphenated multi-question IDs (e.g. q11-12_usaaao_2025 -> q11_12_usaaao_2025)
    id = id.replace(/^(q\d+)-(\d+_)/i, '$1_$2');
    if (!VALID_ID_REGEX.test(id)) return '';
    return id;
}

function normalizeIsoTimestamp(value, fallbackIso = new Date().toISOString()) {
    if (typeof value === 'string') {
        const trimmed = value.trim();
        if (trimmed.length >= 10 && trimmed.length <= 40 && !Number.isNaN(Date.parse(trimmed))) {
            return new Date(trimmed).toISOString();
        }
    } else if (typeof value === 'number' && Number.isFinite(value) && value > 0) {
        const d = new Date(value);
        if (!Number.isNaN(d.getTime())) return d.toISOString();
    }
    return fallbackIso;
}

function toLocalCalendarDate(isoString) {
    const d = new Date(isoString);
    if (Number.isNaN(d.getTime())) return '';
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, '0');
    const day = String(d.getDate()).padStart(2, '0');
    return `${y}-${m}-${day}`;
}

function calendarDateToDayIndex(dateStr) {
    if (!/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(dateStr)) return null;
    const [y, m, d] = dateStr.split('-').map(Number);
    return Math.floor(Date.UTC(y, m - 1, d) / 86400000);
}

/**
 * Deterministic, timezone-safe streak computation from solved timestamps.
 */
export function computeStreakFromSolved(solvedSource, previousLongest = 0, nowDate = new Date()) {
    const entries = Array.isArray(solvedSource)
        ? solvedSource
        : Object.values(solvedSource || {});

    const safePrevLongest = Number.isFinite(Number(previousLongest))
        ? Math.max(0, Math.min(36500, Math.floor(Number(previousLongest))))
        : 0;

    if (!entries.length) {
        return {
            current: 0,
            longest: safePrevLongest,
            lastActiveDate: ''
        };
    }

    const uniqueDates = [];
    const seen = new Set();
    for (const item of entries) {
        const ts = item?.solvedAt || item?.date;
        if (!ts) continue;
        const dateStr = toLocalCalendarDate(ts);
        if (dateStr && !seen.has(dateStr)) {
            seen.add(dateStr);
            uniqueDates.push(dateStr);
        }
    }

    if (!uniqueDates.length) {
        return {
            current: 0,
            longest: safePrevLongest,
            lastActiveDate: ''
        };
    }

    // Sort descending (most recent calendar day first)
    uniqueDates.sort((a, b) => (a < b ? 1 : a > b ? -1 : 0));
    const dayIndices = uniqueDates.map(calendarDateToDayIndex).filter((n) => n !== null);
    if (!dayIndices.length) {
        return { current: 0, longest: safePrevLongest, lastActiveDate: '' };
    }

    // Compute longest historical streak
    let longestRun = 1;
    let running = 1;
    for (let i = 0; i < dayIndices.length - 1; i++) {
        if (dayIndices[i] - dayIndices[i + 1] === 1) {
            running += 1;
            if (running > longestRun) longestRun = running;
        } else {
            running = 1;
        }
    }

    // Compute active current streak relative to today's local calendar day
    const todayStr = toLocalCalendarDate(nowDate.toISOString());
    const todayIdx = calendarDateToDayIndex(todayStr);
    let currentStreak = 0;

    if (todayIdx !== null && todayIdx - dayIndices[0] <= 1) {
        currentStreak = 1;
        for (let i = 0; i < dayIndices.length - 1; i++) {
            if (dayIndices[i] - dayIndices[i + 1] === 1) {
                currentStreak += 1;
            } else {
                break;
            }
        }
    }

    return {
        current: Math.min(36500, currentStreak),
        longest: Math.min(36500, Math.max(safePrevLongest, longestRun, currentStreak)),
        lastActiveDate: uniqueDates[0]
    };
}

export function sanitizeMistakeCard(raw, fallbackIso = new Date().toISOString()) {
    if (!raw || typeof raw !== 'object') return null;

    let id = typeof raw.id === 'string' ? raw.id.trim() : '';
    if (PLACEHOLDER_MISTAKE_IDS.has(id)) return null;
    if (!VALID_ID_REGEX.test(id)) {
        id = `m_${Date.now()}_${Math.random().toString(36).slice(2, 7)}`;
    }

    const title = String(raw.title ?? '').trim().slice(0, 200);
    const flaw = String(raw.flaw ?? '').trim().slice(0, 4000);
    const fix = String(raw.fix ?? '').trim().slice(0, 4000);
    if (!title || !flaw || !fix) return null;

    const moduleStr = String(raw.module ?? 'T1 · Positional & Celestial Mech').trim().slice(0, 100)
        || 'T1 · Positional & Celestial Mech';
    const category = VALID_MISTAKE_CATEGORIES.has(raw.category) ? raw.category : 'Physical Trap';
    const stage = VALID_MISTAKE_STAGES.has(raw.stage) ? raw.stage : '1d Review';
    const createdAt = normalizeIsoTimestamp(raw.createdAt || raw.date, fallbackIso);
    const updatedAt = normalizeIsoTimestamp(raw.updatedAt || createdAt, createdAt);

    return {
        id,
        title,
        module: moduleStr,
        category,
        stage,
        flaw,
        fix,
        createdAt,
        updatedAt
    };
}

function normalizeSolvedMap(rawSolved, fallbackIso = new Date().toISOString()) {
    const out = {};
    if (!rawSolved) return out;

    const addEntry = (rawId, rawTs) => {
        const id = normalizeProblemId(rawId);
        if (!id) return;
        const solvedAt = normalizeIsoTimestamp(rawTs, fallbackIso);
        const existing = out[id];
        if (!existing || Date.parse(solvedAt) < Date.parse(existing.solvedAt)) {
            out[id] = { id, solvedAt };
        }
    };

    if (Array.isArray(rawSolved)) {
        for (const item of rawSolved) {
            if (typeof item === 'string') {
                addEntry(item, fallbackIso);
            } else if (item && typeof item === 'object') {
                addEntry(item.id, item.solvedAt || item.date);
            }
        }
    } else if (typeof rawSolved === 'object') {
        for (const [key, val] of Object.entries(rawSolved)) {
            if (val && typeof val === 'object') {
                addEntry(val.id || key, val.solvedAt || val.date);
            } else if (typeof val === 'string') {
                addEntry(key, val);
            } else if (val === true) {
                addEntry(key, fallbackIso);
            }
        }
    }

    return out;
}

function normalizeMistakesMap(rawMistakes, fallbackIso = new Date().toISOString()) {
    const out = {};
    if (!rawMistakes) return out;

    const list = Array.isArray(rawMistakes)
        ? rawMistakes
        : (typeof rawMistakes === 'object' ? Object.entries(rawMistakes).map(([k, v]) => ({ id: k, ...(v || {}) })) : []);

    for (const raw of list) {
        const card = sanitizeMistakeCard(raw, fallbackIso);
        if (!card) continue;
        const existing = out[card.id];
        if (!existing) {
            out[card.id] = card;
        } else {
            const newMs = Date.parse(card.updatedAt) || 0;
            const oldMs = Date.parse(existing.updatedAt) || 0;
            const newStageIdx = MISTAKE_STAGES.indexOf(card.stage);
            const oldStageIdx = MISTAKE_STAGES.indexOf(existing.stage);
            if (newMs > oldMs || (newMs === oldMs && newStageIdx > oldStageIdx)) {
                out[card.id] = card;
            }
        }
    }

    return out;
}

/**
 * Pure one-time union merge between localStorage legacy progress and Firebase RTDB progress.
 * Keeps all solved IDs (preserving earliest timestamp), all Mistake Notebook cards (preferring
 * newest updatedAt), and recomputes streak preserving historical longest streak.
 */
export function unionMergeProgress(localData, remoteData, nowDate = new Date()) {
    const nowIso = nowDate.toISOString();
    const localSolved = normalizeSolvedMap(localData?.solved, nowIso);
    const remoteSolved = normalizeSolvedMap(remoteData?.solved, nowIso);

    const mergedSolved = { ...remoteSolved };
    for (const [id, entry] of Object.entries(localSolved)) {
        const existing = mergedSolved[id];
        if (!existing || Date.parse(entry.solvedAt) < Date.parse(existing.solvedAt)) {
            mergedSolved[id] = entry;
        }
    }

    const localMistakes = normalizeMistakesMap(localData?.mistakes, nowIso);
    const remoteMistakes = normalizeMistakesMap(remoteData?.mistakes, nowIso);

    const mergedMistakes = { ...remoteMistakes };
    for (const [cardId, card] of Object.entries(localMistakes)) {
        const existing = mergedMistakes[cardId];
        if (!existing) {
            mergedMistakes[cardId] = card;
        } else {
            const localMs = Date.parse(card.updatedAt) || 0;
            const remoteMs = Date.parse(existing.updatedAt) || 0;
            const localStageIdx = MISTAKE_STAGES.indexOf(card.stage);
            const remoteStageIdx = MISTAKE_STAGES.indexOf(existing.stage);
            if (localMs > remoteMs || (localMs === remoteMs && localStageIdx > remoteStageIdx)) {
                mergedMistakes[cardId] = card;
            }
        }
    }

    const prevLongest = Math.max(
        Number(localData?.streak?.longest) || 0,
        Number(remoteData?.streak?.longest) || 0
    );
    const mergedStreak = computeStreakFromSolved(mergedSolved, prevLongest, nowDate);
    const migratedAt = remoteData?.migratedAt
        ? normalizeIsoTimestamp(remoteData.migratedAt, nowIso)
        : nowIso;

    return {
        solved: mergedSolved,
        streak: mergedStreak,
        mistakes: mergedMistakes,
        migratedAt,
        updatedAt: nowIso
    };
}

export function buildRtdbProgressPayload(progressState) {
    const nowIso = new Date().toISOString();
    const payload = {
        streak: {
            current: Math.max(0, Math.min(36500, Math.floor(Number(progressState?.streak?.current) || 0))),
            longest: Math.max(0, Math.min(36500, Math.floor(Number(progressState?.streak?.longest) || 0))),
            lastActiveDate: typeof progressState?.streak?.lastActiveDate === 'string'
                ? progressState.streak.lastActiveDate
                : ''
        },
        updatedAt: normalizeIsoTimestamp(progressState?.updatedAt, nowIso)
    };
    if (progressState?.migratedAt) {
        payload.migratedAt = normalizeIsoTimestamp(progressState.migratedAt, nowIso);
    }
    const solvedMap = progressState?.solved || {};
    if (Object.keys(solvedMap).length > 0) {
        payload.solved = solvedMap;
    }
    const mistakesMap = progressState?.mistakes || {};
    if (Object.keys(mistakesMap).length > 0) {
        payload.mistakes = mistakesMap;
    }
    return payload;
}

// --- LOCALSTORAGE CACHE LAYER ---
function safeStorageGet(key) {
    try {
        return localStorage.getItem(key);
    } catch {
        return null;
    }
}

function safeStorageSet(key, val) {
    try {
        localStorage.setItem(key, val);
    } catch {
        // Ignore quota / private browsing errors
    }
}

function safeStorageRemove(key) {
    try {
        localStorage.removeItem(key);
    } catch {
        // Ignore storage errors
    }
}

export function clearActiveSessionCache() {
    safeStorageRemove('solvedProblems');
    safeStorageRemove(LEGACY_MISTAKE_KEY);
    try {
        for (let i = localStorage.length - 1; i >= 0; i--) {
            const key = localStorage.key(i);
            if (key && key.startsWith('solved_')) {
                localStorage.removeItem(key);
            }
        }
    } catch {
        // Ignore storage restrictions
    }
}

function readLegacyLocalDataForUid(uid, includeSharedSessionKeys) {
    const nowIso = new Date().toISOString();
    const solved = {};
    const mistakes = {};

    const mergeSolvedObj = (raw) => {
        const parsed = normalizeSolvedMap(raw, nowIso);
        for (const [id, entry] of Object.entries(parsed)) {
            if (!solved[id] || Date.parse(entry.solvedAt) < Date.parse(solved[id].solvedAt)) {
                solved[id] = entry;
            }
        }
    };

    const mergeMistakesObj = (raw) => {
        const parsed = normalizeMistakesMap(raw, nowIso);
        for (const [id, card] of Object.entries(parsed)) {
            if (!mistakes[id] || Date.parse(card.updatedAt) > Date.parse(mistakes[id].updatedAt)) {
                mistakes[id] = card;
            }
        }
    };

    // 1. UID-scoped progress cache (always safe to read for this UID)
    try {
        const rawProg = safeStorageGet(`supernova_progress_${uid}`);
        if (rawProg) mergeSolvedObj(JSON.parse(rawProg));
    } catch {
        // Ignore malformed cache
    }

    // 2. UID-scoped mistake notebook cache
    try {
        const rawUserMistakes = safeStorageGet(`supernova_mistake_notebook_${uid}`);
        if (rawUserMistakes) mergeMistakesObj(JSON.parse(rawUserMistakes));
    } catch {
        // Ignore malformed cache
    }

    // 3. UID-scoped streak metadata cache
    let cachedLongest = 0;
    try {
        const rawStreak = safeStorageGet(`supernova_streak_${uid}`);
        if (rawStreak) {
            const parsedStreak = JSON.parse(rawStreak);
            cachedLongest = Number(parsedStreak?.longest) || 0;
        }
    } catch {
        // Ignore malformed cache
    }

    // 4. Shared legacy keys (ONLY if not owned by a different UID on this device)
    if (includeSharedSessionKeys) {
        try {
            const rawSolvedArr = safeStorageGet('solvedProblems');
            if (rawSolvedArr) mergeSolvedObj(JSON.parse(rawSolvedArr));
        } catch {
            // Ignore malformed array
        }

        try {
            for (let i = 0; i < localStorage.length; i++) {
                const key = localStorage.key(i);
                if (key && key.startsWith('solved_') && localStorage.getItem(key) === 'true') {
                    const rawId = key.slice('solved_'.length);
                    mergeSolvedObj([rawId]);
                }
            }
        } catch {
            // Ignore storage scan errors
        }

        try {
            const rawLegacyMistakes = safeStorageGet(LEGACY_MISTAKE_KEY);
            if (rawLegacyMistakes) mergeMistakesObj(JSON.parse(rawLegacyMistakes));
        } catch {
            // Ignore malformed mistakes
        }
    }

    return {
        solved,
        mistakes,
        streak: computeStreakFromSolved(solved, cachedLongest)
    };
}

function writeLocalCacheForUid(uid, progressState) {
    if (!uid) return;
    const solvedEntries = Object.values(progressState.solved || {})
        .sort((a, b) => Date.parse(a.solvedAt) - Date.parse(b.solvedAt));

    // Keep backwards-compatible array format [{ id, date }] in supernova_progress_${uid}
    const compatProgressArr = solvedEntries.map((e) => ({ id: e.id, date: e.solvedAt }));
    safeStorageSet(`supernova_progress_${uid}`, JSON.stringify(compatProgressArr));

    const solvedIds = solvedEntries.map((e) => e.id);
    const solvedSet = new Set(solvedIds);
    safeStorageSet('solvedProblems', JSON.stringify(solvedIds));

    // Sync solved_* keys cleanly (removing any keys unsolved on another device)
    try {
        for (let i = localStorage.length - 1; i >= 0; i--) {
            const key = localStorage.key(i);
            if (key && key.startsWith('solved_')) {
                const norm = normalizeProblemId(key.slice('solved_'.length));
                if (!norm || !solvedSet.has(norm)) {
                    localStorage.removeItem(key);
                }
            }
        }
    } catch {
        // Ignore storage restrictions
    }
    solvedIds.forEach((id) => safeStorageSet(`solved_${id}`, 'true'));

    safeStorageSet(`supernova_streak_${uid}`, JSON.stringify(progressState.streak));

    const mistakeList = Object.values(progressState.mistakes || {})
        .sort((a, b) => Date.parse(b.createdAt) - Date.parse(a.createdAt));
    const mistakeJson = JSON.stringify(mistakeList);
    safeStorageSet(`supernova_mistake_notebook_${uid}`, mistakeJson);
    safeStorageSet(LEGACY_MISTAKE_KEY, mistakeJson);
}

// --- EVENT NOTIFICATION ---
function emitProgressChange() {
    const snapshot = getProgressSnapshot();
    listeners.forEach((cb) => {
        try {
            cb(snapshot);
        } catch (err) {
            console.error('[Progress] Subscriber error:', err);
        }
    });
    if (typeof window !== 'undefined' && typeof window.dispatchEvent === 'function') {
        try {
            window.dispatchEvent(new CustomEvent('progressUpdated', { detail: snapshot }));
            window.dispatchEvent(new Event('userDataLoaded'));
        } catch {
            // Ignore non-browser environments
        }
    }
}

export function subscribeProgress(callback) {
    if (typeof callback !== 'function') return () => {};
    listeners.add(callback);
    return () => listeners.delete(callback);
}

// --- LIFECYCLE: LOGIN SYNC + REAL-TIME LISTENER + LOGOUT ---
export async function initUserProgressSync(user) {
    if (!user || !user.uid) {
        clearSessionProgress();
        return getProgressSnapshot();
    }

    const uid = user.uid;
    const mySeq = ++sessionSeq;

    if (progressUnsub) {
        progressUnsub();
        progressUnsub = null;
    }

    const prevUid = safeStorageGet('supernova_last_uid');
    const ownsSharedLegacyKeys = !prevUid || prevUid === uid;
    if (prevUid && prevUid !== uid) {
        clearActiveSessionCache();
    }

    activeUser = user;
    activeUid = uid;
    authReady = true;
    syncStatus = 'syncing';
    safeStorageSet('supernova_last_uid', uid);

    // 1. Instant local cache hydration for zero-lag first paint
    const localData = readLegacyLocalDataForUid(uid, ownsSharedLegacyKeys);
    state = {
        solved: localData.solved,
        streak: localData.streak,
        mistakes: localData.mistakes,
        migratedAt: '',
        updatedAt: new Date().toISOString()
    };
    writeLocalCacheForUid(uid, state);
    emitProgressChange();

    const db = getDb();
    if (!db) {
        syncStatus = 'local-only';
        emitProgressChange();
        return getProgressSnapshot();
    }

    const progressRef = ref(db, `users/${uid}/progress`);
    const migrationFlagKey = `supernova_rtdb_migrated_${uid}`;
    const alreadyMigrated = safeStorageGet(migrationFlagKey) === '1';

    try {
        const snap = await get(progressRef);
        if (mySeq !== sessionSeq) return getProgressSnapshot();

        const remoteVal = snap.exists() ? snap.val() : null;

        if (!alreadyMigrated) {
            // Automatic one-time union merge between existing localStorage and Firebase RTDB
            const merged = unionMergeProgress(localData, remoteVal || {});
            state = merged;
            writeLocalCacheForUid(uid, state);
            emitProgressChange();

            await update(progressRef, buildRtdbProgressPayload(merged));
            if (mySeq !== sessionSeq) return getProgressSnapshot();

            safeStorageSet(migrationFlagKey, '1');
            syncStatus = 'synced';
            emitProgressChange();
        } else if (remoteVal) {
            const remoteSolved = normalizeSolvedMap(remoteVal.solved);
            const remoteMistakes = normalizeMistakesMap(remoteVal.mistakes);
            const remoteStreak = computeStreakFromSolved(remoteSolved, Number(remoteVal?.streak?.longest) || 0);
            state = {
                solved: remoteSolved,
                streak: remoteStreak,
                mistakes: remoteMistakes,
                migratedAt: remoteVal.migratedAt || '',
                updatedAt: remoteVal.updatedAt || new Date().toISOString()
            };
            writeLocalCacheForUid(uid, state);
            syncStatus = 'synced';
            emitProgressChange();
        } else if (Object.keys(localData.solved).length > 0 || Object.keys(localData.mistakes).length > 0) {
            // Local cache has data while remote node is empty (e.g., rules just enabled or offline write)
            const merged = unionMergeProgress(localData, {});
            state = merged;
            await update(progressRef, buildRtdbProgressPayload(merged));
            if (mySeq !== sessionSeq) return getProgressSnapshot();
            syncStatus = 'synced';
            writeLocalCacheForUid(uid, state);
            emitProgressChange();
        } else {
            syncStatus = 'synced';
            emitProgressChange();
        }
    } catch {
        // Offline or RTDB rules not yet updated in Firebase Console: keep local cache active & retry next login
        if (mySeq !== sessionSeq) return getProgressSnapshot();
        syncStatus = 'local-only';
        emitProgressChange();
    }

    if (mySeq !== sessionSeq) return getProgressSnapshot();

    // 2. Attach real-time cross-device listener (laptop <-> phone)
    progressUnsub = onValue(
        progressRef,
        (snap) => {
            if (mySeq !== sessionSeq || activeUid !== uid) return;
            const remoteVal = snap.exists() ? snap.val() : null;
            if (!remoteVal) {
                // If user has not migrated yet and remote is empty, keep local cache until rules allow write
                if (safeStorageGet(migrationFlagKey) === '1') {
                    state = createEmptyProgressState();
                    writeLocalCacheForUid(uid, state);
                    syncStatus = 'synced';
                    emitProgressChange();
                }
                return;
            }
            const remoteSolved = normalizeSolvedMap(remoteVal.solved);
            const remoteMistakes = normalizeMistakesMap(remoteVal.mistakes);
            const remoteStreak = computeStreakFromSolved(remoteSolved, Number(remoteVal?.streak?.longest) || 0);
            state = {
                solved: remoteSolved,
                streak: remoteStreak,
                mistakes: remoteMistakes,
                migratedAt: remoteVal.migratedAt || state.migratedAt || '',
                updatedAt: remoteVal.updatedAt || new Date().toISOString()
            };
            syncStatus = 'synced';
            writeLocalCacheForUid(uid, state);
            emitProgressChange();
        },
        () => {
            if (mySeq !== sessionSeq) return;
            syncStatus = 'local-only';
        }
    );

    return getProgressSnapshot();
}

export function clearSessionProgress() {
    sessionSeq += 1;
    if (progressUnsub) {
        progressUnsub();
        progressUnsub = null;
    }
    const wasSignedIn = activeUid !== null;
    activeUser = null;
    activeUid = null;
    authReady = true;
    syncStatus = 'idle';
    state = createEmptyProgressState();

    clearActiveSessionCache();
    if (wasSignedIn) {
        safeStorageRemove('supernova_last_uid');
    }
    emitProgressChange();
}

// --- PUBLIC READ API ---
export function isAuthReady() {
    return authReady;
}

export function isAuthenticated() {
    return activeUser !== null && Boolean(activeUid);
}

export function getActiveUser() {
    return activeUser;
}

export function getSyncStatus() {
    return syncStatus;
}

export function getSolvedEntries() {
    return Object.values(state.solved || {})
        .map((e) => ({ id: e.id, date: e.solvedAt, solvedAt: e.solvedAt }))
        .sort((a, b) => Date.parse(b.solvedAt) - Date.parse(a.solvedAt));
}

export function getSolvedIdSet() {
    const set = new Set();
    for (const id of Object.keys(state.solved || {})) {
        set.add(id);
        set.add(id.replace('-', '_'));
    }
    return set;
}

export function isProblemSolved(rawId) {
    if (!isAuthenticated()) return false;
    const id = normalizeProblemId(rawId);
    if (!id) return false;
    return Boolean(state.solved && state.solved[id]);
}

export function getTotalSolvedCount() {
    return Object.keys(state.solved || {}).length;
}

export function getStreakData() {
    return computeStreakFromSolved(state.solved, state.streak?.longest || 0);
}

export function getMistakes() {
    return Object.values(state.mistakes || {})
        .sort((a, b) => Date.parse(b.createdAt) - Date.parse(a.createdAt));
}

export function getProgressSnapshot() {
    const streak = getStreakData();
    return {
        authReady,
        authenticated: isAuthenticated(),
        uid: activeUid,
        user: activeUser,
        syncStatus,
        solved: getSolvedEntries(),
        solvedIds: getSolvedIdSet(),
        solvedCount: getTotalSolvedCount(),
        streak,
        mistakes: getMistakes(),
        guestSamplesViewed: getViewedGuestSamples(),
        guestSampleCount: getGuestSampleCount(),
        guestPlanetariumDrillUsed: hasUsedGuestPlanetariumDrill()
    };
}

// --- PUBLIC WRITE API (SOLVED PROBLEMS) ---
export async function markProblemSolved(rawId) {
    if (!isAuthenticated()) return { ok: false, reason: 'auth_required' };
    const id = normalizeProblemId(rawId);
    if (!id) return { ok: false, reason: 'invalid_id' };
    if (state.solved[id]) {
        return { ok: true, alreadySolved: true, id };
    }

    const nowIso = new Date().toISOString();
    const entry = { id, solvedAt: nowIso };
    state.solved = { ...state.solved, [id]: entry };
    state.streak = computeStreakFromSolved(state.solved, state.streak?.longest || 0);
    state.updatedAt = nowIso;

    writeLocalCacheForUid(activeUid, state);
    emitProgressChange();

    const db = getDb();
    if (db && activeUid) {
        try {
            await update(ref(db, `users/${activeUid}/progress`), {
                [`solved/${id}`]: entry,
                streak: state.streak,
                updatedAt: nowIso
            });
            syncStatus = 'synced';
        } catch {
            syncStatus = 'local-only';
        }
    }

    return { ok: true, solved: true, id };
}

export async function unmarkProblemSolved(rawId) {
    if (!isAuthenticated()) return { ok: false, reason: 'auth_required' };
    const id = normalizeProblemId(rawId);
    if (!id) return { ok: false, reason: 'invalid_id' };
    if (!state.solved[id]) {
        return { ok: true, solved: false, id };
    }

    const nowIso = new Date().toISOString();
    const nextSolved = { ...state.solved };
    delete nextSolved[id];
    state.solved = nextSolved;
    state.streak = computeStreakFromSolved(state.solved, state.streak?.longest || 0);
    state.updatedAt = nowIso;

    writeLocalCacheForUid(activeUid, state);
    emitProgressChange();

    const db = getDb();
    if (db && activeUid) {
        try {
            await update(ref(db, `users/${activeUid}/progress`), {
                [`solved/${id}`]: null,
                streak: state.streak,
                updatedAt: nowIso
            });
            syncStatus = 'synced';
        } catch {
            syncStatus = 'local-only';
        }
    }

    return { ok: true, solved: false, id };
}

export async function toggleProblemSolved(rawId) {
    if (!isAuthenticated()) return { ok: false, reason: 'auth_required' };
    if (isProblemSolved(rawId)) {
        return unmarkProblemSolved(rawId);
    }
    return markProblemSolved(rawId);
}

// --- PUBLIC WRITE API (MISTAKE NOTEBOOK CARDS) ---
export async function addMistakeCard(cardInput) {
    if (!isAuthenticated()) return { ok: false, reason: 'auth_required' };
    const nowIso = new Date().toISOString();
    const card = sanitizeMistakeCard({
        id: `m_${Date.now()}_${Math.random().toString(36).slice(2, 6)}`,
        title: cardInput?.title,
        module: cardInput?.module,
        category: cardInput?.category,
        stage: '1d Review',
        flaw: cardInput?.flaw,
        fix: cardInput?.fix,
        createdAt: nowIso,
        updatedAt: nowIso
    }, nowIso);

    if (!card) return { ok: false, reason: 'validation_failed' };

    state.mistakes = { ...state.mistakes, [card.id]: card };
    state.updatedAt = nowIso;

    writeLocalCacheForUid(activeUid, state);
    emitProgressChange();

    const db = getDb();
    if (db && activeUid) {
        try {
            await update(ref(db, `users/${activeUid}/progress`), {
                [`mistakes/${card.id}`]: card,
                updatedAt: nowIso
            });
            syncStatus = 'synced';
        } catch {
            syncStatus = 'local-only';
        }
    }

    return { ok: true, card };
}

export async function updateMistakeStage(cardId, nextStage) {
    if (!isAuthenticated()) return { ok: false, reason: 'auth_required' };
    if (!VALID_MISTAKE_STAGES.has(nextStage)) return { ok: false, reason: 'invalid_stage' };
    const existing = state.mistakes?.[cardId];
    if (!existing) return { ok: false, reason: 'not_found' };

    const nowIso = new Date().toISOString();
    const updatedCard = {
        ...existing,
        stage: nextStage,
        updatedAt: nowIso
    };

    state.mistakes = { ...state.mistakes, [cardId]: updatedCard };
    state.updatedAt = nowIso;

    writeLocalCacheForUid(activeUid, state);
    emitProgressChange();

    const db = getDb();
    if (db && activeUid) {
        try {
            await update(ref(db, `users/${activeUid}/progress`), {
                [`mistakes/${cardId}`]: updatedCard,
                updatedAt: nowIso
            });
            syncStatus = 'synced';
        } catch {
            syncStatus = 'local-only';
        }
    }

    return { ok: true, card: updatedCard };
}

export async function advanceMistakeStage(cardId) {
    if (!isAuthenticated()) return { ok: false, reason: 'auth_required' };
    const existing = state.mistakes?.[cardId];
    if (!existing) return { ok: false, reason: 'not_found' };
    const idx = MISTAKE_STAGES.indexOf(existing.stage);
    const nextIdx = Math.min(MISTAKE_STAGES.length - 1, Math.max(0, idx) + 1);
    return updateMistakeStage(cardId, MISTAKE_STAGES[nextIdx]);
}

export async function resetMistakeStage(cardId) {
    return updateMistakeStage(cardId, '1d Review');
}

export async function deleteMistakeCard(cardId) {
    if (!isAuthenticated()) return { ok: false, reason: 'auth_required' };
    if (!state.mistakes?.[cardId]) return { ok: false, reason: 'not_found' };

    const nowIso = new Date().toISOString();
    const nextMistakes = { ...state.mistakes };
    delete nextMistakes[cardId];
    state.mistakes = nextMistakes;
    state.updatedAt = nowIso;

    writeLocalCacheForUid(activeUid, state);
    emitProgressChange();

    const db = getDb();
    if (db && activeUid) {
        try {
            await update(ref(db, `users/${activeUid}/progress`), {
                [`mistakes/${cardId}`]: null,
                updatedAt: nowIso
            });
            syncStatus = 'synced';
        } catch {
            syncStatus = 'local-only';
        }
    }

    return { ok: true, id: cardId };
}

// --- ANTI-ABUSE GUEST PREVIEW HELPERS ---
export function isGuestSampleProblem(rawId) {
    const id = normalizeProblemId(rawId);
    return GUEST_SAMPLE_ID_SET.has(id);
}

export function getGuestSampleForModule(moduleCode) {
    return GUEST_SAMPLE_PROBLEMS.find((s) => s.moduleCode === moduleCode) || null;
}

export function getViewedGuestSamples() {
    try {
        const raw = safeStorageGet(GUEST_SAMPLES_STORAGE_KEY);
        if (!raw) return [];
        const parsed = JSON.parse(raw);
        if (!Array.isArray(parsed)) return [];
        const unique = [];
        for (const id of parsed) {
            const norm = normalizeProblemId(id);
            if (norm && GUEST_SAMPLE_ID_SET.has(norm) && !unique.includes(norm)) {
                unique.push(norm);
            }
        }
        return unique;
    } catch {
        return [];
    }
}

export function getGuestSampleCount() {
    return getViewedGuestSamples().length;
}

export function hasReachedGuestProblemLimit() {
    return getGuestSampleCount() >= GUEST_SAMPLE_LIMIT;
}

export function recordGuestSampleView(rawId) {
    if (isAuthenticated()) return getViewedGuestSamples();
    const id = normalizeProblemId(rawId);
    if (!id || !GUEST_SAMPLE_ID_SET.has(id)) return getViewedGuestSamples();

    const viewed = getViewedGuestSamples();
    if (!viewed.includes(id)) {
        viewed.push(id);
        safeStorageSet(GUEST_SAMPLES_STORAGE_KEY, JSON.stringify(viewed));
        emitProgressChange();
    }
    return viewed;
}

export function hasUsedGuestPlanetariumDrill() {
    return safeStorageGet(GUEST_PLANETARIUM_DRILL_KEY) === '1';
}

export function markGuestPlanetariumDrillUsed() {
    if (isAuthenticated()) return;
    safeStorageSet(GUEST_PLANETARIUM_DRILL_KEY, '1');
    emitProgressChange();
}
