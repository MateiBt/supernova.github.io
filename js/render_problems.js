// js/render_problems.js
import { USAAAO_PROBLEMS, TOTAL_PROBLEMS } from './data/usaaao_index.js';
import {
    isAuthenticated,
    isAuthReady,
    isProblemSolved,
    toggleProblemSolved,
    subscribeProgress,
    isGuestSampleProblem,
    recordGuestSampleView,
    hasReachedGuestProblemLimit,
    getGuestSampleCount,
    GUEST_SAMPLE_LIMIT
} from './progress.js';
import {
    triggerGuestLimitModal,
    renderGuestPreviewBar,
    triggerConfetti,
    showToast
} from './auth.js';

// Map each practice/*.html filename to its curriculum module code
const FILE_TO_MODULE = {
    'positional_celestial_mechanics': 'T1',
    'radiation_relativity': 'T2',
    'astronomical_instrumentation': 'T3',
    'stellar_parameters': 'T4',
    'stellar_structure': 'T5',
    'interstellar_medium': 'T6',
    'stellar_evolution': 'T7',
    'stellar_remnants': 'T8',
    'planetary_systems': 'T9',
    'galactic_structure': 'T10',
    'galactic_evolution': 'T11',
    'cosmology': 'T12',
    'data_methods_plotting': 'D1',
    'data_full_sets': 'D2',
    'obs_blind_map': 'O1',
    'obs_telescope': 'O2'
};

const currentFileKey = window.location.pathname.split('/').pop().replace('.html', '');
const activeModuleCode = FILE_TO_MODULE[currentFileKey] || null;

const ROUND_ORDER_ASC = {
    'Practice Round': 0,
    'First Round': 1,
    'NAO / Second Round': 2
};

// Unified registry (js/data/usaaao_index.js). Keep the historical oldest-year-first
// display order on module pages; Array#sort is stable so paper order is preserved.
const rawProblems = [...USAAAO_PROBLEMS].sort((a, b) =>
    (a.year - b.year) || ((ROUND_ORDER_ASC[a.round] ?? 9) - (ROUND_ORDER_ASC[b.round] ?? 9))
);

function isNaoProblem(problem) {
    return problem && (problem.round === 'NAO / Second Round' || problem.format === 'free-response');
}

function buildSourceBadgeHtml(problem) {
    if (isNaoProblem(problem)) {
        const formatLabel = problem.format === 'mcq' ? 'MCQ' : 'Free-Response';
        return `<span class="source-badge round-badge-nao">${problem.id} · USAAAO NAO · ${problem.year} · ${formatLabel}</span>`;
    }
    return `<span class="source-badge">${problem.id} / ${problem.competition} ${problem.year}</span>`;
}

// Filter problems for the current module page (defaults untagged legacy problems to T1)
const allProblems = activeModuleCode
    ? rawProblems.filter(p => (p.module || 'T1') === activeModuleCode)
    : rawProblems;

let currentPage = 1;
const itemsPerPage = 5;
let filteredProblems = [...allProblems];
let autoLimitPrompted = false;

