// js/christmas_theme.js
// Supernova Guide — "Winter Observatory Edition" Seasonal Layer
// Automatically active between Dec 21, 2026 00:00:00 UTC and Jan 7, 2027 23:59:59 UTC
// (with ?winter=1 / ?winter=0 URL overrides for testing anytime).
// Renders a lightweight, non-blocking starlight snowfall canvas and wires one-click
// winter toggle pills persisted in localStorage under `sng_winter_mode`.

export const WINTER_START_UTC = Date.UTC(2026, 11, 21, 0, 0, 0);    // 2026-12-21T00:00:00Z
export const WINTER_END_UTC = Date.UTC(2027, 0, 7, 23, 59, 59);     // 2027-01-07T23:59:59Z
export const WINTER_STORAGE_KEY = 'sng_winter_mode';

let initialized = false;
let snowActive = false;
let rafId = null;
let canvasEl = null;
let ctx = null;
let particles = [];
let lastFrameTime = 0;
let isPlanetariumPage = false;
let isDrillPaused = false;

const toggleButtons = new Set();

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
        // Ignore storage restrictions
    }
}

function getWinterUrlOverride() {
    if (typeof window === 'undefined') return null;
    try {
        const val = new URLSearchParams(window.location.search).get('winter');
        if (val === '1' || val === 'true') return true;
        if (val === '0' || val === 'false') return false;
    } catch {
        // Ignore malformed URL params
    }
    return null;
}

export function isWinterSeasonActive(nowMs = Date.now()) {
    const override = getWinterUrlOverride();
    if (override !== null) return override;
    return nowMs >= WINTER_START_UTC && nowMs <= WINTER_END_UTC;
}

