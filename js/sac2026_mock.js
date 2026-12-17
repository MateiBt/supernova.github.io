// js/sac2026_mock.js
// Interactive exam engine for sac2026-mock.html (SAC 2026 Full Past Exam Mock).
// Supports Timed Mode (auth-gated via js/auth.js, countdown, auto-submit, local resume)
// and Practice Mode (instant check + worked MathJax derivations), plus post-submission
// topic accuracy breakdowns and collapsible derivations.

import { onAuthStateChanged } from 'https://www.gstatic.com/firebasejs/10.8.0/firebase-auth.js';
import { auth, openAuthModal } from './auth.js';
import { isAuthenticated, getActiveUser, subscribeProgress } from './progress.js';
import { MODULE_BY_CODE } from './data/modules.js';
import { SAC2026_ROUNDS, loadRound } from './data/sac2026/index.js';
import { OPTION_LETTERS } from './data/sac2026/schema.js';

const STORAGE_ACTIVE_PREFIX = 'sac2026_mock_active_v1_';
const STORAGE_HISTORY_PREFIX = 'sac2026_mock_history_v1_';

const DIFF_LABELS = {
    easy: { label: 'Easy', color: 'var(--accent-green)', pillClass: 'pill-green' },
    medium: { label: 'Medium', color: 'var(--accent-gold)', pillClass: 'pill-gold' },
    hard: { label: 'Hard', color: 'var(--accent-rose)', pillClass: 'pill-rose' }
};

// --- DOM REFERENCES ---
const dom = {
    main: document.getElementById('sac-main'),
    viewLobby: document.getElementById('view-lobby'),
    viewExam: document.getElementById('view-exam'),
    viewResults: document.getElementById('view-results'),

    // Lobby
    resumeBanner: document.getElementById('resume-banner'),
    resumeText: document.getElementById('resume-text'),
    btnResume: document.getElementById('btn-resume'),
    btnDiscard: document.getElementById('btn-discard'),
    modeButtons: Array.from(document.querySelectorAll('.mode-btn[data-mode]')),
    modeDesc: document.getElementById('mode-desc'),
    authNote: document.getElementById('auth-note'),
    btnAuthSignin: document.getElementById('btn-auth-signin'),
    roundGrid: document.getElementById('round-grid'),

    // Exam
    examEyebrow: document.getElementById('exam-eyebrow'),
    examTitle: document.getElementById('exam-title'),
    examTimer: document.getElementById('exam-timer'),
    timerText: document.getElementById('timer-text'),
    practiceScore: document.getElementById('practice-score'),
    btnConstants: document.getElementById('btn-constants'),
    btnNavToggle: document.getElementById('btn-nav-toggle'),
    btnSubmit: document.getElementById('btn-submit'),
    btnSubmitLabel: document.getElementById('btn-submit-label'),
    questionCard: document.getElementById('question-card'),
    qNumber: document.getElementById('q-number'),
    qModule: document.getElementById('q-module'),
    qDifficulty: document.getElementById('q-difficulty'),
    qPart: document.getElementById('q-part'),
    btnFlag: document.getElementById('btn-flag'),
    flagLabel: document.getElementById('flag-label'),
    qLore: document.getElementById('q-lore'),
    qStatement: document.getElementById('q-statement'),
    qOptions: document.getElementById('q-options'),
    qPracticeFeedback: document.getElementById('q-practice-feedback'),
    btnPrev: document.getElementById('btn-prev'),
    qProgress: document.getElementById('q-progress'),
    btnNext: document.getElementById('btn-next'),
    navigator: document.getElementById('navigator'),
    btnNavClose: document.getElementById('btn-nav-close'),
    navSummary: document.getElementById('nav-summary'),
    navGrid: document.getElementById('nav-grid'),
    navLegend: document.getElementById('nav-legend'),

    // Results
    resultsTitle: document.getElementById('results-title'),
    resultsSub: document.getElementById('results-sub'),
    btnRetake: document.getElementById('btn-retake'),
    btnLobby: document.getElementById('btn-lobby'),
    scoreGrid: document.getElementById('score-grid'),
    topicBars: document.getElementById('topic-bars'),
    difficultyBars: document.getElementById('difficulty-bars'),
    weakTopics: document.getElementById('weak-topics'),
    filterChips: Array.from(document.querySelectorAll('.filter-chip[data-filter]')),
    reviewList: document.getElementById('review-list'),

    // Modals
    submitModal: document.getElementById('submit-modal'),
    submitSummary: document.getElementById('submit-summary'),
    submitUnanswered: document.getElementById('submit-unanswered'),
    submitFlagged: document.getElementById('submit-flagged'),
    btnConfirmSubmit: document.getElementById('btn-confirm-submit'),
    constantsModal: document.getElementById('constants-modal'),
    constantsTitle: document.getElementById('constants-title'),
    constantsBody: document.getElementById('constants-body')
};

// --- APPLICATION STATE ---
let currentUser = null;
let selectedMode = 'timed';
const loadedRounds = new Map(); // roundNum -> { meta, constants, variants, errors }
const selectedVariants = { 1: 'A', 2: 'main', 3: 'main' };

let activeAttempt = null;
let activeBundle = null; // { meta, constants, questions }
let lastResult = null;
let reviewFilter = 'all';
let timerInterval = null;
let warned10m = false;
let warned1m = false;
let toastTimer = null;