// Automatically synchronize the sidebar across all practice/*.html pages
function syncPracticeSidebar() {
    const sidebar = document.querySelector('aside.sidebar');
    if (!sidebar || sidebar.dataset.layoutManaged === 'true' || sidebar.hasAttribute('data-layout-mount')) return;
    // practice/*.html now ship the unified sidebar statically; only rebuild legacy markup.
    if (sidebar.querySelector('#btn-logout') && sidebar.querySelector('a[href="../competitions.html"]')) return;
    sidebar.style.overflowY = 'auto';
    sidebar.innerHTML = `
        <button type="button" class="sidebar-close-btn" aria-label="Close navigation menu"><i class="fa-solid fa-xmark"></i></button>
        <a href="../dashboard.html" class="brand" style="margin-bottom: 32px;">
            <img src="../assets/img/supernova_logo.png" alt="Supernova Logo">
            <span>SUPERNOVA<br>GUIDE</span>
        </a>
        
        <div class="menu-label" style="font-size: 0.68rem; margin: 18px 0 8px 8px;">Menu</div>
        <ul class="nav-menu">
            <li><a href="../dashboard.html" class="nav-item"><i class="fa-solid fa-border-all"></i> Dashboard</a></li>
            <li><a href="../challenges.html" class="nav-item"><i class="fa-solid fa-clock-rotate-left"></i> POTD · POTW · POTM</a></li>
            <li><a href="../planetarium.html" class="nav-item"><i class="fa-solid fa-satellite-dish"></i> Planetarium</a></li>
            <li><a href="../problems.html" class="nav-item active"><i class="fa-solid fa-rocket"></i> Study &amp; Practice</a></li>
            <li><a href="../courses.html" class="nav-item"><i class="fa-solid fa-circle-play"></i> Supernova Courses</a></li>
            <li><a href="../competitions.html" class="nav-item"><i class="fa-solid fa-trophy"></i> Competitions</a></li>
        </ul>

        <div class="menu-label" style="font-size: 0.68rem; margin: 18px 0 8px 8px;">Tools &amp; Analytics</div>
        <ul class="nav-menu">
            <li><a href="../analytics.html" class="nav-item"><i class="fa-solid fa-chart-simple"></i> Analytics</a></li>
            <li><a href="../tools.html" class="nav-item"><i class="fa-solid fa-calculator"></i> Formula &amp; Tools</a></li>
            <li><a href="../notebook.html" class="nav-item"><i class="fa-solid fa-book-open"></i> Mistake Notebook</a></li>
            <li><a href="../resources.html" class="nav-item"><i class="fa-solid fa-book-atlas"></i> External Library</a></li>
        </ul>
        
        <div class="menu-label" style="font-size: 0.68rem; margin: 18px 0 8px 8px;">General</div>
        <ul class="nav-menu">
            <li><a href="../profile.html" class="nav-item"><i class="fa-solid fa-gear"></i> Settings</a></li>
            <li><a href="../community.html" class="nav-item"><i class="fa-solid fa-users"></i> Community</a></li>
            <li><a href="#" class="nav-item" id="btn-logout"><i class="fa-solid fa-arrow-right-from-bracket"></i> Logout</a></li>
        </ul>
    `;
}

