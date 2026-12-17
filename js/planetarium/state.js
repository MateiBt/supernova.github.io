// js/planetarium/state.js
// Centralized Observatory & Training session state store, Firebase RTDB handle,
// and persisted observer site coordinates.

import { app } from '../auth.js';
import { getDatabase } from 'https://www.gstatic.com/firebasejs/10.8.0/firebase-database.js';

export const db = getDatabase(app);

function loadSavedObserver() {
    try {
        const raw = localStorage.getItem('planetarium_observer_site');
        if (raw) {
            const parsed = JSON.parse(raw);
            if (typeof parsed.lat === 'number' && typeof parsed.lon === 'number') {
                return {
                    lat: Math.max(-90, Math.min(90, parsed.lat)),
                    lon: Math.max(-180, Math.min(180, parsed.lon)),
                    label: parsed.label || 'Custom Site'
                };
            }
        }
    } catch {
        // Ignore storage restrictions
    }
    return { lat: 44.43, lon: 26.10, label: 'Bucharest Observatory' };
}

export function saveObserverSite(lat, lon, label) {
    State.observer.lat = lat;
    State.observer.lon = lon;
    State.observer.label = label || 'Custom Site';
    try {
        localStorage.setItem('planetarium_observer_site', JSON.stringify(State.observer));
    } catch {
        // Ignore storage restrictions
    }
}

export const CHALLENGE_SEED_TARGET_COUNT = 10;

export const OPTICAL_MODES = {
    naked: {
        id: 'naked',
        label: 'Naked Eye',
        shortLabel: 'Naked Eye',
        defaultFov: 58,
        minFov: 8,
        maxFov: 85,
        scaleX: 1,
        scaleY: 1,
        hasMask: false,
        hasCrosshair: false,
        transformTag: 'UPRIGHT',
        specLabel: 'Wide FOV · Upright'
    },
    finder: {
        id: 'finder',
        label: '8×50 Finder Scope',
        shortLabel: '8×50 Finder',
        defaultFov: 5.0,
        minFov: 2.5,
        maxFov: 8.5,
        scaleX: 1,
        scaleY: 1,
        hasMask: true,
        hasCrosshair: true,
        transformTag: 'UPRIGHT · RETICLE',
        specLabel: '~5.0° Circle · Crosshair Reticle'
    },
    newtonian: {
        id: 'newtonian',
        label: 'Newtonian Reflector',
        shortLabel: 'Newtonian 180°',
        defaultFov: 1.2,
        minFov: 0.5,
        maxFov: 3.0,
        scaleX: -1,
        scaleY: -1,
        hasMask: true,
        hasCrosshair: false,
        transformTag: '180° ROTATED',
        specLabel: '~1.2° FOV · 180° Rotated'
    },
    refractor: {
        id: 'refractor',
        label: 'Refractor + Star Diagonal',
        shortLabel: 'Refractor Mirror',
        defaultFov: 1.2,
        minFov: 0.5,
        maxFov: 3.0,
        scaleX: -1,
        scaleY: 1,
        hasMask: true,
        hasCrosshair: false,
        transformTag: 'H-MIRRORED',
        specLabel: '~1.2° FOV · Horizontally Mirrored'
    }
};

export const State = {
    // Auth & ELO (Firebase path: users/${uid}/elo)
    currentUser: null,
    myElo: { name: 1200, type: 1200, mag: 1200, position: 1200 },
    myClientId: 'obs_' + Math.random().toString(36).slice(2, 11),

    // Catalog & Engine references
    catalog: null,
    engine: null,

    // Observatory overlays & site
    observer: loadSavedObserver(),
    overlays: {
        equatorialGrid: false,
        altAzGrid: false,
        eclipticPlane: true,
        constellationLines: true,
        constellationBoundaries: false,
        starLabels: true,
        dsoMarkers: true,
        magLimit: 6.5
    },
    savedOverlaysBeforeDrill: null,

    // O2 Optical View Mode & Mount Drag preference
    optics: {
        mode: 'naked',        // 'naked' | 'finder' | 'newtonian' | 'refractor'
        realMountDrag: false  // false = intuitive screen drag, true = uncompensated physical mount drag
    },

    // Target Telemetry & Angular Separation selection
    selectedObject: null,
    previousObject: null,
    referencePinned: false,

    // Active Drill / Practice / 1v1 Arena Session
    sessionKind: 'roam', // 'roam' | 'drill' | 'practice' | 'arena'
    isSessionActive: false,
    isGuestDrill: false,
    guestDrillTargetsDone: 0,

    // Drill configuration (Singleplayer Blind-Map)
    drillConfig: {
        target: 'stars', // 'stars' | 'dso'
        mode: 'name',    // 'name' | 'position' | 'type' | 'mag'
        diff: 'medium',  // 'easy' | 'medium' | 'hard' | 'extreme'
        time: '5'        // '10targets' | '2' | '5' | '10' | 'unlimited'
    },

    // Deterministic 10-target Challenge Seed runtime
    drillSeed: {
        code: '',
        loadedFromUrl: false,
        isActiveRun: false,
        activeQueue: [],
        currentIndex: 0,
        elapsedMs: 0,
        lastTickMs: 0
    },

    // Isolated Constellation Practice
    practiceConstellation: null, // e.g. 'Ori'
    practiceQueue: [],
    practiceIndex: 0,
    practiceElapsedMs: 0,
    practiceLastTickMs: 0,

    // 1v1 Arena configuration
    arenaConfig: {
        opponentType: 'bot', // 'online-ranked' | 'bot' | 'local'
        skillMode: 'name',   // 'name' | 'position' | 'type' | 'mag'
        botAccuracy: 0.70,
        maxRounds: 10
    },
    arenaIsOnline: false,
    arenaRole: null,         // 'host' | 'guest'
    arenaRoomCode: null,
    arenaPlayers: {},
    arenaOrder: [],
    arenaTurnIndex: 0,
    arenaRound: 1,
    arenaIsMyTurn: true,
    arenaTurnSeconds: 15,

    // Active round runtime
    currentTarget: null,
    pendingPositionPick: null,
    score: 0,
    mistakes: 0,
    streak: 0,
    totalLettersGuessed: 0,
    totalPlayTimeSec: 0,
    remainingSec: 300,
    targetStartMs: 0,
    performanceHistory: [],
    isTimerPaused: false,

    // Timers & Firebase listeners
    sessionTimerId: null,
    turnTimerId: null,
    roundTimeoutIds: [],
    lobbyUnsub: null,
    stateUnsub: null,
    actionUnsub: null,
    playersUnsub: null
};

export function getDisplayName() {
    if (!State.currentUser) return 'Observer';
    const raw = State.currentUser.displayName
        || (State.currentUser.email ? State.currentUser.email.split('@')[0] : 'Observer');
    const clean = String(raw).trim().slice(0, 64);
    return clean || 'Observer';
}

export function getOnlinePlayerId() {
    return State.currentUser ? State.currentUser.uid : null;
}