// --- UTILITIES ---
function escapeHtml(str) {
    return String(str ?? '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
}

function isSignedIn() {
    return Boolean(currentUser || isAuthenticated() || getActiveUser());
}

function getUserStorageKey() {
    const u = currentUser || getActiveUser();
    return u && u.uid ? u.uid : 'guest';
}

function safeReadJson(key, fallback = null) {
    try {
        const raw = localStorage.getItem(key);
        return raw ? JSON.parse(raw) : fallback;
    } catch {
        return fallback;
    }
}

function safeWriteJson(key, value) {
    try {
        localStorage.setItem(key, JSON.stringify(value));
    } catch {
        // Ignore storage quota / private-mode restrictions
    }
}

function safeRemove(key) {
    try {
        localStorage.removeItem(key);
    } catch {
        // Ignore
    }
}

function formatClock(totalSeconds) {
    const s = Math.max(0, Math.floor(totalSeconds));
    const hrs = Math.floor(s / 3600);
    const mins = Math.floor((s % 3600) / 60);
    const secs = s % 60;
    const pad = (n) => String(n).padStart(2, '0');
    return hrs > 0 ? `${hrs}:${pad(mins)}:${pad(secs)}` : `${pad(mins)}:${pad(secs)}`;
}

function formatDurationHuman(totalSeconds) {
    const s = Math.max(0, Math.round(totalSeconds));
    const mins = Math.floor(s / 60);
    const secs = s % 60;
    if (mins === 0) return `${secs}s`;
    return `${mins}m ${String(secs).padStart(2, '0')}s`;
}

function showToast(msg) {
    let el = document.getElementById('sac-toast');
    if (!el) {
        el = document.createElement('div');
        el.id = 'sac-toast';
        el.className = 'sac-toast';
        el.setAttribute('role', 'status');
        el.setAttribute('aria-live', 'polite');
        document.body.appendChild(el);
    }
    el.textContent = msg;
    el.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { el.hidden = true; }, 3400);
}

async function typesetMath(nodes) {
    const list = (Array.isArray(nodes) ? nodes : [nodes]).filter(Boolean);
    if (!list.length) return;
    const run = async () => {
        if (!window.MathJax || typeof window.MathJax.typesetPromise !== 'function') return;
        if (window.MathJax.startup && window.MathJax.startup.promise) {
            try { await window.MathJax.startup.promise; } catch { /* ignore */ }
        }
        try {
            if (typeof window.MathJax.typesetClear === 'function') {
                window.MathJax.typesetClear(list);
            }
            await window.MathJax.typesetPromise(list);
        } catch (err) {
            console.warn('[SAC2026 Mock] MathJax typeset warning:', err);
        }
    };

    if (window.MathJax && typeof window.MathJax.typesetPromise === 'function') {
        await run();
    } else {
        const script = document.getElementById('MathJax-script');
        if (script) {
            script.addEventListener('load', () => { run(); }, { once: true });
        }
    }
}

function openTimedAuthModal() {
    openAuthModal({
        mode: 'login',
        title: 'Sign In for Timed SAC 2026 Mocks',
        reason: 'Full timed SAC 2026 mock exams require a free Supernova account so your timer and answers are saved safely across refreshes. Switch to Practice Mode if you want to explore without signing in.'
    });
}

function showView(name) {
    dom.viewLobby.hidden = name !== 'lobby';
    dom.viewExam.hidden = name !== 'exam';
    dom.viewResults.hidden = name !== 'results';
    if (dom.main) dom.main.scrollTop = 0;
}

function setNavSheetOpen(open) {
    dom.navigator.classList.toggle('sheet-open', open);
    dom.btnNavToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
}

// --- DATA LOADING ---
async function ensureRoundLoaded(roundNum) {
    if (loadedRounds.has(roundNum)) return loadedRounds.get(roundNum);
    const data = await loadRound(roundNum);
    if (data.errors.length > 0) {
        console.warn(`[SAC2026 Mock] Bank validation warnings for Round ${roundNum}:`, data.errors);
    }
    loadedRounds.set(roundNum, data);
    return data;
}

// --- PERSISTENCE ---
function saveActiveAttempt() {
    if (!activeAttempt) return;
    safeWriteJson(STORAGE_ACTIVE_PREFIX + getUserStorageKey(), activeAttempt);
}

function loadActiveAttempt() {
    return safeReadJson(STORAGE_ACTIVE_PREFIX + getUserStorageKey(), null);
}

function clearActiveAttempt() {
    safeRemove(STORAGE_ACTIVE_PREFIX + getUserStorageKey());
}

function readHistory() {
    return safeReadJson(STORAGE_HISTORY_PREFIX + getUserStorageKey(), {});
}

function recordHistory(result) {
    const key = `r${result.round}_${result.variant}`;
    const hist = readHistory();
    const prev = hist[key] || { bestScore: -1, attempts: 0 };
    hist[key] = {
        lastScore: result.correct,
        total: result.total,
        bestScore: Math.max(prev.bestScore, result.correct),
        attempts: prev.attempts + 1,
        lastMode: result.mode,
        lastAt: new Date().toISOString()
    };
    safeWriteJson(STORAGE_HISTORY_PREFIX + getUserStorageKey(), hist);
}

// --- LOBBY RENDERING ---
function renderModeControls() {
    dom.modeButtons.forEach((btn) => {
        btn.setAttribute('aria-pressed', btn.dataset.mode === selectedMode ? 'true' : 'false');
    });

    if (selectedMode === 'timed') {
        dom.modeDesc.innerHTML = '<strong>Timed Mode</strong> mirrors the live SAC 2026 exam: countdown clock, question navigator, flag-for-review, official constants sheet, and automatic submission when time expires. Answers and worked MathJax derivations unlock after you submit.';
    } else {
        dom.modeDesc.innerHTML = '<strong>Practice Mode</strong> lets you study at your own pace with instant answer checking and worked MathJax derivations after every question. Click <em>Finish &amp; Breakdown</em> whenever you want to inspect your topic accuracy.';
    }

    const signedIn = isSignedIn();
    dom.authNote.hidden = !(selectedMode === 'timed' && !signedIn);
}

function renderResumeBanner() {
    const saved = loadActiveAttempt();
    if (!saved || !saved.round) {
        dom.resumeBanner.hidden = true;
        return;
    }
    // Timed attempt cannot be resumed while signed out
    if (saved.mode === 'timed' && !isSignedIn()) {
        dom.resumeBanner.hidden = true;
        return;
    }
    const roundSummary = SAC2026_ROUNDS.find((r) => r.round === saved.round);
    const title = roundSummary ? `Round ${saved.round}: ${roundSummary.title}` : `Round ${saved.round}`;
    const answered = Object.keys(saved.answers || {}).length;
    const total = roundSummary ? roundSummary.questionCount : '?';
    let extra = `${answered}/${total} answered`;
    if (saved.mode === 'timed' && saved.deadlineMs) {
        const leftSec = Math.max(0, Math.floor((saved.deadlineMs - Date.now()) / 1000));
        extra += leftSec > 0 ? ` · ${formatClock(leftSec)} left` : ' · Time expired (ready to grade)';
    }
    dom.resumeText.innerHTML = `<i class="fa-solid fa-hourglass-half" style="color:var(--accent-blue);"></i> Unfinished <strong>${escapeHtml(saved.mode === 'timed' ? 'Timed' : 'Practice')}</strong> attempt — <strong>${escapeHtml(title)}</strong> (${escapeHtml(extra)}).`;
    dom.resumeBanner.hidden = false;
}

