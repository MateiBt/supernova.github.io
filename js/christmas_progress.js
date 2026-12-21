// js/christmas_progress.js
// Shared guest-safe + Firebase RTDB cloud-synced persistence and SVG medallion renderer
// for the "12 Nights of Astrophysics" (Winter Solstice 2026) achievement badges.
// Routes all cloud persistence cleanly through existing js/progress.js (zero inline Firebase config).

import {
    CHRISTMAS_2026_NIGHTS,
    getWinterBadgeTier
} from './data/christmas_2026.js';
import {
    isAuthenticated,
    getSolvedIdSet,
    markProblemSolved,
    subscribeProgress
} from './progress.js';

export const CHRISTMAS_LOCAL_KEY = 'sng_christmas_2026_solved';
const VALID_NIGHT_ID_SET = new Set(CHRISTMAS_2026_NIGHTS.map((n) => n.id));

let cloudSyncInFlight = false;

function readLocalSolvedMap() {
    try {
        const raw = localStorage.getItem(CHRISTMAS_LOCAL_KEY);
        if (!raw) return {};
        const parsed = JSON.parse(raw);
        if (!parsed || typeof parsed !== 'object') return {};
        const clean = {};
        for (const [id, val] of Object.entries(parsed)) {
            if (!VALID_NIGHT_ID_SET.has(id)) continue;
            if (typeof val === 'string') {
                clean[id] = { solvedAt: val };
            } else if (val && typeof val === 'object') {
                clean[id] = { solvedAt: val.solvedAt || new Date().toISOString() };
            } else if (val === true) {
                clean[id] = { solvedAt: new Date().toISOString() };
            }
        }
        return clean;
    } catch {
        return {};
    }
}

function writeLocalSolvedMap(map) {
    try {
        localStorage.setItem(CHRISTMAS_LOCAL_KEY, JSON.stringify(map));
    } catch {
        // Ignore private browsing / storage quota errors
    }
}

export function getChristmasSolvedSet() {
    const merged = new Set(Object.keys(readLocalSolvedMap()));
    if (isAuthenticated()) {
        const cloudSet = getSolvedIdSet();
        for (const id of VALID_NIGHT_ID_SET) {
            if (cloudSet.has(id)) {
                merged.add(id);
            }
        }
    }
    return merged;
}

export function getChristmasBadgeStatus() {
    const solvedSet = getChristmasSolvedSet();
    const tierInfo = getWinterBadgeTier(solvedSet.size);
    return {
        solvedSet,
        solvedCount: solvedSet.size,
        totalNights: CHRISTMAS_2026_NIGHTS.length,
        earned: tierInfo.earned,
        nextTier: tierInfo.nextTier
    };
}

export async function markChristmasNightSolved(nightId) {
    if (!VALID_NIGHT_ID_SET.has(nightId)) {
        return { ok: false, reason: 'invalid_night_id' };
    }

    const nowIso = new Date().toISOString();
    const localMap = readLocalSolvedMap();
    const alreadyLocal = Boolean(localMap[nightId]);
    if (!alreadyLocal) {
        localMap[nightId] = { solvedAt: nowIso };
        writeLocalSolvedMap(localMap);
    }

    let cloudSynced = false;
    if (isAuthenticated()) {
        const res = await markProblemSolved(nightId);
        cloudSynced = Boolean(res && res.ok);
    }

    return {
        ok: true,
        alreadySolved: alreadyLocal,
        cloudSynced,
        status: getChristmasBadgeStatus()
    };
}

/**
 * Syncs guest localStorage solves up to Firebase RTDB when a user signs in,
 * and mirrors any cloud-solved nights back into local cache for instant hydration.
 */
export async function reconcileChristmasProgressWithCloud() {
    if (!isAuthenticated() || cloudSyncInFlight) return getChristmasBadgeStatus();
    cloudSyncInFlight = true;
    try {
        const localMap = readLocalSolvedMap();
        const cloudSet = getSolvedIdSet();
        let localChanged = false;

        // Pull cloud solves down into local map
        for (const id of VALID_NIGHT_ID_SET) {
            if (cloudSet.has(id) && !localMap[id]) {
                localMap[id] = { solvedAt: new Date().toISOString() };
                localChanged = true;
            }
        }
        if (localChanged) {
            writeLocalSolvedMap(localMap);
        }

        // Push local guest solves up to Firebase RTDB via js/progress.js
        for (const id of Object.keys(localMap)) {
            if (!cloudSet.has(id)) {
                await markProblemSolved(id);
            }
        }
    } finally {
        cloudSyncInFlight = false;
    }
    return getChristmasBadgeStatus();
}