export function isChristmasHubPage() {
    if (typeof window === 'undefined') return false;
    const clean = (window.location.pathname || '').split(/[?#]/)[0];
    return clean.split('/').pop().toLowerCase() === 'christmas.html';
}

function prefersReducedMotion() {
    if (typeof window === 'undefined' || !window.matchMedia) return false;
    return window.matchMedia('(prefers-reduced-motion: reduce)').matches;
}

export function getWinterSnowEnabled() {
    const saved = safeStorageGet(WINTER_STORAGE_KEY);
    if (saved === 'on') return true;
    if (saved === 'off') return false;
    return !prefersReducedMotion();
}

function resolvePrefix(explicitPrefix) {
    if (typeof explicitPrefix === 'string') return explicitPrefix;
    if (typeof window === 'undefined') return '';
    return /\/(practice|handouts)\//i.test(window.location.pathname || '') ? '../' : '';
}

function injectChristmasStylesheet(prefix) {
    if (document.getElementById('sng-christmas-css')) return;
    const existing = Array.from(document.querySelectorAll('link[rel="stylesheet"]'))
        .some((lnk) => /(^|\/)christmas\.css([?#]|$)/i.test(lnk.getAttribute('href') || ''));
    if (existing) return;

    const link = document.createElement('link');
    link.id = 'sng-christmas-css';
    link.rel = 'stylesheet';
    link.href = `${prefix}css/christmas.css`;
    document.head.appendChild(link);
}

/* =========================================================
   LIGHTWEIGHT STARLIGHT SNOWFALL CANVAS
   ========================================================= */
function computeParticleCount() {
    const width = window.innerWidth || 1280;
    if (isPlanetariumPage) {
        return width <= 800 ? 18 : 26;
    }
    return width <= 800 ? 32 : 52;
}

function createParticle(width, height, randomY = false) {
    const isGlint = Math.random() < 0.24;
    const depth = 0.45 + Math.random() * 0.75;
    return {
        x: Math.random() * width,
        y: randomY ? Math.random() * height : -10 - Math.random() * 40,
        r: isGlint ? (1.1 + Math.random() * 1.4) : (0.9 + Math.random() * 1.7 * depth),
        vy: (12 + Math.random() * 20) * depth,
        vx: -4 + Math.random() * 11,
        swayAmp: 6 + Math.random() * 14,
        swayFreq: 0.35 + Math.random() * 0.65,
        phase: Math.random() * Math.PI * 2,
        alpha: isPlanetariumPage
            ? (0.12 + Math.random() * 0.22)
            : (0.16 + Math.random() * 0.34),
        tint: Math.random() < 0.38 ? '#7FE8FF' : '#E8F8FF',
        isGlint
    };
}

function resizeSnowCanvas() {
    if (!canvasEl || !ctx) return;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const width = window.innerWidth || 1280;
    const height = window.innerHeight || 720;
    canvasEl.width = Math.floor(width * dpr);
    canvasEl.height = Math.floor(height * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    const targetCount = computeParticleCount();
    if (particles.length === 0) {
        for (let i = 0; i < targetCount; i++) {
            particles.push(createParticle(width, height, true));
        }
    } else if (particles.length < targetCount) {
        while (particles.length < targetCount) {
            particles.push(createParticle(width, height, true));
        }
    } else if (particles.length > targetCount) {
        particles.length = targetCount;
    }
}

function drawCrystal(c, p) {
    c.save();
    c.globalAlpha = p.alpha;
    c.fillStyle = p.tint;

    if (p.isGlint) {
        // Crisp 4-point starlight crystal glint
        const arm = p.r * 2.1;
        c.strokeStyle = p.tint;
        c.lineWidth = 0.8;
        c.beginPath();
        c.moveTo(p.x - arm, p.y);
        c.lineTo(p.x + arm, p.y);
        c.moveTo(p.x, p.y - arm);
        c.lineTo(p.x, p.y + arm);
        c.stroke();

        c.beginPath();
        c.arc(p.x, p.y, p.r * 0.72, 0, Math.PI * 2);
        c.fill();
    } else {
        c.beginPath();
        c.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        c.fill();
    }
    c.restore();
}

function stepSnow(now) {
    if (!snowActive || document.hidden || isDrillPaused) {
        rafId = null;
        return;
    }
    if (!ctx || !canvasEl) {
        rafId = null;
        return;
    }

    const dt = lastFrameTime ? Math.min(0.05, Math.max(0.001, (now - lastFrameTime) / 1000)) : 0.016;
    lastFrameTime = now;

    const width = window.innerWidth || 1280;
    const height = window.innerHeight || 720;
    const tSec = now * 0.001;

    ctx.clearRect(0, 0, width, height);

    for (let i = 0; i < particles.length; i++) {
        const p = particles[i];
        p.y += p.vy * dt;
        p.x += (p.vx + Math.sin(tSec * p.swayFreq + p.phase) * p.swayAmp) * dt;

        if (p.y > height + 14) {
            particles[i] = createParticle(width, height, false);
            continue;
        }
        if (p.x < -16) p.x = width + 14;
        else if (p.x > width + 16) p.x = -14;

        drawCrystal(ctx, p);
    }

    rafId = window.requestAnimationFrame(stepSnow);
}

function startSnowLoop() {
    if (!canvasEl) {
        canvasEl = document.createElement('canvas');
        canvasEl.id = 'sng-winter-snow';
        canvasEl.setAttribute('aria-hidden', 'true');
        document.body.appendChild(canvasEl);
        ctx = canvasEl.getContext('2d');
        resizeSnowCanvas();
    }
    if (!rafId && snowActive && !document.hidden && !isDrillPaused) {
        lastFrameTime = 0;
        rafId = window.requestAnimationFrame(stepSnow);
    }
}

function stopSnowLoop(clearCanvas = false) {
    if (rafId) {
        window.cancelAnimationFrame(rafId);
        rafId = null;
    }
    if (clearCanvas && ctx && canvasEl) {
        ctx.clearRect(0, 0, window.innerWidth || 1280, window.innerHeight || 720);
    }
}

function syncToggleButtonsUI() {
    document.body.dataset.winterSnow = snowActive ? 'on' : 'off';
    toggleButtons.forEach((btn) => {
        if (!btn.isConnected) {
            toggleButtons.delete(btn);
            return;
        }
        btn.setAttribute('aria-pressed', String(snowActive));
        btn.title = snowActive ? 'Turn off Winter Starlight Snowfall' : 'Turn on Winter Starlight Snowfall';
        const stateEl = btn.querySelector('.sng-winter-state');
        if (stateEl) {
            stateEl.textContent = snowActive ? 'ON' : 'OFF';
        }
    });
}

export function setWinterSnowEnabled(enabled, { persist = true } = {}) {
    snowActive = Boolean(enabled);
    if (persist) {
        safeStorageSet(WINTER_STORAGE_KEY, snowActive ? 'on' : 'off');
    }
    syncToggleButtonsUI();
    if (snowActive) {
        startSnowLoop();
    } else {
        stopSnowLoop(true);
    }
}

function handleToggleClick() {
    setWinterSnowEnabled(!snowActive, { persist: true });
}

/* =========================================================
   UI MOUNTS: SIDEBAR, MOBILE TOPBAR, LANDING & PLANETARIUM
   ========================================================= */
function mountSidebarToggle(sidebar) {
    if (!sidebar || sidebar.querySelector('.sng-winter-footer')) return;
    if (sidebar.hasAttribute('data-layout-mount') && sidebar.dataset.layoutRendered !== 'true') return;
    const wrap = document.createElement('div');
    wrap.className = 'sng-winter-footer';

    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'sng-winter-toggle';
    btn.id = 'sng-winter-toggle-sidebar';
    btn.setAttribute('aria-label', 'Toggle winter snowfall overlay');
    btn.innerHTML = `
        <span class="sng-winter-glyph" aria-hidden="true">❄</span>
        <span class="sng-winter-toggle-text">Winter Snow</span>
        <span class="sng-winter-state">${snowActive ? 'ON' : 'OFF'}</span>
    `;
    btn.addEventListener('click', handleToggleClick);
    wrap.appendChild(btn);
    sidebar.appendChild(wrap);
    toggleButtons.add(btn);
}

function mountMobileTopbarToggle(topbar) {
    if (!topbar || topbar.querySelector('#sng-winter-toggle-mobile')) return;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'sng-winter-icon-btn';
    btn.id = 'sng-winter-toggle-mobile';
    btn.setAttribute('aria-label', 'Toggle winter snowfall overlay');
    btn.innerHTML = '<span aria-hidden="true">❄</span>';
    btn.addEventListener('click', handleToggleClick);

    const qsBtn = topbar.querySelector('.qs-mobile-btn');
    const menuBtn = topbar.querySelector('.mobile-menu-toggle');
    if (qsBtn) {
        // Place right before the quick-search button while preserving right-aligned flex layout
        btn.style.marginLeft = 'auto';
        qsBtn.style.marginLeft = '0';
        topbar.insertBefore(btn, qsBtn);
    } else if (menuBtn) {
        btn.style.marginLeft = 'auto';
        topbar.insertBefore(btn, menuBtn);
    } else {
        topbar.appendChild(btn);
    }
    toggleButtons.add(btn);
}

function mountLandingToggle() {
    const navActions = document.querySelector('nav .nav-actions');
    if (navActions && !document.getElementById('sng-winter-toggle-nav')) {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'sng-winter-nav-pill';
        btn.id = 'sng-winter-toggle-nav';
        btn.setAttribute('aria-label', 'Toggle winter snowfall overlay');
        btn.innerHTML = '<span class="sng-winter-glyph" aria-hidden="true">❄</span><span class="sng-winter-nav-label">Snow</span>';
        btn.addEventListener('click', handleToggleClick);
        navActions.insertBefore(btn, navActions.firstChild);
        toggleButtons.add(btn);
    }

    const drawer = document.getElementById('landing-drawer');
    if (drawer && !document.getElementById('sng-winter-toggle-drawer')) {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'sng-winter-toggle';
        btn.id = 'sng-winter-toggle-drawer';
        btn.style.marginTop = '8px';
        btn.setAttribute('aria-label', 'Toggle winter snowfall overlay');
        btn.innerHTML = `
            <span class="sng-winter-glyph" aria-hidden="true">❄</span>
            <span class="sng-winter-toggle-text">Winter Snow</span>
            <span class="sng-winter-state">${snowActive ? 'ON' : 'OFF'}</span>
        `;
        btn.addEventListener('click', handleToggleClick);
        drawer.appendChild(btn);
        toggleButtons.add(btn);
    }
}

function enhancePlanetariumChrome(prefix) {
    const obsSidebar = document.getElementById('obs-sidebar');
    if (obsSidebar) {
        // Inject auto-expiring Winter Event link into Planetarium's static menu rail
        const firstMenu = obsSidebar.querySelector('.nav-menu');
        if (firstMenu && !obsSidebar.querySelector('a[href$="christmas.html"]')) {
            const li = document.createElement('li');
            li.innerHTML = `<a href="${prefix}christmas.html" class="nav-item nav-item-winter" title="12 Nights of Astrophysics"><i class="fa-regular fa-snowflake" aria-hidden="true"></i><span class="nav-label">Winter Event</span></a>`;
            firstMenu.appendChild(li);
        }
        mountSidebarToggle(obsSidebar);
    }

    // Pause snowfall automatically during Planetarium Blind Drills or 1v1 Arena
    const topHud = document.getElementById('obs-top-hud');
    if (topHud && typeof MutationObserver !== 'undefined') {
        const syncDrillPause = () => {
            const hidden = topHud.classList.contains('hidden-for-drill');
            if (hidden !== isDrillPaused) {
                isDrillPaused = hidden;
                if (isDrillPaused) {
                    stopSnowLoop(true);
                } else if (snowActive) {
                    startSnowLoop();
                }
            }
        };
        const observer = new MutationObserver(syncDrillPause);
        observer.observe(topHud, { attributes: true, attributeFilter: ['class'] });
        syncDrillPause();
    }
}

export function initChristmasTheme(options = {}) {
    if (typeof window === 'undefined' || typeof document === 'undefined') return { active: false };

    const prefix = resolvePrefix(options.prefix);
    const active = isWinterSeasonActive();
    const onHub = isChristmasHubPage();

    if (!active && !onHub) {
        return { active: false };
    }

    injectChristmasStylesheet(prefix);
    document.body.classList.add('sng-winter-active');

    isPlanetariumPage = Boolean(document.getElementById('sky-canvas-stage'));

    if (!initialized) {
        initialized = true;
        snowActive = getWinterSnowEnabled();

        window.addEventListener('resize', () => {
            if (canvasEl) resizeSnowCanvas();
        }, { passive: true });

        document.addEventListener('visibilitychange', () => {
            if (document.hidden) {
                stopSnowLoop(false);
            } else if (snowActive && !isDrillPaused) {
                startSnowLoop();
            }
        });
    }

    // Mount toggles into whichever navigation chrome exists on this page
    const appSidebar = document.getElementById('app-sidebar') || document.querySelector('aside.sidebar');
    if (isPlanetariumPage) {
        enhancePlanetariumChrome(prefix);
    } else if (appSidebar) {
        mountSidebarToggle(appSidebar);
    }

    const mobileTopbar = document.querySelector('.mobile-topbar');
    if (mobileTopbar) {
        mountMobileTopbarToggle(mobileTopbar);
    }

    if (document.querySelector('nav .nav-actions')) {
        mountLandingToggle();
    }

    syncToggleButtonsUI();
    if (snowActive) {
        startSnowLoop();
    } else {
        stopSnowLoop(true);
    }

    return { active: true, snowEnabled: snowActive };
}

// Auto-initialize on standalone pages that include js/christmas_theme.js directly
// (e.g. index.html, planetarium.html) while remaining idempotent if js/layout.js calls it too.
if (typeof document !== 'undefined') {
    const autoBoot = () => {
        if (!initialized) {
            initChristmasTheme();
        }
    };
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', autoBoot);
    } else {
        autoBoot();
    }
}