function buildLobbyCardHtml(meta, history) {
    const isFinal = meta.round === 3;
    const badgeClass = meta.round === 3 ? 'pill-gold' : (meta.round === 2 ? 'pill-purple' : 'pill-green');
    const badgeText = meta.round === 3 ? 'Grand Final · 45.0 pt Scale' : (meta.round === 2 ? 'Administered as Official Mock' : 'Official Qualifier');
    const variantKeys = Object.keys(meta.variantLabels || {});
    const chosenVariant = selectedVariants[meta.round] || meta.defaultVariant;

    let variantPickerHtml = '';
    if (variantKeys.length > 1) {
        const opts = variantKeys.map((vk) => `<option value="${escapeHtml(vk)}"${vk === chosenVariant ? ' selected' : ''}>${escapeHtml(meta.variantLabels[vk])} (${meta.questionCount} MCQs)</option>`).join('');
        variantPickerHtml = `
            <label style="display:flex; flex-direction:column; gap:5px;">
                <span class="eyebrow">Paper Window</span>
                <select class="variant-select" data-variant-round="${meta.round}">${opts}</select>
            </label>
        `;
    }

    const histEntry = history[`r${meta.round}_${chosenVariant}`];
    const histLine = histEntry
        ? `Best: ${histEntry.bestScore}/${histEntry.total} (${Math.round((histEntry.bestScore / histEntry.total) * 100)}%) · ${histEntry.attempts} ${histEntry.attempts === 1 ? 'attempt' : 'attempts'}`
        : '';

    const needsAuth = selectedMode === 'timed' && !isSignedIn();
    const btnClass = isFinal ? 'btn btn-gold' : 'btn btn-primary';
    const btnIcon = needsAuth ? 'fa-lock' : 'fa-play';
    const btnLabel = needsAuth
        ? 'Sign In for Timed Mock'
        : (selectedMode === 'timed' ? `Start Timed Round ${meta.round}` : `Practice Round ${meta.round}`);

    return `
        <article class="round-card${isFinal ? ' is-final' : ''}" data-round-card="${meta.round}">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
                <span class="eyebrow">${escapeHtml(meta.phaseLabel)}</span>
                <span class="pill ${badgeClass}">${escapeHtml(badgeText)}</span>
            </div>
            <h3>${escapeHtml(meta.title)}</h3>
            <div class="round-stats">
                <div class="round-stat"><b>${meta.questionCount}</b><span>MCQs</span></div>
                <div class="round-stat"><b>${meta.durationMin}m</b><span>Duration</span></div>
                <div class="round-stat"><b>${escapeHtml(meta.dateUTC.slice(5))}</b><span>2026</span></div>
            </div>
            <p class="round-note">${escapeHtml(meta.note)}</p>
            ${variantPickerHtml}
            <div class="round-last">${escapeHtml(histLine)}</div>
            <button type="button" class="${btnClass}" data-start-round="${meta.round}" style="width:100%;">
                <i class="fa-solid ${btnIcon}"></i> ${escapeHtml(btnLabel)}
            </button>
        </article>
    `;
}

async function renderLobby() {
    renderModeControls();
    renderResumeBanner();

    const history = readHistory();
    const metas = [];
    for (const r of SAC2026_ROUNDS) {
        const loaded = loadedRounds.get(r.round);
        if (loaded) {
            metas.push(loaded.meta);
        } else {
            // Immediate metadata while round files load lazily on first render/click
            metas.push({
                id: `SAC2026_R${r.round}`,
                round: r.round,
                title: r.title,
                phaseLabel: r.round === 1 ? 'Round 1 · Phase 1' : (r.round === 2 ? 'Round 2 · Selection' : 'Round 3 · Grand Final'),
                questionCount: r.questionCount,
                durationMin: r.durationMin,
                dateUTC: r.dateUTC,
                status: r.status,
                note: r.round === 1
                    ? 'Sat on Saturday 14 Nov 2026 as two parallel papers (Window A and Window B). The top 15 entries qualified for the Grand Final.'
                    : (r.round === 2
                        ? 'Administered as the SAC 2026 Official Mock Exam on 19 Nov 2026; the standalone Selection stage was consolidated into the Grand Final.'
                        : 'Sat on Saturday 21 Nov 2026 across Windows A & B by 15 finalist entries. Official standings are published on the Competitions page.'),
                variantLabels: r.round === 1 ? { A: 'Window A', B: 'Window B' } : { main: 'Official Paper' },
                defaultVariant: r.round === 1 ? 'A' : 'main'
            });
        }
    }

    dom.roundGrid.innerHTML = metas.map((m) => buildLobbyCardHtml(m, history)).join('');

    dom.roundGrid.querySelectorAll('[data-variant-round]').forEach((sel) => {
        sel.addEventListener('change', () => {
            const rNum = Number(sel.dataset.variantRound);
            selectedVariants[rNum] = sel.value;
            renderLobby();
        });
    });

    dom.roundGrid.querySelectorAll('[data-start-round]').forEach((btn) => {
        btn.addEventListener('click', () => {
            const rNum = Number(btn.dataset.startRound);
            const variant = selectedVariants[rNum] || (rNum === 1 ? 'A' : 'main');
            startAttempt(rNum, variant, selectedMode);
        });
    });
}

// --- EXAM ENGINE ---
function stopTimer() {
    if (timerInterval) {
        clearInterval(timerInterval);
        timerInterval = null;
    }
}