function normalizeDiagramHtml(html) {
    if (!html) return '';
    return html
        .replace(/src=(["'])assets\//g, 'src=$1../assets/')
        .replace(/(USAAAO_\d{4}\/Q[\d-]+_USAAAO_\d{4})\.png(?=["'])/gi, '$1.jpeg');
}

function getGuestBarHost() {
    const main = document.querySelector('.dashboard-main');
    if (main) {
        let slot = document.getElementById('guest-preview-bar-slot');
        if (!slot) {
            slot = document.createElement('div');
            slot.id = 'guest-preview-bar-slot';
            const hero = main.querySelector('.module-hero');
            if (hero && hero.nextSibling) {
                main.insertBefore(slot, hero.nextSibling);
            } else {
                main.prepend(slot);
            }
        }
        return slot;
    }
    return document.querySelector('.problem-section');
}

function renderGuestBar() {
    const host = getGuestBarHost();
    if (!host) return;
    renderGuestPreviewBar(host, {
        contextLabel: activeModuleCode ? `Module ${activeModuleCode}` : 'Practice Archive'
    });
}

function typesetMath(el) {
    if (!el) return;
    const run = () => {
        if (!window.MathJax || typeof window.MathJax.typesetPromise !== 'function') return;
        if (typeof window.MathJax.typesetClear === 'function') {
            window.MathJax.typesetClear([el]);
        }
        window.MathJax.typesetPromise([el]).catch((err) => console.log('MathJax error: ', err));
    };
    if (window.MathJax && window.MathJax.startup && window.MathJax.startup.promise) {
        window.MathJax.startup.promise.then(run).catch(() => {});
    } else if (window.MathJax && typeof window.MathJax.typesetPromise === 'function') {
        run();
    } else {
        const mjScript = document.getElementById('MathJax-script');
        if (mjScript) {
            mjScript.addEventListener('load', () => {
                if (window.MathJax && window.MathJax.startup && window.MathJax.startup.promise) {
                    window.MathJax.startup.promise.then(run).catch(() => {});
                } else {
                    run();
                }
            }, { once: true });
        }
    }
}

function buildAuthenticatedCard(problem) {
    const solved = isProblemSolved(problem.uniqueId);
    const solveBtnClass = solved ? 'solve-btn solved' : 'solve-btn';
    const solveBtnIcon = solved ? 'fas fa-check-circle' : 'far fa-circle';
    const solveBtnText = solved ? 'Solved' : 'Mark as Solved';

    const card = document.createElement('div');
    card.className = isNaoProblem(problem) ? 'problem-card nao-card' : 'problem-card';

    card.innerHTML = `
        <div class="card-header-badges">
            ${buildSourceBadgeHtml(problem)}
            <span class="diff-badge diff-${problem.difficultyClass}"><i class="fas fa-${problem.icon}"></i> Diff: ${problem.difficultyText}</span>
        </div>
        <div class="problem-text">
            <strong>${problem.title}</strong>
            ${normalizeDiagramHtml(problem.description)}
        </div>
        <div style="text-align: right; margin-bottom: 20px;">
            <button id="btn-${problem.uniqueId}" onclick="window.handleProblemSolved('${problem.uniqueId}')" class="${solveBtnClass}">
                <i class="${solveBtnIcon}"></i> ${solveBtnText}
            </button>
        </div>
        <details>
            <summary>${isNaoProblem(problem) ? 'View Official Step-by-Step Solution' : 'View Solution'}</summary>
            <div class="solution-box">
                ${normalizeDiagramHtml(problem.solutionHtml)}
            </div>
        </details>
    `;

    const detailsEl = card.querySelector('details');
    if (detailsEl) {
        detailsEl.addEventListener('toggle', () => {
            if (detailsEl.open) {
                typesetMath(detailsEl);
            }
        });
    }

    return card;
}

function buildGuestUnlockedSampleCard(problem) {
    const card = document.createElement('div');
    card.className = isNaoProblem(problem) ? 'problem-card nao-card' : 'problem-card';
    card.dataset.guestSample = problem.uniqueId;

    card.innerHTML = `
        <div class="card-header-badges">
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                ${buildSourceBadgeHtml(problem)}
                <span class="sn-guest-badge"><i class="fa-solid fa-unlock"></i> Guest Sample Unlocked</span>
            </div>
            <span class="diff-badge diff-${problem.difficultyClass}"><i class="fas fa-${problem.icon}"></i> Diff: ${problem.difficultyText}</span>
        </div>
        <div class="problem-text">
            <strong>${problem.title}</strong>
            ${normalizeDiagramHtml(problem.description)}
        </div>
        <div style="text-align: right; margin-bottom: 14px;">
            <button type="button" class="solve-btn" data-guest-lock="progress">
                <i class="fa-solid fa-lock"></i> Sign In to Track Progress
            </button>
        </div>
        <div class="sn-guest-solution-lock" data-guest-lock-box="solution">
            <div class="sn-guest-lock-text">
                <strong><i class="fa-solid fa-lock"></i> Full LaTeX Solution Locked</strong>
                <span>Sign in or create a free account to unlock worked solutions, save mistakes to your Notebook, and sync progress across devices.</span>
            </div>
            <button type="button" class="sn-guest-lock-btn" data-guest-lock="solution">
                <i class="fa-solid fa-right-to-bracket"></i> Sign In for Solution
            </button>
        </div>
    `;

    card.querySelectorAll('[data-guest-lock]').forEach((btn) => {
        btn.addEventListener('click', () => {
            triggerGuestLimitModal({ context: btn.dataset.guestLock || 'solution', mode: 'signup' });
        });
    });

    return card;
}

function buildGuestLockedProblemCard(problem) {
    const card = document.createElement('div');
    card.className = isNaoProblem(problem)
        ? 'problem-card nao-card sn-problem-locked'
        : 'problem-card sn-problem-locked';
    card.dataset.guestLocked = problem.uniqueId;

    // Anti-abuse: do NOT inject problem.description or problem.solutionHtml into the DOM for guests.
    const count = getGuestSampleCount();
    const limitReached = hasReachedGuestProblemLimit();
    const lockMsg = limitReached
        ? `Guest Preview limit reached (${count}/${GUEST_SAMPLE_LIMIT}). Sign in to unlock all ${TOTAL_PROBLEMS} problems and full LaTeX solutions.`
        : `This problem is locked in Guest Preview (${count}/${GUEST_SAMPLE_LIMIT} samples viewed). Sign in for instant access to the full problem bank.`;

    card.innerHTML = `
        <div class="card-header-badges">
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                ${buildSourceBadgeHtml(problem)}
                <span class="sn-locked-badge"><i class="fa-solid fa-lock"></i> Sign In Required</span>
            </div>
            <span class="diff-badge diff-${problem.difficultyClass}"><i class="fas fa-${problem.icon}"></i> Diff: ${problem.difficultyText}</span>
        </div>
        <div class="problem-text" style="margin-bottom: 10px;">
            <strong>${problem.title}</strong>
        </div>
        <div class="sn-guest-card-lock">
            <div class="sn-guest-lock-text">
                <strong><i class="fa-solid fa-key"></i> Problem Statement &amp; Solution Locked</strong>
                <span>${lockMsg}</span>
            </div>
            <button type="button" class="sn-guest-lock-btn" data-guest-lock="locked_problem">
                <i class="fa-solid fa-right-to-bracket"></i> Unlock Problem
            </button>
        </div>
    `;

    const unlockBtn = card.querySelector('[data-guest-lock]');
    if (unlockBtn) {
        unlockBtn.addEventListener('click', () => {
            triggerGuestLimitModal({ context: 'locked_problem', mode: 'signup' });
        });
    }

    return card;
}

function renderPage() {
    const container = document.getElementById('problems-container');
    if (!container) return;

    const authed = isAuthenticated();

    // Record view if guest lands on a module containing a whitelisted sample problem
    if (!authed && isAuthReady()) {
        const moduleSample = allProblems.find((p) => isGuestSampleProblem(p.uniqueId));
        if (moduleSample) {
            const beforeCount = getGuestSampleCount();
            recordGuestSampleView(moduleSample.uniqueId);
            if (getGuestSampleCount() !== beforeCount) {
                // recordGuestSampleView triggered subscribeProgress -> applyFilters -> renderPage
                return;
            }
        }
    }

    renderGuestBar();

    // If this module has no problems indexed yet, keep the "Problem Set In Calibration" empty state
    if (allProblems.length === 0) return;

    container.innerHTML = '';

    const startIndex = (currentPage - 1) * itemsPerPage;
    const endIndex = startIndex + itemsPerPage;
    const problemsToRender = filteredProblems.slice(startIndex, endIndex);

    problemsToRender.forEach((problem) => {
        if (authed) {
            container.appendChild(buildAuthenticatedCard(problem));
        } else if (isGuestSampleProblem(problem.uniqueId)) {
            container.appendChild(buildGuestUnlockedSampleCard(problem));
        } else {
            container.appendChild(buildGuestLockedProblemCard(problem));
        }
    });

    typesetMath(container);

    renderPaginationControls();

    // If guest already used all 3/3 samples and navigates to a fully locked module, prompt cleanly once
    if (!authed && isAuthReady() && hasReachedGuestProblemLimit() && !autoLimitPrompted) {
        const hasUnlockedHere = allProblems.some((p) => isGuestSampleProblem(p.uniqueId));
        if (!hasUnlockedHere) {
            autoLimitPrompted = true;
            triggerGuestLimitModal({ context: 'locked_problem', mode: 'signup' });
        }
    }
}

function renderPaginationControls() {
    const container = document.getElementById('paginationContainer');
    if (!container) return;
    container.innerHTML = '';

    const totalPages = Math.ceil(filteredProblems.length / itemsPerPage);
    if (totalPages <= 1) return;

    const goToPage = (target) => {
        if (target < 1 || target > totalPages || target === currentPage) return;
        if (!isAuthenticated() && target > 1) {
            triggerGuestLimitModal({ context: 'locked_problem', mode: 'signup' });
            return;
        }
        currentPage = target;
        renderPage();
        const mainEl = document.querySelector('.dashboard-main');
        if (mainEl) {
            mainEl.scrollTo({ top: 0, behavior: 'smooth' });
        } else {
            const section = document.querySelector('.problem-section');
            if (section) {
                window.scrollTo({
                    top: section.offsetTop - 120,
                    behavior: 'smooth'
                });
            }
        }
    };

    const makeBtn = (label, page, { active = false, disabled = false, ariaLabel = '' } = {}) => {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'page-btn' + (active ? ' active' : '');
        btn.textContent = label;
        if (ariaLabel) btn.setAttribute('aria-label', ariaLabel);
        if (disabled) {
            btn.disabled = true;
            btn.style.opacity = '0.4';
            btn.style.cursor = 'not-allowed';
        } else {
            btn.onclick = () => goToPage(page);
        }
        return btn;
    };

    const items = [];
    if (totalPages <= 9) {
        for (let i = 1; i <= totalPages; i++) items.push(i);
    } else {
        items.push(1);
        const start = Math.max(2, currentPage - 2);
        const end = Math.min(totalPages - 1, currentPage + 2);
        if (start > 2) items.push('...');
        for (let i = start; i <= end; i++) items.push(i);
        if (end < totalPages - 1) items.push('...');
        items.push(totalPages);
    }

    if (totalPages > 9) {
        container.appendChild(makeBtn('‹', currentPage - 1, { disabled: currentPage === 1, ariaLabel: 'Previous page' }));
    }

    for (const item of items) {
        if (item === '...') {
            const span = document.createElement('span');
            span.className = 'page-ellipsis';
            span.textContent = '…';
            span.setAttribute('aria-hidden', 'true');
            container.appendChild(span);
        } else {
            container.appendChild(makeBtn(String(item), item, { active: item === currentPage }));
        }
    }

    if (totalPages > 9) {
        container.appendChild(makeBtn('›', currentPage + 1, { disabled: currentPage === totalPages, ariaLabel: 'Next page' }));
    }
}

function mountRoundFilter() {
    if (document.getElementById('roundFilter')) return;
    const filtersBox = document.querySelector('.filters-container');
    if (!filtersBox) return;

    const group = document.createElement('div');
    group.className = 'filter-group';
    group.innerHTML = `
        <label class="filter-label" for="roundFilter">Exam Round</label>
        <select id="roundFilter" class="filter-select">
            <option value="all">All Rounds</option>
            <option value="first">First Round (MCQ)</option>
            <option value="nao">NAO / Second Round (Free-Response)</option>
        </select>
    `;

    const searchInput = document.getElementById('searchFilter');
    const searchGroup = searchInput ? searchInput.closest('.filter-group') : null;
    if (searchGroup && searchGroup.parentElement === filtersBox) {
        searchGroup.insertAdjacentElement('afterend', group);
    } else {
        filtersBox.appendChild(group);
    }
}

window.applyFilters = function(resetPage = false) {
    if (allProblems.length === 0) {
        renderGuestBar();
        return;
    }

    const searchInput = document.getElementById('searchFilter');
    const roundInput = document.getElementById('roundFilter');
    const diffInput = document.getElementById('diffFilter');
    const statusInput = document.getElementById('statusFilter');

    const searchVal = searchInput ? searchInput.value.toLowerCase() : '';
    const roundVal = roundInput ? roundInput.value : 'all';
    const diffVal = diffInput ? diffInput.value : 'all';
    const statusVal = statusInput ? statusInput.value : 'all';

    const authed = isAuthenticated();

    filteredProblems = allProblems.filter((problem) => {
        const searchableDesc = (authed || isGuestSampleProblem(problem.uniqueId))
            ? problem.description
            : '';
        const textToSearch = `${problem.id} ${problem.competition} ${problem.year} ${problem.round || ''} ${problem.format || ''} ${problem.title} ${searchableDesc}`.toLowerCase();
        const matchSearch = textToSearch.includes(searchVal);

        let matchRound = false;
        if (roundVal === 'all') {
            matchRound = true;
        } else if (roundVal === 'nao') {
            matchRound = isNaoProblem(problem);
        } else if (roundVal === 'first') {
            matchRound = !isNaoProblem(problem);
        }

        let matchDiff = false;
        if (diffVal === 'all') {
            matchDiff = true;
        } else if (problem.difficultyClass === diffVal) {
            matchDiff = true;
        }

        const solved = isProblemSolved(problem.uniqueId);
        let matchStatus = false;
        if (statusVal === 'all') {
            matchStatus = true;
        } else if (statusVal === 'solved' && solved) {
            matchStatus = true;
        } else if (statusVal === 'unsolved' && !solved) {
            matchStatus = true;
        }

        return matchSearch && matchRound && matchDiff && matchStatus;
    });

    // Pin whitelisted guest sample problem first for unauthenticated visitors
    if (!authed) {
        filteredProblems.sort((a, b) => {
            const aSample = isGuestSampleProblem(a.uniqueId) ? 0 : 1;
            const bSample = isGuestSampleProblem(b.uniqueId) ? 0 : 1;
            return aSample - bSample;
        });
    }

    const noResultsMsg = document.getElementById('noResultsMsg');
    if (filteredProblems.length === 0) {
        renderGuestBar();
        if (noResultsMsg) noResultsMsg.style.display = 'flex';
        const probBox = document.getElementById('problems-container');
        const pagBox = document.getElementById('paginationContainer');
        if (probBox) probBox.innerHTML = '';
        if (pagBox) pagBox.innerHTML = '';
    } else {
        if (noResultsMsg) noResultsMsg.style.display = 'none';
        const totalPages = Math.max(1, Math.ceil(filteredProblems.length / itemsPerPage));
        if (resetPage === true) {
            currentPage = 1;
        } else if (currentPage > totalPages) {
            currentPage = totalPages;
        }
        renderPage();
    }
};

window.handleProblemSolved = async function(uniqueId) {
    if (!isAuthenticated()) {
        triggerGuestLimitModal({ context: 'progress', mode: 'signup' });
        return;
    }

    const res = await toggleProblemSolved(uniqueId);
    if (!res.ok) {
        if (res.reason === 'auth_required') {
            triggerGuestLimitModal({ context: 'progress', mode: 'signup' });
        }
        return;
    }

    if (res.solved) {
        triggerConfetti();
        showToast('Problem solved! Synced to cloud.');
    } else {
        showToast('Problem unmarked.');
    }

    // Pass false so currentPage is preserved!
    window.applyFilters(false);
};

function ensureSvgDiagramStyles() {
    if (document.getElementById('sn-svg-diagram-styles')) return;
    const style = document.createElement('style');
    style.id = 'sn-svg-diagram-styles';
    style.textContent = `
        img.user-diagram[src$=".svg"],
        .problem-text img[src$=".svg"],
        .solution-box img[src$=".svg"] {
            display: block !important;
            width: 100% !important;
            max-width: 780px !important;
            height: auto !important;
            aspect-ratio: auto !important;
            object-fit: contain !important;
            background: #FFFFFF !important;
            padding: 8px !important;
            box-sizing: border-box !important;
            border: 1px solid rgba(255, 255, 255, 0.14) !important;
            border-radius: 12px !important;
            box-shadow: 0 6px 24px rgba(0, 0, 0, 0.32) !important;
            margin: 18px auto !important;
        }
        #imageModal img.svg-modal-img {
            background: #FFFFFF !important;
            padding: 12px !important;
            box-sizing: border-box !important;
            width: min(90vw, 1080px) !important;
            height: auto !important;
            max-height: 90vh !important;
            aspect-ratio: auto !important;
        }
    `;
    document.head.appendChild(style);
}

window.openImageModal = function(element) {
    const modal = document.getElementById("imageModal");
    const modalImg = document.getElementById("img01");
    if (!modal || !modalImg || !element) return;
    modal.style.display = "flex";
    modal.style.alignItems = "center";
    modal.style.justifyContent = "center";
    modalImg.src = element.src;
    modalImg.alt = element.alt || "Enlarged diagram";
    const isSvg = /\.svg(?:$|[?#])/i.test(element.src || "");
    modalImg.classList.toggle("svg-modal-img", isSvg);
    modalImg.style.background = "";
    modalImg.style.padding = "";
};

window.closeImageModal = function() {
    const modal = document.getElementById("imageModal");
    if (modal) modal.style.display = "none";
};

document.addEventListener('keydown', function(event) {
    if (event.key === "Escape") {
        window.closeImageModal();
    }
});

function init() {
    ensureSvgDiagramStyles();
    syncPracticeSidebar();
    mountRoundFilter();

    const sEl = document.getElementById('searchFilter');
    const rEl = document.getElementById('roundFilter');
    const dEl = document.getElementById('diffFilter');
    const stEl = document.getElementById('statusFilter');

    if (sEl) sEl.addEventListener('keyup', () => window.applyFilters(true));
    if (rEl) rEl.addEventListener('change', () => window.applyFilters(true));
    if (dEl) dEl.addEventListener('change', () => window.applyFilters(true));
    if (stEl) stEl.addEventListener('change', () => window.applyFilters(true));

    window.applyFilters(true);
}

subscribeProgress(() => {
    window.applyFilters(false);
});

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}