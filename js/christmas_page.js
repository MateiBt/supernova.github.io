// js/christmas_page.js
// Interactive controller for "12 Nights of Astrophysics" (christmas.html)
// Handles UTC date-gated unlocking, ?preview=all, numeric (+/-2%) & MCQ answer verification,
// MathJax v3 derivation typesetting, guest + Firebase cloud progress sync,
// Winter Cup 2027 reveal (Night 12), and 1080x1350 PNG Achievement Card export.

import {
    CHRISTMAS_2026_EVENT,
    CHRISTMAS_2026_NIGHTS,
    isNightUnlocked,
    getUnlockedNightCount,
    getNextLockedNight
} from './data/christmas_2026.js';
import {
    getChristmasBadgeStatus,
    markChristmasNightSolved,
    reconcileChristmasProgressWithCloud,
    subscribeChristmasProgress,
    renderWinterBadgeSvg
} from './christmas_progress.js';
import { isAuthenticated, getActiveUser } from './progress.js';

const params = new URLSearchParams(window.location.search);
const PREVIEW_ALL = params.get('preview') === 'all' || params.get('preview') === '1';

let activeNight = null;
let selectedMcqKey = null;
let countdownTimerId = null;
let lastUnlockedCount = -1;

function escapeHtml(str) {
    return String(str ?? '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
}

function formatCountdown(ms) {
    const totalSec = Math.max(0, Math.floor(ms / 1000));
    const days = Math.floor(totalSec / 86400);
    const hours = Math.floor((totalSec % 86400) / 3600);
    const mins = Math.floor((totalSec % 3600) / 60);
    const secs = totalSec % 60;
    const pad = (n) => String(n).padStart(2, '0');
    if (days > 0) {
        return `${days}d ${pad(hours)}:${pad(mins)}:${pad(secs)}`;
    }
    return `${pad(hours)}:${pad(mins)}:${pad(secs)}`;
}

function typesetMath(element) {
    if (!element) return;
    if (window.MathJax && typeof window.MathJax.typesetPromise === 'function') {
        window.MathJax.typesetClear?.([element]);
        window.MathJax.typesetPromise([element]).catch((err) => {
            console.warn('[Christmas] MathJax typeset warning:', err);
        });
    }
}

function getOperatorDisplayName() {
    const customInput = document.getElementById('card-callsign-input');
    const customVal = customInput ? customInput.value.trim() : '';
    if (customVal) return customVal.slice(0, 32);

    const user = getActiveUser();
    if (user) {
        return (user.displayName || (user.email ? user.email.split('@')[0] : 'Observatory Member')).slice(0, 32);
    }
    return 'Guest Explorer';
}

/* =========================================================
   1. COUNTDOWN & STATUS HEADER
   ========================================================= */
function updateCountdownHeader() {
    const nowMs = Date.now();
    const unlockedCount = getUnlockedNightCount(nowMs, PREVIEW_ALL);
    const unlockedPill = document.getElementById('unlocked-count-pill');
    const countdownVal = document.getElementById('next-door-countdown');
    const countdownLabel = document.getElementById('next-door-label');

    if (unlockedPill) {
        unlockedPill.textContent = `${unlockedCount} / 12 Doors Open`;
    }

    if (PREVIEW_ALL) {
        if (countdownLabel) countdownLabel.textContent = 'PREVIEW MODE';
        if (countdownVal) countdownVal.textContent = 'All 12 Doors Unlocked';
    } else {
        const nextInfo = getNextLockedNight(nowMs);
        if (nextInfo) {
            if (countdownLabel) countdownLabel.textContent = `NIGHT ${String(nextInfo.night.night).padStart(2, '0')} IN`;
            if (countdownVal) countdownVal.textContent = formatCountdown(nextInfo.remainingMs);
        } else {
            if (countdownLabel) countdownLabel.textContent = 'EVENT LIVE';
            if (countdownVal) countdownVal.textContent = 'All 12 Nights Unlocked';
        }
    }

    if (lastUnlockedCount !== -1 && unlockedCount !== lastUnlockedCount) {
        renderDoorsGrid();
    }
    lastUnlockedCount = unlockedCount;
}

/* =========================================================
   2. PROGRESS BAR, ACHIEVEMENT BADGE & WINTER CUP REVEAL
   ========================================================= */
function renderProgressAndBadge(status = getChristmasBadgeStatus()) {
    const { solvedCount, totalNights, earned, nextTier, solvedSet } = status;
    const pct = Math.round((solvedCount / totalNights) * 100);

    const progressLabel = document.getElementById('advent-progress-count');
    const progressBar = document.getElementById('advent-progress-fill');
    const syncNote = document.getElementById('advent-sync-note');

    if (progressLabel) progressLabel.textContent = `${solvedCount} / ${totalNights} Nights Solved`;
    if (progressBar) progressBar.style.width = `${pct}%`;

    if (syncNote) {
        if (isAuthenticated()) {
            syncNote.innerHTML = '<i class="fa-solid fa-cloud-check" style="color:var(--accent-green);"></i> Synced to your Supernova account &amp; profile badge';
        } else {
            syncNote.innerHTML = '<i class="fa-solid fa-hard-drive" style="color:var(--accent-blue);"></i> Saved locally in this browser · <button type="button" class="inline-signin-link" id="btn-advent-signin">Sign in</button> to sync across devices';
            const signInBtn = document.getElementById('btn-advent-signin');
            if (signInBtn) {
                signInBtn.addEventListener('click', () => {
                    if (typeof window.openAuthModal === 'function') {
                        window.openAuthModal({
                            mode: 'login',
                            title: 'Sync Your Winter Solstice 2026 Badge',
                            reason: 'Your solved nights on this device will automatically merge into your Supernova Guide profile when you sign in.'
                        });
                    }
                });
            }
        }
    }

    // Update callsign input placeholder from active Firebase user
    const callsignInput = document.getElementById('card-callsign-input');
    const user = getActiveUser();
    if (callsignInput) {
        if (user && !callsignInput.dataset.userEdited) {
            callsignInput.value = user.displayName || (user.email ? user.email.split('@')[0] : '');
        }
        callsignInput.placeholder = user ? 'Your callsign on share card' : 'Guest Explorer (optional callsign)';
    }

    // Achievement badge panel
    const badgeCrest = document.getElementById('badge-crest-slot');
    const badgeTierTitle = document.getElementById('badge-tier-title');
    const badgeTierSub = document.getElementById('badge-tier-sub');
    const downloadBtn = document.getElementById('btn-download-card');

    if (badgeCrest) {
        badgeCrest.innerHTML = renderWinterBadgeSvg(earned ? earned.key : 'locked', 76);
    }

    if (badgeTierTitle) {
        if (earned) {
            badgeTierTitle.textContent = earned.name;
            badgeTierTitle.style.color = earned.color;
        } else {
            badgeTierTitle.textContent = 'Winter Solstice 2026 Badge Locked';
            badgeTierTitle.style.color = 'var(--text-pure)';
        }
    }

    if (badgeTierSub) {
        if (earned && nextTier) {
            const rem = nextTier.minSolved - solvedCount;
            badgeTierSub.textContent = `${earned.tagline} · Solve ${rem} more ${rem === 1 ? 'night' : 'nights'} for ${nextTier.name}.`;
        } else if (earned && !nextTier) {
            badgeTierSub.textContent = 'All 12 Nights mastered! Highest Winter Observatory honor unlocked.';
        } else {
            const rem = Math.max(1, 3 - solvedCount);
            badgeTierSub.textContent = `Solve ${rem} more ${rem === 1 ? 'night' : 'nights'} to unlock Bronze · Snowflake (6 for Silver · Orion, 12 for Gold · Supernova Solstice).`;
        }
    }

    // Highlight milestone chips
    CHRISTMAS_2026_EVENT.tiers.forEach((t) => {
        const chip = document.getElementById(`tier-chip-${t.key}`);
        if (!chip) return;
        const unlocked = solvedCount >= t.minSolved;
        chip.classList.toggle('unlocked', unlocked);
        chip.classList.toggle('current', earned && earned.key === t.key);
    });

    if (downloadBtn) {
        downloadBtn.disabled = false;
        downloadBtn.title = earned
            ? `Download your ${earned.name} 1080×1350 share card`
            : 'Download your current 1080×1350 Winter Observatory progress card';
    }

    // Reveal Winter Cup 2027 Preview Strip in hub if Night 12 is unlocked & solved (or in preview mode once opened)
    const winterCupStrip = document.getElementById('winter-cup-reveal-strip');
    if (winterCupStrip) {
        const night12 = CHRISTMAS_2026_NIGHTS[11];
        const showStrip = solvedSet.has(night12.id) || isNightUnlocked(night12, Date.now(), PREVIEW_ALL);
        winterCupStrip.hidden = !showStrip;
    }
}

/* =========================================================
   3. 12-DOOR ADVENT GRID
   ========================================================= */
function renderDoorsGrid() {
    const grid = document.getElementById('advent-doors-grid');
    if (!grid) return;

    const nowMs = Date.now();
    const { solvedSet } = getChristmasBadgeStatus();

    grid.innerHTML = CHRISTMAS_2026_NIGHTS.map((item) => {
        const unlocked = isNightUnlocked(item, nowMs, PREVIEW_ALL);
        const solved = solvedSet.has(item.id);
        const stateClass = solved ? 'door-solved' : (unlocked ? 'door-open' : 'door-locked');
        const numStr = String(item.night).padStart(2, '0');

        const statusBadge = solved
            ? '<span class="door-status solved"><i class="fa-solid fa-check"></i> SOLVED</span>'
            : (unlocked
                ? '<span class="door-status open"><i class="fa-solid fa-sparkles"></i> UNLOCKED</span>'
                : `<span class="door-status locked"><i class="fa-solid fa-lock"></i> ${escapeHtml(item.dateLabel)} · 00:00 UTC</span>`);

        const titleHtml = unlocked
            ? escapeHtml(item.title)
            : `Locked Observatory Door`;
        const subHtml = unlocked
            ? `${escapeHtml(item.occasion)} · ${escapeHtml(item.moduleTag)}`
            : `${escapeHtml(item.occasion)} · Unlocks ${escapeHtml(item.dateLabel)} at 00:00 UTC`;

        return `
            <button
                type="button"
                class="advent-door ${stateClass}"
                data-night="${item.night}"
                style="--door-accent: ${item.accent};"
                ${unlocked ? '' : 'aria-disabled="true"'}
            >
                <div class="door-top-row">
                    <span class="door-number">NIGHT ${numStr}</span>
                    <span class="door-date">${escapeHtml(item.dateLabel)}</span>
                </div>
                <div class="door-body">
                    <h3 class="door-title">${titleHtml}</h3>
                    <p class="door-meta">${subHtml}</p>
                </div>
                <div class="door-bottom-row">
                    ${statusBadge}
                    <span class="door-diff diff-${item.difficulty}">${escapeHtml(item.difficulty)}</span>
                </div>
            </button>
        `;
    }).join('');

    grid.querySelectorAll('.advent-door').forEach((btn) => {
        btn.addEventListener('click', () => {
            const num = Number(btn.dataset.night);
            const nightObj = CHRISTMAS_2026_NIGHTS.find((n) => n.night === num);
            if (!nightObj) return;
            if (!isNightUnlocked(nightObj, Date.now(), PREVIEW_ALL)) {
                showAdventToast(`Night ${String(num).padStart(2, '0')} (${nightObj.dateLabel}) unlocks at 00:00 UTC.`);
                return;
            }
            openNightModal(nightObj);
        });
    });
}

/* =========================================================
   4. PROBLEM MODAL (SVG + NUMERIC/MCQ CHECKER + MATHJAX)
   ========================================================= */
function parseNumericInput(raw) {
    if (typeof raw !== 'string') return NaN;
    // Strip common units/percent/degree symbols & commas while preserving scientific notation
    const cleaned = raw
        .trim()
        .replace(/,/g, '')
        .replace(/[%°]/g, '')
        .replace(/\s*(hours?|hrs?|h|kj|nm|pc|deg|degrees?|r_?s|m\/s|minutes?|mins?|myr)\s*$/i, '');
    if (!cleaned) return NaN;
    return Number(cleaned);
}

function buildInteractiveCheckerMarkup(nightObj, alreadySolved) {
    if (nightObj.answerType === 'mcq') {
        const optsHtml = nightObj.options.map((opt) => {
            const isCorrectSolved = alreadySolved && opt.key === nightObj.correctOption;
            return `
                <button
                    type="button"
                    class="mcq-option-btn${isCorrectSolved ? ' correct selected' : ''}"
                    data-opt-key="${opt.key}"
                >
                    <span class="mcq-key">${opt.key}</span>
                    <span class="mcq-label">${opt.labelHtml}</span>
                </button>
            `;
        }).join('');
        return `
            <div class="checker-mcq-grid" id="checker-mcq-grid">
                ${optsHtml}
            </div>
            <div class="checker-action-row">
                <button type="button" class="btn-check-answer" id="btn-check-answer">
                    <i class="fa-solid fa-check-double"></i> Verify Answer
                </button>
                <button type="button" class="btn-ghost-tool" id="btn-toggle-hint">
                    <i class="fa-regular fa-lightbulb"></i> Show Hint
                </button>
            </div>
        `;
    }

    return `
        <form class="checker-numeric-form" id="checker-numeric-form" novalidate>
            <div class="numeric-input-shell">
                <input
                    type="text"
                    inputmode="decimal"
                    id="numeric-answer-input"
                    class="numeric-answer-input"
                    autocomplete="off"
                    placeholder="${escapeHtml(nightObj.placeholder || 'Enter value...')}"
                    value="${alreadySolved ? escapeHtml(String(nightObj.answerValue)) : ''}"
                    aria-label="Numeric answer in ${escapeHtml(nightObj.unit)}"
                >
                <span class="numeric-unit-tag">${escapeHtml(nightObj.unit)}</span>
            </div>
            <button type="submit" class="btn-check-answer" id="btn-check-answer">
                <i class="fa-solid fa-check-double"></i> Check (±2%)
            </button>
            <button type="button" class="btn-ghost-tool" id="btn-toggle-hint">
                <i class="fa-regular fa-lightbulb"></i> Show Hint
            </button>
        </form>
    `;
}

function openNightModal(nightObj) {
    activeNight = nightObj;
    selectedMcqKey = null;

    const modal = document.getElementById('night-modal');
    const body = document.getElementById('night-modal-body');
    if (!modal || !body) return;

    const { solvedSet } = getChristmasBadgeStatus();
    const alreadySolved = solvedSet.has(nightObj.id);
    const numStr = String(nightObj.night).padStart(2, '0');

    const ctaHtml = nightObj.cta ? `
        <div class="night-extra-cta">
            <div>
                <strong>Observatory Sky Tie-In</strong>
                <span>Inspect the real Winter Hexagon geometry live on the 3D celestial sphere.</span>
            </div>
            <a href="${escapeHtml(nightObj.cta.href)}" class="btn-planetarium-cta">
                <i class="${escapeHtml(nightObj.cta.icon)}"></i> ${escapeHtml(nightObj.cta.label)}
            </a>
        </div>
    ` : '';

    const winterCupHtml = nightObj.revealsWinterCup ? `
        <div class="winter-cup-modal-card">
            <div class="wcm-eyebrow"><i class="fa-solid fa-trophy"></i> NIGHT 12 EXCLUSIVE PREVIEW</div>
            <h4>Supernova Winter Cup 2027 · February 2027</h4>
            <p>Following the inaugural Autumn Cup (43 competitors across 12 countries), the <strong>Supernova Winter Cup 2027</strong> launches in February 2027 with fresh theoretical, data-analysis, and live observatory rounds.</p>
            <a href="competitions.html" class="wcm-link">
                Explore Competitions &amp; Watch for Registration <i class="fa-solid fa-arrow-right"></i>
            </a>
        </div>
    ` : '';

    body.innerHTML = `
        <div class="modal-night-meta">
            <span class="modal-night-pill" style="color:${nightObj.accent}; border-color:${nightObj.accent}44; background:${nightObj.accent}14;">
                NIGHT ${numStr} · ${escapeHtml(nightObj.dateLabel.toUpperCase())}
            </span>
            <span class="modal-module-pill">${escapeHtml(nightObj.moduleTag)}</span>
            <span class="door-diff diff-${nightObj.difficulty}">${escapeHtml(nightObj.difficulty)}</span>
            ${alreadySolved ? '<span class="door-status solved"><i class="fa-solid fa-check"></i> SOLVED</span>' : ''}
        </div>

        <h2 class="modal-night-title">${escapeHtml(nightObj.title)}</h2>
        <p class="modal-night-occasion">${escapeHtml(nightObj.occasion)}</p>

        <div class="modal-svg-frame">
            ${nightObj.svgDiagram}
        </div>

        <div class="modal-problem-copy">
            ${nightObj.promptHtml}
        </div>

        <div class="modal-checker-box">
            <div class="checker-header">
                <span><i class="fa-solid fa-sliders"></i> Interactive Answer Check</span>
                <span class="checker-tol-note">${nightObj.answerType === 'mcq' ? 'Select the best physical option' : 'Accepts within ±2% relative tolerance'}</span>
            </div>
            ${buildInteractiveCheckerMarkup(nightObj, alreadySolved)}
            <div class="modal-hint-box" id="modal-hint-box" hidden>
                <strong><i class="fa-regular fa-lightbulb"></i> Hint:</strong> ${nightObj.hintHtml}
            </div>
            <div class="modal-feedback" id="modal-feedback" role="status" ${alreadySolved ? '' : 'hidden'}>
                ${alreadySolved ? `<div class="fb-correct"><i class="fa-solid fa-circle-check"></i> <strong>Solved (${escapeHtml(nightObj.answerDisplay)}):</strong> ${escapeHtml(nightObj.successNote)}</div>` : ''}
            </div>
        </div>

        ${ctaHtml}
        ${winterCupHtml}

        <details class="derivation-accordion" id="derivation-accordion" ${alreadySolved ? 'open' : ''}>
            <summary>
                <span><i class="fa-solid fa-square-root-variable"></i> Full Olympiad Derivation</span>
                <span class="derivation-hint-tag">MathJax Step-by-Step</span>
            </summary>
            <div class="derivation-content" id="derivation-content">
                ${nightObj.derivationHtml}
            </div>
        </details>
    `;

    // Wire Hint toggle
    const hintBtn = document.getElementById('btn-toggle-hint');
    const hintBox = document.getElementById('modal-hint-box');
    if (hintBtn && hintBox) {
        hintBtn.addEventListener('click', () => {
            const willShow = hintBox.hidden;
            hintBox.hidden = !willShow;
            hintBtn.innerHTML = willShow
                ? '<i class="fa-solid fa-lightbulb"></i> Hide Hint'
                : '<i class="fa-regular fa-lightbulb"></i> Show Hint';
            if (willShow) typesetMath(hintBox);
        });
    }

    // Wire Derivation accordion MathJax re-typeset on toggle
    const derivAcc = document.getElementById('derivation-accordion');
    if (derivAcc) {
        derivAcc.addEventListener('toggle', () => {
            if (derivAcc.open) typesetMath(document.getElementById('derivation-content'));
        });
    }

    // Wire Answer Checkers
    if (nightObj.answerType === 'mcq') {
        const mcqGrid = document.getElementById('checker-mcq-grid');
        mcqGrid?.querySelectorAll('.mcq-option-btn').forEach((btn) => {
            btn.addEventListener('click', () => {
                selectedMcqKey = btn.dataset.optKey;
                mcqGrid.querySelectorAll('.mcq-option-btn').forEach((b) => {
                    b.classList.remove('selected', 'incorrect');
                });
                btn.classList.add('selected');
            });
        });
        document.getElementById('btn-check-answer')?.addEventListener('click', () => verifyMcqAnswer(nightObj));
    } else {
        document.getElementById('checker-numeric-form')?.addEventListener('submit', (e) => {
            e.preventDefault();
            verifyNumericAnswer(nightObj);
        });
    }

    // Update prev/next door buttons
    updateModalNavButtons(nightObj);

    modal.classList.add('open');
    document.body.style.overflow = 'hidden';
    typesetMath(body);
}

function updateModalNavButtons(nightObj) {
    const prevBtn = document.getElementById('btn-modal-prev');
    const nextBtn = document.getElementById('btn-modal-next');
    const nowMs = Date.now();

    const prevNight = CHRISTMAS_2026_NIGHTS.find((n) => n.night === nightObj.night - 1);
    const nextNight = CHRISTMAS_2026_NIGHTS.find((n) => n.night === nightObj.night + 1);

    if (prevBtn) {
        const canPrev = Boolean(prevNight && isNightUnlocked(prevNight, nowMs, PREVIEW_ALL));
        prevBtn.disabled = !canPrev;
        prevBtn.onclick = canPrev ? () => openNightModal(prevNight) : null;
    }
    if (nextBtn) {
        const canNext = Boolean(nextNight && isNightUnlocked(nextNight, nowMs, PREVIEW_ALL));
        nextBtn.disabled = !canNext;
        nextBtn.onclick = canNext ? () => openNightModal(nextNight) : null;
    }
}

function closeNightModal() {
    const modal = document.getElementById('night-modal');
    if (modal) modal.classList.remove('open');
    document.body.style.overflow = '';
    activeNight = null;
}

async function handleCorrectSolve(nightObj) {
    const fb = document.getElementById('modal-feedback');
    if (fb) {
        fb.hidden = false;
        fb.innerHTML = `<div class="fb-correct"><i class="fa-solid fa-circle-check"></i> <strong>Correct (${escapeHtml(nightObj.answerDisplay)})!</strong> ${escapeHtml(nightObj.successNote)}</div>`;
    }

    const res = await markChristmasNightSolved(nightObj.id);
    if (res.ok) {
        renderDoorsGrid();
        renderProgressAndBadge(res.status);
        const derivAcc = document.getElementById('derivation-accordion');
        if (derivAcc && !derivAcc.open) {
            derivAcc.open = true;
            typesetMath(document.getElementById('derivation-content'));
        }
        if (!res.alreadySolved) {
            const count = res.status.solvedCount;
            if (count === 3 || count === 6 || count === 12) {
                showAdventToast(`Achievement Unlocked: ${res.status.earned.name}!`);
            } else {
                showAdventToast(`Night ${String(nightObj.night).padStart(2, '0')} solved (${count}/12)!`);
            }
        }
    }
}

async function verifyNumericAnswer(nightObj) {
    const inp = document.getElementById('numeric-answer-input');
    const fb = document.getElementById('modal-feedback');
    if (!inp || !fb) return;

    const val = parseNumericInput(inp.value);
    if (!Number.isFinite(val)) {
        fb.hidden = false;
        fb.innerHTML = `<div class="fb-error"><i class="fa-solid fa-triangle-exclamation"></i> Enter a numeric value in <strong>${escapeHtml(nightObj.unit)}</strong> (e.g. ${escapeHtml(nightObj.placeholder)}).</div>`;
        return;
    }

    const target = nightObj.answerValue;
    const tol = nightObj.tolerancePct || 0.02;
    const relErr = Math.abs(val - target) / Math.max(Math.abs(target), 1e-12);

    if (relErr <= tol) {
        await handleCorrectSolve(nightObj);
        return;
    }

    // Helpful physics coaching feedback (order-of-magnitude / unit check)
    let tip = 'Double-check your constants, intermediate rounding, or open the Hint below.';
    if (Math.sign(val) !== Math.sign(target) && Math.abs(Math.abs(val) - Math.abs(target)) / Math.abs(target) <= 0.05) {
        tip = 'Your magnitude looks very close—check the sign convention!';
    } else if (Math.abs(val / target - 10) < 0.8 || Math.abs(val / target - 0.1) < 0.02 || Math.abs(val / target - 1000) < 80 || Math.abs(val / target - 0.001) < 0.0002) {
        tip = `You appear to be off by a power-of-10 unit conversion—verify the target unit (${escapeHtml(nightObj.unit)}).`;
    } else if (relErr <= 0.08) {
        tip = 'Very close (within 8%)! Keep one extra significant figure during intermediate steps.';
    }

    fb.hidden = false;
    fb.innerHTML = `<div class="fb-error"><i class="fa-solid fa-xmark"></i> Not quite yet (${escapeHtml(String(val))} ${escapeHtml(nightObj.unit)}). ${tip}</div>`;
}

async function verifyMcqAnswer(nightObj) {
    const fb = document.getElementById('modal-feedback');
    const mcqGrid = document.getElementById('checker-mcq-grid');
    if (!fb) return;

    if (!selectedMcqKey) {
        fb.hidden = false;
        fb.innerHTML = '<div class="fb-error"><i class="fa-solid fa-circle-info"></i> Select one of the four options (A–D) first.</div>';
        return;
    }

    if (selectedMcqKey === nightObj.correctOption) {
        mcqGrid?.querySelectorAll('.mcq-option-btn').forEach((b) => {
            if (b.dataset.optKey === selectedMcqKey) b.classList.add('correct');
        });
        await handleCorrectSolve(nightObj);
    } else {
        mcqGrid?.querySelectorAll('.mcq-option-btn').forEach((b) => {
            if (b.dataset.optKey === selectedMcqKey) b.classList.add('incorrect');
        });
        fb.hidden = false;
        fb.innerHTML = '<div class="fb-error"><i class="fa-solid fa-xmark"></i> Not quite—check both the synodic period formula and how Earth overtakes Jupiter &amp; Saturn near opposition.</div>';
    }
}

/* =========================================================
   5. OFFSCREEN 1080x1350 PNG ACHIEVEMENT CARD GENERATOR
   ========================================================= */
function drawRoundedRect(c, x, y, w, h, r) {
    c.beginPath();
    c.moveTo(x + r, y);
    c.lineTo(x + w - r, y);
    c.quadraticCurveTo(x + w, y, x + w, y + r);
    c.lineTo(x + w, y + h - r);
    c.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    c.lineTo(x + r, y + h);
    c.quadraticCurveTo(x, y + h, x, y + h - r);
    c.lineTo(x, y + r);
    c.quadraticCurveTo(x, y, x + r, y);
    c.closePath();
}

function drawHexagon(c, cx, cy, radius) {
    c.beginPath();
    for (let i = 0; i < 6; i++) {
        const angle = (Math.PI / 3) * i - Math.PI / 2;
        const px = cx + radius * Math.cos(angle);
        const py = cy + radius * Math.sin(angle);
        if (i === 0) c.moveTo(px, py);
        else c.lineTo(px, py);
    }
    c.closePath();
}

async function generateAchievementCardPng() {
    if (document.fonts && document.fonts.ready) {
        await document.fonts.ready;
    }

    const status = getChristmasBadgeStatus();
    const { solvedCount, totalNights, earned, solvedSet } = status;
    const callsign = getOperatorDisplayName();

    const W = 1080;
    const H = 1350;
    const canvas = document.createElement('canvas');
    canvas.width = W;
    canvas.height = H;
    const c = canvas.getContext('2d');

    const accent = earned ? earned.color : '#35E6FF';
    const tierTitle = earned ? earned.name.toUpperCase() : 'WINTER OBSERVATORY EXPLORER';
    const tierTagline = earned ? earned.tagline : '12 Nights of Astrophysics · In Progress';

    // 1. Deep-space background
    c.fillStyle = '#0A0A0C';
    c.fillRect(0, 0, W, H);

    // Soft radial observatory glow
    const topGlow = c.createRadialGradient(W * 0.5, 420, 40, W * 0.5, 420, 560);
    topGlow.addColorStop(0, earned && earned.key === 'gold' ? 'rgba(255, 207, 92, 0.18)' : 'rgba(53, 230, 255, 0.16)');
    topGlow.addColorStop(0.55, 'rgba(179, 156, 208, 0.06)');
    topGlow.addColorStop(1, 'rgba(10, 10, 12, 0)');
    c.fillStyle = topGlow;
    c.fillRect(0, 0, W, H);

    // 2. Deterministic crisp starfield
    let seed = 20261221;
    const rand = () => {
        seed = (seed * 1664525 + 1013904223) % 4294967296;
        return seed / 4294967296;
    };
    for (let i = 0; i < 140; i++) {
        const sx = rand() * W;
        const sy = rand() * H;
        const sr = 0.7 + rand() * 1.8;
        const alpha = 0.15 + rand() * 0.55;
        c.fillStyle = rand() < 0.25 ? `rgba(127, 232, 255, ${alpha})` : `rgba(232, 248, 255, ${alpha})`;
        c.beginPath();
        c.arc(sx, sy, sr, 0, Math.PI * 2);
        c.fill();
    }

    // 3. Outer precision observatory frame
    drawRoundedRect(c, 48, 48, W - 96, H - 96, 36);
    c.fillStyle = 'rgba(16, 17, 21, 0.62)';
    c.fill();
    c.strokeStyle = 'rgba(255, 255, 255, 0.12)';
    c.lineWidth = 2;
    c.stroke();

    // Inner hairline accent
    drawRoundedRect(c, 64, 64, W - 128, H - 128, 28);
    c.strokeStyle = earned ? `${accent}44` : 'rgba(53, 230, 255, 0.2)';
    c.lineWidth = 1.5;
    c.stroke();

    // 4. Header Eyebrow & Brand
    c.textAlign = 'center';
    c.fillStyle = '#FFCF5C';
    c.font = '700 22px "Space Mono", monospace';
    c.fillText('SUPERNOVA GUIDE  ·  WINTER OBSERVATORY EDITION', W / 2, 140);

    c.fillStyle = '#8A94A6';
    c.font = '400 20px "Space Mono", monospace';
    c.fillText('WINTER SOLSTICE 2026  —  NEW YEAR 2027', W / 2, 178);

    // 5. Large Central Medallion & Astrolabe Reticle
    const cx = W / 2;
    const cy = 460;

    // Astrolabe rings
    c.save();
    c.strokeStyle = 'rgba(255, 255, 255, 0.08)';
    c.lineWidth = 1.5;
    c.beginPath();
    c.arc(cx, cy, 224, 0, Math.PI * 2);
    c.stroke();

    c.setLineDash([6, 8]);
    c.strokeStyle = `${accent}66`;
    c.beginPath();
    c.arc(cx, cy, 198, 0, Math.PI * 2);
    c.stroke();
    c.setLineDash([]);

    // Degree tick marks around outer circle
    for (let deg = 0; deg < 360; deg += 15) {
        const rad = (deg * Math.PI) / 180;
        const r1 = 216;
        const r2 = deg % 45 === 0 ? 232 : 224;
        c.strokeStyle = deg % 45 === 0 ? `${accent}AA` : 'rgba(255, 255, 255, 0.18)';
        c.lineWidth = deg % 45 === 0 ? 2.5 : 1.2;
        c.beginPath();
        c.moveTo(cx + r1 * Math.cos(rad), cy + r1 * Math.sin(rad));
        c.lineTo(cx + r2 * Math.cos(rad), cy + r2 * Math.sin(rad));
        c.stroke();
    }

    // Central Hexagonal Crest
    drawHexagon(c, cx, cy, 152);
    c.fillStyle = '#15161A';
    c.fill();
    c.strokeStyle = accent;
    c.lineWidth = 5;
    c.stroke();

    drawHexagon(c, cx, cy, 134);
    c.strokeStyle = `${accent}55`;
    c.lineWidth = 1.8;
    c.stroke();

    // Tier Emblem Geometry
    const tierKey = earned ? earned.key : 'locked';
    if (tierKey === 'gold') {
        // Supernova Solstice Starburst
        c.fillStyle = '#FFCF5C';
        c.beginPath();
        for (let i = 0; i < 8; i++) {
            const ang = (i * Math.PI) / 4 - Math.PI / 2;
            const r = i % 2 === 0 ? 96 : 26;
            const px = cx + r * Math.cos(ang);
            const py = cy + r * Math.sin(ang);
            if (i === 0) c.moveTo(px, py);
            else c.lineTo(px, py);
        }
        c.closePath();
        c.fill();

        c.strokeStyle = '#FFFFFF';
        c.lineWidth = 4;
        c.lineCap = 'round';
        for (let i = 0; i < 4; i++) {
            const ang = (i * Math.PI) / 2 + Math.PI / 4;
            c.beginPath();
            c.moveTo(cx + 22 * Math.cos(ang), cy + 22 * Math.sin(ang));
            c.lineTo(cx + 62 * Math.cos(ang), cy + 62 * Math.sin(ang));
            c.stroke();
        }
        c.fillStyle = '#0A0A0C';
        c.beginPath();
        c.arc(cx, cy, 18, 0, Math.PI * 2);
        c.fill();
        c.strokeStyle = '#FFFFFF';
        c.lineWidth = 4;
        c.stroke();
    } else if (tierKey === 'silver') {
        // Orion Constellation
        const pts = {
            betel: [cx - 52, cy - 64],
            bell: [cx + 48, cy - 52],
            alnit: [cx - 22, cy + 4],
            alnil: [cx, cy - 2],
            minta: [cx + 22, cy - 8],
            saiph: [cx - 46, cy + 60],
            rigel: [cx + 42, cy + 70]
        };
        c.strokeStyle = 'rgba(207, 232, 255, 0.65)';
        c.lineWidth = 3;
        c.beginPath();
        c.moveTo(...pts.betel); c.lineTo(...pts.bell); c.lineTo(...pts.minta);
        c.lineTo(...pts.rigel); c.lineTo(...pts.saiph); c.lineTo(...pts.alnit);
        c.closePath();
        c.stroke();

        c.strokeStyle = '#35E6FF';
        c.lineWidth = 4.5;
        c.beginPath();
        c.moveTo(...pts.alnit); c.lineTo(...pts.alnil); c.lineTo(...pts.minta);
        c.stroke();

        const stars = [
            [...pts.betel, 11, '#FFCF5C'],
            [...pts.bell, 8, '#CFE8FF'],
            [...pts.alnit, 9, '#FFFFFF'],
            [...pts.alnil, 9, '#FFFFFF'],
            [...pts.minta, 9, '#FFFFFF'],
            [...pts.saiph, 8, '#CFE8FF'],
            [...pts.rigel, 12, '#35E6FF']
        ];
        stars.forEach(([sx, sy, sr, col]) => {
            c.fillStyle = col;
            c.beginPath();
            c.arc(sx, sy, sr, 0, Math.PI * 2);
            c.fill();
        });
    } else {
        // Precision Crystalline Snowflake
        c.strokeStyle = accent;
        c.lineWidth = 6;
        c.lineCap = 'round';
        for (let i = 0; i < 6; i++) {
            const ang = (i * Math.PI) / 3 - Math.PI / 2;
            const ex = cx + 82 * Math.cos(ang);
            const ey = cy + 82 * Math.sin(ang);
            c.beginPath();
            c.moveTo(cx, cy);
            c.lineTo(ex, ey);
            c.stroke();

            // Side crystal chevrons
            const bx = cx + 54 * Math.cos(ang);
            const by = cy + 54 * Math.sin(ang);
            for (const dir of [-1, 1]) {
                const a2 = ang + dir * 0.65;
                c.lineWidth = 4;
                c.beginPath();
                c.moveTo(bx, by);
                c.lineTo(bx + 22 * Math.cos(a2), by + 22 * Math.sin(a2));
                c.stroke();
            }
            c.lineWidth = 6;
        }
        c.fillStyle = '#0A0A0C';
        c.beginPath();
        c.arc(cx, cy, 16, 0, Math.PI * 2);
        c.fill();
        c.strokeStyle = '#FFFFFF';
        c.lineWidth = 4;
        c.stroke();
    }
    c.restore();

    // 6. Tier Pill & Event Heading
    drawRoundedRect(c, cx - 270, 728, 540, 52, 26);
    c.fillStyle = `${accent}1F`;
    c.fill();
    c.strokeStyle = `${accent}88`;
    c.lineWidth = 2;
    c.stroke();

    c.fillStyle = accent;
    c.font = '700 22px "Space Mono", monospace';
    c.fillText(tierTitle, cx, 762);

    c.fillStyle = '#FFFFFF';
    c.font = '800 56px "Bricolage Grotesque", sans-serif';
    c.fillText(callsign, cx, 858);

    c.fillStyle = '#8A94A6';
    c.font = '500 26px "Inter", sans-serif';
    c.fillText(tierTagline, cx, 902);

    // 7. Score Card Box & 12 Night Star Pips
    drawRoundedRect(c, 128, 954, W - 256, 210, 22);
    c.fillStyle = '#15161A';
    c.fill();
    c.strokeStyle = 'rgba(255, 255, 255, 0.1)';
    c.lineWidth = 2;
    c.stroke();

    c.fillStyle = '#FFFFFF';
    c.font = '800 44px "Bricolage Grotesque", sans-serif';
    c.fillText(`${solvedCount} / ${totalNights} NIGHTS SOLVED`, cx, 1024);

    // 12 pips row
    const startX = 198;
    const stepX = (W - 396) / 11;
    const pipY = 1094;
    for (let i = 0; i < 12; i++) {
        const px = startX + i * stepX;
        const nightObj = CHRISTMAS_2026_NIGHTS[i];
        const isSolved = solvedSet.has(nightObj.id);

        c.beginPath();
        c.arc(px, pipY, isSolved ? 15 : 12, 0, Math.PI * 2);
        if (isSolved) {
            c.fillStyle = accent;
            c.fill();
            c.fillStyle = '#0A0A0C';
            c.font = '700 13px "Space Mono", monospace';
            c.fillText(String(i + 1), px, pipY + 5);
        } else {
            c.fillStyle = '#101115';
            c.fill();
            c.strokeStyle = 'rgba(255, 255, 255, 0.22)';
            c.lineWidth = 2;
            c.stroke();
            c.fillStyle = '#5E6778';
            c.font = '700 12px "Space Mono", monospace';
            c.fillText(String(i + 1), px, pipY + 4);
        }
    }

    // 8. Footer
    c.fillStyle = '#8A94A6';
    c.font = '700 20px "Space Mono", monospace';
    c.fillText('12 NIGHTS OF ASTROPHYSICS  ·  SUPERNOVA GUIDE', cx, 1244);

    return canvas;
}

async function handleDownloadAchievementCard() {
    const btn = document.getElementById('btn-download-card');
    const origHtml = btn ? btn.innerHTML : '';
    if (btn) {
        btn.disabled = true;
        btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Rendering 1080×1350 PNG...';
    }
    try {
        const canvas = await generateAchievementCardPng();
        const dataUrl = canvas.toDataURL('image/png');
        const link = document.createElement('a');
        link.download = 'supernova-winter-solstice-2026.png';
        link.href = dataUrl;
        document.body.appendChild(link);
        link.click();
        link.remove();
        showAdventToast('Downloaded 1080×1350 Achievement Card (PNG)!');
    } catch (err) {
        console.error('[Christmas] Card export error:', err);
        showAdventToast('Could not export card image. Please try again.');
    } finally {
        if (btn) {
            btn.disabled = false;
            btn.innerHTML = origHtml;
        }
    }
}

/* =========================================================
   6. TOAST & BOOTSTRAP
   ========================================================= */
let toastTimeout = null;
function showAdventToast(msg) {
    const el = document.getElementById('advent-toast');
    if (!el) return;
    el.textContent = msg;
    el.classList.add('visible');
    clearTimeout(toastTimeout);
    toastTimeout = setTimeout(() => el.classList.remove('visible'), 3400);
}

function initChristmasPage() {
    // Show subtle preview indicator if ?preview=all is active
    const previewBanner = document.getElementById('preview-mode-banner');
    if (previewBanner) {
        previewBanner.hidden = !PREVIEW_ALL;
    }

    const callsignInput = document.getElementById('card-callsign-input');
    if (callsignInput) {
        callsignInput.addEventListener('input', () => {
            callsignInput.dataset.userEdited = 'true';
        });
    }

    document.getElementById('btn-download-card')?.addEventListener('click', handleDownloadAchievementCard);

    // Modal close bindings
    const modal = document.getElementById('night-modal');
    document.getElementById('btn-modal-close')?.addEventListener('click', closeNightModal);
    modal?.addEventListener('click', (e) => {
        if (e.target === modal) closeNightModal();
    });
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && modal?.classList.contains('open')) {
            closeNightModal();
        }
    });

    renderDoorsGrid();
    renderProgressAndBadge();
    updateCountdownHeader();

    countdownTimerId = window.setInterval(updateCountdownHeader, 1000);

    // Sync with Firebase Auth / js/progress.js updates
    subscribeChristmasProgress((status) => {
        renderDoorsGrid();
        renderProgressAndBadge(status);
        if (activeNight) {
            updateModalNavButtons(activeNight);
        }
    });

    if (isAuthenticated()) {
        reconcileChristmasProgressWithCloud().then((status) => {
            renderDoorsGrid();
            renderProgressAndBadge(status);
        });
    }

    // Optional deep-link ?night=6
    const rawNightParam = Number(params.get('night'));
    if (rawNightParam >= 1 && rawNightParam <= 12) {
        const target = CHRISTMAS_2026_NIGHTS.find((n) => n.night === rawNightParam);
        if (target && isNightUnlocked(target, Date.now(), PREVIEW_ALL)) {
            openNightModal(target);
        }
    }
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initChristmasPage);
} else {
    initChristmasPage();
}