function updateTimerDisplay() {
    if (!activeAttempt || activeAttempt.mode !== 'timed') return;
    const remainSec = Math.ceil((activeAttempt.deadlineMs - Date.now()) / 1000);
    if (remainSec <= 0) {
        dom.timerText.textContent = '00:00';
        dom.examTimer.classList.remove('warn');
        dom.examTimer.classList.add('danger');
        stopTimer();
        showToast('Time is up — submitting your exam automatically.');
        finalizeAttempt({ autoSubmitted: true });
        return;
    }

    dom.timerText.textContent = formatClock(remainSec);
    dom.examTimer.classList.toggle('danger', remainSec <= 60);
    dom.examTimer.classList.toggle('warn', remainSec > 60 && remainSec <= 600);

    if (!warned10m && remainSec <= 600 && remainSec > 60) {
        warned10m = true;
        showToast('10 minutes remaining.');
    }
    if (!warned1m && remainSec <= 60) {
        warned1m = true;
        showToast('Less than 1 minute remaining.');
    }
}

function startTimer() {
    stopTimer();
    warned10m = false;
    warned1m = false;
    updateTimerDisplay();
    timerInterval = setInterval(updateTimerDisplay, 500);
}

async function startAttempt(roundNum, variant, mode, resumeData = null) {
    if (mode === 'timed' && !isSignedIn()) {
        openTimedAuthModal();
        return;
    }

    let data;
    try {
        data = await ensureRoundLoaded(roundNum);
    } catch (err) {
        console.error('[SAC2026 Mock] Failed to load round:', err);
        showToast('Could not load this round. Please refresh and try again.');
        return;
    }

    const resolvedVariant = data.variants[variant] ? variant : data.meta.defaultVariant;
    const questions = data.variants[resolvedVariant];

    activeBundle = {
        meta: data.meta,
        constants: data.constants,
        variant: resolvedVariant,
        variantLabel: data.meta.variantLabels[resolvedVariant] || '',
        questions
    };

    if (resumeData) {
        activeAttempt = resumeData;
        if (activeAttempt.currentIdx < 0 || activeAttempt.currentIdx >= questions.length) {
            activeAttempt.currentIdx = 0;
        }
    } else {
        const now = Date.now();
        activeAttempt = {
            round: roundNum,
            variant: resolvedVariant,
            mode,
            startedAtMs: now,
            deadlineMs: mode === 'timed' ? now + data.meta.durationMin * 60 * 1000 : null,
            currentIdx: 0,
            answers: {},
            flagged: {},
            checked: {}
        };
        saveActiveAttempt();
    }

    // Check if resumed timed attempt already expired
    if (activeAttempt.mode === 'timed' && activeAttempt.deadlineMs <= Date.now()) {
        finalizeAttempt({ autoSubmitted: true });
        return;
    }

    // Configure exam header
    const variantSuffix = Object.keys(data.meta.variantLabels).length > 1 ? ` · ${activeBundle.variantLabel}` : '';
    dom.examEyebrow.textContent = `${data.meta.phaseLabel}${variantSuffix} · ${mode === 'timed' ? 'TIMED MODE' : 'PRACTICE MODE'}`;
    dom.examTitle.textContent = data.meta.title;
    dom.examTimer.hidden = mode !== 'timed';
    dom.practiceScore.hidden = mode !== 'practice';
    dom.btnSubmitLabel.textContent = mode === 'timed' ? 'Submit Exam' : 'Finish & Breakdown';

    renderConstantsModal();
    showView('exam');
    renderNavigator();
    renderCurrentQuestion();

    if (mode === 'timed') {
        startTimer();
    } else {
        stopTimer();
        updatePracticeScorePill();
    }
}

function updatePracticeScorePill() {
    if (!activeAttempt || !activeBundle || activeAttempt.mode !== 'practice') return;
    const qs = activeBundle.questions;
    let checkedCount = 0;
    let correctCount = 0;
    qs.forEach((q) => {
        if (activeAttempt.checked[q.id]) {
            checkedCount += 1;
            if (activeAttempt.answers[q.id] === q.answer) correctCount += 1;
        }
    });
    dom.practiceScore.textContent = `Score ${correctCount} / ${checkedCount} (${qs.length} total)`;
}

function buildDerivationDetailsHtml(q, openByDefault = false) {
    const body = q.derivation
        ? `${q.derivation}<div class="derivation-source">Supernova worked solution (unofficial) · Official key: (${escapeHtml(q.answer)})</div>`
        : `<p>Official answer: <strong>(${escapeHtml(q.answer)})</strong>. Worked derivation pending.</p>`;
    const flagHtml = q.reviewFlag
        ? `<p class="review-flag"><i class="fa-solid fa-triangle-exclamation"></i> ${escapeHtml(q.reviewFlag)}</p>`
        : '';

    return `
        <details class="derivation"${openByDefault ? ' open' : ''}>
            <summary><i class="fa-solid fa-chevron-right chev"></i> Worked MathJax Derivation (Official Key: ${escapeHtml(q.answer)})</summary>
            <div class="derivation-body">${body}${flagHtml}</div>
        </details>
    `;
}