export function subscribeChristmasProgress(callback) {
    if (typeof callback !== 'function') return () => {};
    return subscribeProgress(() => {
        if (isAuthenticated()) {
            reconcileChristmasProgressWithCloud().then((status) => callback(status));
        } else {
            callback(getChristmasBadgeStatus());
        }
    });
}

/**
 * Renders a crisp dark-observatory SVG crest for the Winter Solstice 2026 badge tier.
 */
export function renderWinterBadgeSvg(tierKey, size = 64) {
    const palette = {
        gold: {
            stroke: '#FFCF5C',
            accent: '#35E6FF',
            fill: 'rgba(255, 207, 92, 0.14)',
            core: '#FFCF5C'
        },
        silver: {
            stroke: '#CFE8FF',
            accent: '#35E6FF',
            fill: 'rgba(127, 232, 255, 0.12)',
            core: '#7FE8FF'
        },
        bronze: {
            stroke: '#E0A978',
            accent: '#FFCF5C',
            fill: 'rgba(224, 169, 120, 0.12)',
            core: '#E0A978'
        },
        locked: {
            stroke: 'rgba(255, 255, 255, 0.22)',
            accent: '#8A94A6',
            fill: 'rgba(255, 255, 255, 0.04)',
            core: '#5E6778'
        }
    };
    const p = palette[tierKey] || palette.locked;

    let emblem = '';
    if (tierKey === 'gold') {
        // Supernova Solstice: 8-point observatory starburst + astrolabe ring
        emblem = `
            <circle cx="40" cy="40" r="24" fill="none" stroke="${p.accent}" stroke-width="1" stroke-dasharray="3 3" opacity="0.7"/>
            <path d="M40 12 L44.2 33.8 L66 40 L44.2 46.2 L40 68 L35.8 46.2 L14 40 L35.8 33.8 Z" fill="${p.core}" opacity="0.92"/>
            <path d="M22 22 L37 37 M58 22 L43 37 M58 58 L43 43 M22 58 L37 43" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round"/>
            <circle cx="40" cy="40" r="5" fill="#0A0A0C" stroke="#FFFFFF" stroke-width="1.5"/>
        `;
    } else if (tierKey === 'silver') {
        // Orion: Precision belt & hourglass constellation astrolabe
        emblem = `
            <polygon points="26,22 52,25 47,57 24,54" fill="none" stroke="${p.stroke}" stroke-width="1.3" opacity="0.65"/>
            <line x1="26" y1="22" x2="36" y2="40" stroke="${p.stroke}" stroke-width="1.1" opacity="0.5"/>
            <line x1="52" y1="25" x2="44" y2="39" stroke="${p.stroke}" stroke-width="1.1" opacity="0.5"/>
            <line x1="34" y1="41" x2="46" y2="38" stroke="${p.accent}" stroke-width="1.8"/>
            <circle cx="26" cy="22" r="3.2" fill="#FFCF5C"/>
            <circle cx="52" cy="25" r="2.6" fill="#CFE8FF"/>
            <circle cx="34" cy="41" r="2.6" fill="#FFFFFF"/>
            <circle cx="40" cy="39.5" r="2.6" fill="#FFFFFF"/>
            <circle cx="46" cy="38" r="2.6" fill="#FFFFFF"/>
            <circle cx="24" cy="54" r="2.6" fill="#CFE8FF"/>
            <circle cx="47" cy="57" r="3.4" fill="#35E6FF"/>
        `;
    } else {
        // Bronze Snowflake / Locked crystal geometry
        emblem = `
            <g stroke="${p.core}" stroke-width="2" stroke-linecap="round">
                <line x1="40" y1="18" x2="40" y2="62"/>
                <line x1="21" y1="29" x2="59" y2="51"/>
                <line x1="59" y1="29" x2="21" y2="51"/>
                <path d="M36 23 L40 27 L44 23 M36 57 L40 53 L44 57" fill="none" stroke-width="1.4"/>
            </g>
            <circle cx="40" cy="40" r="4.5" fill="#0A0A0C" stroke="${p.stroke}" stroke-width="1.6"/>
        `;
    }

    return `<svg viewBox="0 0 80 80" width="${size}" height="${size}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
        <polygon points="40,4 71,22 71,58 40,76 9,58 9,22" fill="${p.fill}" stroke="${p.stroke}" stroke-width="2"/>
        <polygon points="40,9 66,24 66,56 40,71 14,56 14,24" fill="none" stroke="${p.stroke}" stroke-width="0.8" opacity="0.4"/>
        ${emblem}
    </svg>`;
}