function renderCurrentQuestion() {
    if (!activeAttempt || !activeBundle) return;
    const qs = activeBundle.questions;
    const idx = activeAttempt.currentIdx;
    const q = qs[idx];
    const selected = activeAttempt.answers[q.id] || null;
    const isChecked = activeAttempt.mode === 'practice' && Boolean(activeAttempt.checked[q.id]);
    const isFlagged = Boolean(activeAttempt.flagged[q.id]);
    const diff = DIFF_LABELS[q.difficulty] || DIFF_LABELS.medium;

    dom.qNumber.textContent = `Q${q.n}`;
    dom.qModule.textContent = q.topic ? `${q.module} · ${q.topic}` : q.module;
    dom.qDifficulty.textContent = q.weight ? `${diff.label} · wt ${q.weight}` : diff.label;
    dom.qDifficulty.className = `pill ${diff.pillClass}`;
    dom.qPart.textContent = q.part;

    dom.btnFlag.classList.toggle('active', isFlagged);
    dom.btnFlag.setAttribute('aria-pressed', isFlagged ? 'true' : 'false');
    dom.flagLabel.textContent = isFlagged ? 'Flagged' : 'Flag for review';

    if (q.lore) {
        dom.qLore.innerHTML = q.lore;
        dom.qLore.hidden = false;
    } else {
        dom.qLore.innerHTML = '';
        dom.qLore.hidden = true;
    }

    dom.qStatement.innerHTML = q.statement;

    dom.qOptions.innerHTML = q.options.map((optHtml, i) => {
        const letter = OPTION_LETTERS[i];
        const classes = ['option'];
        if (isChecked) {
            if (letter === q.answer) classes.push('correct');
            else if (letter === selected) classes.push('incorrect');
        } else if (letter === selected) {
            classes.push('selected');
        }
        return `
            <button type="button" class="${classes.join(' ')}" data-option="${letter}" role="radio" aria-checked="${letter === selected ? 'true' : 'false'}"${isChecked ? ' disabled' : ''}>
                <span class="letter">${letter}</span>
                <span class="opt-text">${optHtml}</span>
            </button>
        `;
    }).join('');

    dom.qOptions.querySelectorAll('[data-option]').forEach((btn) => {
        btn.addEventListener('click', () => selectOption(btn.dataset.option));
    });

    // Practice instant feedback + derivation
    if (isChecked) {
        const ok = selected === q.answer;
        dom.qPracticeFeedback.innerHTML = `
            <div class="feedback ${ok ? 'ok' : 'bad'}" style="margin-bottom:12px;">
                <i class="fa-solid ${ok ? 'fa-circle-check' : 'fa-circle-xmark'}"></i>
                <span>${ok ? `Correct! Option (${q.answer}) matches the official SAC 2026 key.` : `Incorrect — you selected (${selected}); the official SAC 2026 answer is (${q.answer}).`}</span>
            </div>
            ${buildDerivationDetailsHtml(q, true)}
        `;
    } else if (activeAttempt.mode === 'timed' && selected) {
        dom.qPracticeFeedback.innerHTML = `
            <div style="display:flex; justify-content:flex-end;">
                <button type="button" class="btn btn-sm btn-ghost" id="btn-clear-opt"><i class="fa-solid fa-eraser"></i> Clear selection</button>
            </div>
        `;
        const clr = document.getElementById('btn-clear-opt');
        if (clr) {
            clr.addEventListener('click', () => {
                delete activeAttempt.answers[q.id];
                saveActiveAttempt();
                renderCurrentQuestion();
                renderNavigator();
            });
        }
    } else {
        dom.qPracticeFeedback.innerHTML = '';
    }

    dom.qProgress.textContent = `Question ${idx + 1} of ${qs.length}`;
    dom.btnPrev.disabled = idx === 0;
    dom.btnNext.disabled = idx === qs.length - 1;

    renderNavigator();
    typesetMath([dom.questionCard]);
}

function selectOption(letter) {
    if (!activeAttempt || !activeBundle) return;
    const q = activeBundle.questions[activeAttempt.currentIdx];
    if (activeAttempt.mode === 'practice' && activeAttempt.checked[q.id]) return;

    activeAttempt.answers[q.id] = letter;
    if (activeAttempt.mode === 'practice') {
        activeAttempt.checked[q.id] = true;
        updatePracticeScorePill();
    }
    saveActiveAttempt();
    renderCurrentQuestion();
}

function toggleFlagCurrent() {
    if (!activeAttempt || !activeBundle) return;
    const q = activeBundle.questions[activeAttempt.currentIdx];
    if (activeAttempt.flagged[q.id]) {
        delete activeAttempt.flagged[q.id];
    } else {
        activeAttempt.flagged[q.id] = true;
    }
    saveActiveAttempt();
    renderCurrentQuestion();
}

function goToQuestion(index) {
    if (!activeAttempt || !activeBundle) return;
    const clamped = Math.max(0, Math.min(activeBundle.questions.length - 1, index));
    activeAttempt.currentIdx = clamped;
    saveActiveAttempt();
    renderCurrentQuestion();
    setNavSheetOpen(false);
    if (dom.main) dom.main.scrollTop = 0;
}

function renderNavigator() {
    if (!activeAttempt || !activeBundle) return;
    const qs = activeBundle.questions;
    const answeredCount = qs.filter((q) => Boolean(activeAttempt.answers[q.id])).length;
    const flaggedCount = qs.filter((q) => Boolean(activeAttempt.flagged[q.id])).length;
    const remainingCount = qs.length - answeredCount;

    dom.navSummary.innerHTML = `
        <div><b>${answeredCount}</b><span>Answered</span></div>
        <div><b>${remainingCount}</b><span>Left</span></div>
        <div><b style="color:var(--accent-gold);">${flaggedCount}</b><span>Flagged</span></div>
    `;

    dom.navGrid.innerHTML = qs.map((q, i) => {
        const cls = ['nav-cell'];
        const ans = activeAttempt.answers[q.id];
        if (activeAttempt.mode === 'practice' && activeAttempt.checked[q.id]) {
            cls.push(ans === q.answer ? 'correct' : 'incorrect');
        } else if (ans) {
            cls.push('answered');
        }
        if (activeAttempt.flagged[q.id]) cls.push('flagged');
        if (i === activeAttempt.currentIdx) cls.push('current');
        return `<button type="button" class="${cls.join(' ')}" data-jump="${i}" aria-label="Question ${q.n}${ans ? ', answered' : ''}${activeAttempt.flagged[q.id] ? ', flagged' : ''}">${q.n}</button>`;
    }).join('');

    dom.navGrid.querySelectorAll('[data-jump]').forEach((btn) => {
        btn.addEventListener('click', () => goToQuestion(Number(btn.dataset.jump)));
    });

    if (activeAttempt.mode === 'practice') {
        dom.navLegend.innerHTML = `
            <span><i class="swatch" style="background:rgba(43,227,138,0.25); border-color:var(--accent-green);"></i> Correct</span>
            <span><i class="swatch" style="background:rgba(255,107,122,0.25); border-color:var(--accent-red);"></i> Incorrect</span>
            <span><i class="swatch" style="background:var(--accent-gold); border-radius:50%;"></i> Flagged</span>
        `;
    } else {
        dom.navLegend.innerHTML = `
            <span><i class="swatch" style="background:rgba(53,230,255,0.25); border-color:var(--accent-blue);"></i> Answered</span>
            <span><i class="swatch" style="background:var(--bg-sidebar);"></i> Unanswered</span>
            <span><i class="swatch" style="background:var(--accent-gold); border-radius:50%;"></i> Flagged</span>
        `;
    }
}

// --- CONSTANTS MODAL ---
function renderConstantsModal() {
    if (!activeBundle) return;
    dom.constantsTitle.textContent = `SAC 2026 Round ${activeBundle.meta.round} · Official Useful Constants`;
    const list = activeBundle.constants || [];
    if (!list.length) {
        dom.constantsBody.innerHTML = '<p>No separate constants sheet for this round.</p>';
        return;
    }
    if (list[0].quantity) {
        dom.constantsBody.innerHTML = `
            <table class="constants-table">
                <thead><tr><th>Quantity</th><th>Symbol</th><th>Official Value</th></tr></thead>
                <tbody>
                    ${list.map((c) => `<tr><td>${c.quantity}</td><td>${c.symbol}</td><td>${c.value}</td></tr>`).join('')}
                </tbody>
            </table>
        `;
    } else {
        dom.constantsBody.innerHTML = `
            <div style="display:grid; grid-template-columns:repeat(auto-fill, minmax(240px, 1fr)); gap:8px;">
                ${list.map((c) => `<div style="padding:9px 12px; border:1px solid var(--border-subtle); border-radius:8px; background:var(--bg-sidebar); font-size:0.86rem;">${c.value}</div>`).join('')}
            </div>
        `;
    }
}

function openModal(modalEl) {
    modalEl.hidden = false;
    if (modalEl === dom.constantsModal) {
        typesetMath([dom.constantsBody]);
    }
}

function closeModals() {
    dom.submitModal.hidden = true;
    dom.constantsModal.hidden = true;
}

function openSubmitModal() {
    if (!activeAttempt || !activeBundle) return;
    const qs = activeBundle.questions;
    const unanswered = [];
    const flagged = [];
    qs.forEach((q, idx) => {
        if (!activeAttempt.answers[q.id]) unanswered.push({ n: q.n, idx });
        if (activeAttempt.flagged[q.id]) flagged.push({ n: q.n, idx });
    });

    const answered = qs.length - unanswered.length;
    dom.submitSummary.textContent = `You have answered ${answered} of ${qs.length} questions. Scoring is +1.0 per correct answer with no negative marking.`;

    const renderChips = (label, items, color) => {
        if (!items.length) return '';
        return `
            <div style="display:flex; flex-direction:column; gap:6px;">
                <span class="eyebrow" style="color:${color};">${label} (${items.length}) — click to jump</span>
                <div class="q-chip-list">
                    ${items.map((it) => `<button type="button" class="q-chip" data-modal-jump="${it.idx}">Q${it.n}</button>`).join('')}
                </div>
            </div>
        `;
    };

    dom.submitUnanswered.innerHTML = renderChips('Unanswered Questions', unanswered, 'var(--accent-rose)');
    dom.submitFlagged.innerHTML = renderChips('Flagged for Review', flagged, 'var(--accent-gold)');

    dom.submitModal.querySelectorAll('[data-modal-jump]').forEach((btn) => {
        btn.addEventListener('click', () => {
            closeModals();
            goToQuestion(Number(btn.dataset.modalJump));
        });
    });

    openModal(dom.submitModal);
}

// --- GRADING & RESULTS ---
function finalizeAttempt({ autoSubmitted = false } = {}) {
    if (!activeAttempt || !activeBundle) return;
    stopTimer();
    closeModals();
    setNavSheetOpen(false);

    const qs = activeBundle.questions;
    const now = Date.now();
    const elapsedSec = activeAttempt.mode === 'timed' && activeAttempt.deadlineMs
        ? Math.min(activeBundle.meta.durationMin * 60, Math.max(0, Math.round((now - activeAttempt.startedAtMs) / 1000)))
        : Math.max(0, Math.round((now - activeAttempt.startedAtMs) / 1000));

    let correct = 0;
    let incorrect = 0;
    let blank = 0;
    let weightSum = 0;
    let hasWeights = false;

    const topicMap = new Map();
    const diffMap = { easy: { total: 0, correct: 0 }, medium: { total: 0, correct: 0 }, hard: { total: 0, correct: 0 } };

    const items = qs.map((q) => {
        const chosen = activeAttempt.answers[q.id] || null;
        const status = !chosen ? 'blank' : (chosen === q.answer ? 'correct' : 'incorrect');
        if (status === 'correct') {
            correct += 1;
            if (typeof q.weight === 'number') {
                weightSum += q.weight;
                hasWeights = true;
            }
        } else if (status === 'incorrect') {
            incorrect += 1;
        } else {
            blank += 1;
        }
        if (typeof q.weight === 'number') hasWeights = true;

        const mod = q.module;
        if (!topicMap.has(mod)) {
            const cat = MODULE_BY_CODE[mod];
            topicMap.set(mod, {
                code: mod,
                name: cat ? cat.name : mod,
                file: cat ? `practice/${cat.file}` : 'problems.html',
                total: 0,
                correct: 0
            });
        }
        const t = topicMap.get(mod);
        t.total += 1;
        if (status === 'correct') t.correct += 1;

        if (diffMap[q.difficulty]) {
            diffMap[q.difficulty].total += 1;
            if (status === 'correct') diffMap[q.difficulty].correct += 1;
        }

        return {
            q,
            chosen,
            status,
            flagged: Boolean(activeAttempt.flagged[q.id])
        };
    });

    const topics = Array.from(topicMap.values()).sort((a, b) => {
        const accA = a.correct / a.total;
        const accB = b.correct / b.total;
        if (accA !== accB) return accA - accB;
        return b.total - a.total;
    });

    lastResult = {
        round: activeBundle.meta.round,
        variant: activeBundle.variant,
        variantLabel: activeBundle.variantLabel,
        meta: activeBundle.meta,
        mode: activeAttempt.mode,
        autoSubmitted,
        elapsedSec,
        total: qs.length,
        correct,
        incorrect,
        blank,
        pct: qs.length > 0 ? Math.round((correct / qs.length) * 100) : 0,
        tbAverage: hasWeights && correct > 0 ? (weightSum / correct) : (hasWeights ? 0 : null),
        topics,
        diffMap,
        items
    };

    recordHistory(lastResult);
    clearActiveAttempt();
    activeAttempt = null;
    reviewFilter = 'all';

    renderResults();
    showView('results');
}

function renderResults() {
    if (!lastResult) return;
    const r = lastResult;
    const variantSuffix = Object.keys(r.meta.variantLabels).length > 1 ? ` · ${r.variantLabel}` : '';
    dom.resultsTitle.textContent = `Round ${r.round}: ${r.meta.title}`;
    dom.resultsSub.textContent = `${r.mode === 'timed' ? 'Timed Mode' : 'Practice Mode'}${variantSuffix} · Completed in ${formatDurationHuman(r.elapsedSec)}${r.autoSubmitted ? ' (auto-submitted at time limit)' : ''}.`;

    const thirdCard = r.tbAverage !== null
        ? `<div class="score-card"><span class="eyebrow" style="color:var(--accent-gold);">Tie-Breaker Avg (TB)</span><div class="val">${r.tbAverage.toFixed(2)}</div><span class="sub">Mean weight of solved Qs (Grand Final scale)</span></div>`
        : `<div class="score-card"><span class="eyebrow" style="color:var(--accent-blue);">Time Elapsed</span><div class="val">${formatDurationHuman(r.elapsedSec)}</div><span class="sub">Official limit: ${r.meta.durationMin} min</span></div>`;

    const fourthCard = r.tbAverage !== null
        ? `<div class="score-card"><span class="eyebrow" style="color:var(--accent-blue);">Time Elapsed</span><div class="val">${formatDurationHuman(r.elapsedSec)}</div><span class="sub">Official limit: ${r.meta.durationMin} min</span></div>`
        : `<div class="score-card"><span class="eyebrow" style="color:var(--accent-purple);">Attempted</span><div class="val">${r.correct + r.incorrect} / ${r.total}</div><span class="sub">${r.blank} left blank</span></div>`;

    dom.scoreGrid.innerHTML = `
        <div class="score-card">
            <span class="eyebrow" style="color:var(--accent-green);">Official Score</span>
            <div class="val">${r.correct.toFixed(1)} / ${r.total}</div>
            <span class="sub">${r.pct}% accuracy · no negative marking</span>
        </div>
        <div class="score-card">
            <span class="eyebrow">Breakdown</span>
            <div class="val" style="font-size:1.35rem; padding-top:4px;">
                <span style="color:var(--accent-green);">${r.correct}✓</span> ·
                <span style="color:var(--accent-red);">${r.incorrect}✗</span> ·
                <span style="color:var(--text-muted);">${r.blank}–</span>
            </div>
            <span class="sub">Correct · Incorrect · Blank</span>
        </div>
        ${thirdCard}
        ${fourthCard}
    `;

    // Topic Accuracy Breakdown
    dom.topicBars.innerHTML = r.topics.map((t) => {
        const pct = Math.round((t.correct / t.total) * 100);
        const barColor = pct >= 75 ? 'var(--accent-green)' : (pct >= 50 ? 'var(--accent-gold)' : 'var(--accent-red)');
        return `
            <div class="stat-bar-row">
                <div class="stat-bar-label">
                    <span class="lbl"><span class="code">${escapeHtml(t.code)}</span>${escapeHtml(t.name)}</span>
                    <span>${t.correct}/${t.total} (${pct}%)</span>
                </div>
                <div class="stat-bar-track">
                    <div class="stat-bar-fill" style="width:${pct}%; background:${barColor};"></div>
                </div>
            </div>
        `;
    }).join('');

    // Difficulty Breakdown
    dom.difficultyBars.innerHTML = ['easy', 'medium', 'hard'].map((key) => {
        const d = r.diffMap[key];
        const info = DIFF_LABELS[key];
        const pct = d.total > 0 ? Math.round((d.correct / d.total) * 100) : 0;
        return `
            <div class="stat-bar-row">
                <div class="stat-bar-label">
                    <span>${info.label}</span>
                    <span>${d.correct}/${d.total} (${pct}%)</span>
                </div>
                <div class="stat-bar-track">
                    <div class="stat-bar-fill" style="width:${pct}%; background:${info.color};"></div>
                </div>
            </div>
        `;
    }).join('');

    // Recommended focus links
    const weak = r.topics.filter((t) => t.correct < t.total).slice(0, 3);
    if (weak.length > 0) {
        dom.weakTopics.innerHTML = `
            <div style="margin-top:8px; padding-top:12px; border-top:1px solid var(--border-subtle); display:flex; flex-direction:column; gap:8px;">
                <span class="eyebrow">Recommended Modules to Drill</span>
                <div style="display:flex; flex-wrap:wrap; gap:6px;">
                    ${weak.map((t) => `<a href="${escapeHtml(t.file)}" class="btn btn-sm">${escapeHtml(t.code)} · ${escapeHtml(t.name)}</a>`).join('')}
                </div>
            </div>
        `;
    } else {
        dom.weakTopics.innerHTML = '';
    }

    // Update filter chip counts
    const counts = {
        all: r.items.length,
        incorrect: r.incorrect,
        blank: r.blank,
        flagged: r.items.filter((it) => it.flagged).length
    };
    dom.filterChips.forEach((chip) => {
        const key = chip.dataset.filter;
        const label = key.charAt(0).toUpperCase() + key.slice(1);
        chip.textContent = `${label} (${counts[key]})`;
        chip.setAttribute('aria-pressed', key === reviewFilter ? 'true' : 'false');
    });

    renderReviewList();
}

function renderReviewList() {
    if (!lastResult) return;
    const filtered = lastResult.items.filter((it) => {
        if (reviewFilter === 'all') return true;
        if (reviewFilter === 'flagged') return it.flagged;
        return it.status === reviewFilter;
    });

    if (!filtered.length) {
        dom.reviewList.innerHTML = '<div class="loading-state">No questions match this filter.</div>';
        return;
    }

    dom.reviewList.innerHTML = filtered.map((it) => {
        const { q, chosen, status, flagged } = it;
        const diff = DIFF_LABELS[q.difficulty] || DIFF_LABELS.medium;
        const statusPill = status === 'correct'
            ? '<span class="pill pill-green"><i class="fa-solid fa-check"></i> Correct</span>'
            : (status === 'incorrect'
                ? `<span class="pill" style="color:var(--accent-red); border-color:rgba(255,107,122,0.4);">Your answer: ${escapeHtml(chosen)} · Key: ${escapeHtml(q.answer)}</span>`
                : `<span class="pill">Unanswered · Key: ${escapeHtml(q.answer)}</span>`);

        const optsHtml = q.options.map((optHtml, i) => {
            const letter = OPTION_LETTERS[i];
            const cls = letter === q.answer ? 'is-key' : (letter === chosen ? 'is-wrong' : '');
            return `<div class="${cls}"><strong>(${letter})</strong> ${optHtml}</div>`;
        }).join('');

        return `
            <div class="review-item is-${status}">
                <div class="review-head">
                    <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
                        <strong style="font-family:var(--font-display); color:var(--text-pure);">Q${q.n}</strong>
                        <span class="pill pill-purple">${escapeHtml(q.module)}${q.topic ? ` · ${escapeHtml(q.topic)}` : ''}</span>
                        <span class="pill ${diff.pillClass}">${diff.label}</span>
                        ${flagged ? '<span class="pill pill-gold"><i class="fa-solid fa-flag"></i> Flagged</span>' : ''}
                    </div>
                    <div class="review-answers">${statusPill}</div>
                </div>
                ${q.lore ? `<div class="q-lore">${q.lore}</div>` : ''}
                <div class="review-statement">${q.statement}</div>
                <div class="review-options">${optsHtml}</div>
                ${buildDerivationDetailsHtml(q, false)}
            </div>
        `;
    }).join('');

    // Typeset review statements/options/lore now; derivations typeset lazily when opened
    dom.reviewList.querySelectorAll('details.derivation').forEach((det) => {
        det.addEventListener('toggle', () => {
            if (det.open && det.dataset.typeset !== 'true') {
                det.dataset.typeset = 'true';
                typesetMath([det]);
            }
        });
    });

    typesetMath(Array.from(dom.reviewList.querySelectorAll('.q-lore, .review-statement, .review-options')));
}

// --- EVENT WIRING ---
function bindEvents() {
    dom.modeButtons.forEach((btn) => {
        btn.addEventListener('click', () => {
            selectedMode = btn.dataset.mode;
            renderLobby();
        });
    });

    dom.btnAuthSignin.addEventListener('click', openTimedAuthModal);

    dom.btnResume.addEventListener('click', () => {
        const saved = loadActiveAttempt();
        if (!saved) return;
        startAttempt(saved.round, saved.variant, saved.mode, saved);
    });

    dom.btnDiscard.addEventListener('click', () => {
        clearActiveAttempt();
        renderResumeBanner();
        showToast('Saved attempt discarded.');
    });

    dom.btnFlag.addEventListener('click', toggleFlagCurrent);
    dom.btnPrev.addEventListener('click', () => activeAttempt && goToQuestion(activeAttempt.currentIdx - 1));
    dom.btnNext.addEventListener('click', () => activeAttempt && goToQuestion(activeAttempt.currentIdx + 1));
    dom.btnConstants.addEventListener('click', () => openModal(dom.constantsModal));
    dom.btnNavToggle.addEventListener('click', () => setNavSheetOpen(!dom.navigator.classList.contains('sheet-open')));
    dom.btnNavClose.addEventListener('click', () => setNavSheetOpen(false));

    dom.btnSubmit.addEventListener('click', openSubmitModal);
    dom.btnConfirmSubmit.addEventListener('click', () => finalizeAttempt({ autoSubmitted: false }));

    document.querySelectorAll('[data-close-modal]').forEach((btn) => {
        btn.addEventListener('click', closeModals);
    });
    [dom.submitModal, dom.constantsModal].forEach((m) => {
        m.addEventListener('click', (e) => {
            if (e.target === m) closeModals();
        });
    });

    dom.btnRetake.addEventListener('click', () => {
        if (!lastResult) return;
        startAttempt(lastResult.round, lastResult.variant, lastResult.mode);
    });

    dom.btnLobby.addEventListener('click', () => {
        stopTimer();
        showView('lobby');
        renderLobby();
    });

    dom.filterChips.forEach((chip) => {
        chip.addEventListener('click', () => {
            reviewFilter = chip.dataset.filter;
            dom.filterChips.forEach((c) => c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'));
            renderReviewList();
        });
    });

    // Keyboard shortcuts during active exam
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            closeModals();
            setNavSheetOpen(false);
            return;
        }
        if (dom.viewExam.hidden || !activeAttempt || !dom.submitModal.hidden || !dom.constantsModal.hidden) return;
        const tag = (e.target && e.target.tagName) || '';
        if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || e.metaKey || e.ctrlKey || e.altKey) return;

        const k = e.key.toUpperCase();
        if (OPTION_LETTERS.includes(k)) {
            selectOption(k);
        } else if (e.key === 'ArrowRight') {
            goToQuestion(activeAttempt.currentIdx + 1);
        } else if (e.key === 'ArrowLeft') {
            goToQuestion(activeAttempt.currentIdx - 1);
        } else if (k === 'F') {
            toggleFlagCurrent();
        }
    });
}

// --- INITIALIZATION ---
async function init() {
    bindEvents();

    // Respect optional deep-link query params (?mode=practice&round=3)
    const params = new URLSearchParams(window.location.search);
    const paramMode = params.get('mode');
    if (paramMode === 'practice' || paramMode === 'timed') {
        selectedMode = paramMode;
    }

    onAuthStateChanged(auth, (user) => {
        currentUser = user || null;
        if (!dom.viewLobby.hidden) {
            renderLobby();
        }
    });

    subscribeProgress(() => {
        if (!dom.viewLobby.hidden) {
            renderLobby();
        }
    });

    await renderLobby();

    // Auto-start if user deep-linked directly to practice mode with a valid round
    const paramRound = Number(params.get('round'));
    if ([1, 2, 3].includes(paramRound) && paramMode === 'practice') {
        startAttempt(paramRound, selectedVariants[paramRound], 'practice');
    }
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}
