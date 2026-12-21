// js/layout.js
// Centralized, zero-dependency navigation shell for Supernova Guide.
// Mounts the unified .sidebar, sticky mobile topbar & slide-out drawer (<= 800px),
// active route highlighting, and Ctrl+K / Cmd+K quick-search modal (#quickSearchModal).

import { initQuickSearch } from './quick_search.js';
import { initChristmasTheme, isWinterSeasonActive } from './christmas_theme.js';

export const NAV_SECTIONS = [
    {
        label: 'Menu',
        items: [
            { href: 'dashboard.html', icon: 'fa-solid fa-border-all', text: 'Dashboard' },
            { href: 'challenges.html', icon: 'fa-solid fa-clock-rotate-left', text: 'POTD · POTW · POTM' },
            { href: 'planetarium.html', icon: 'fa-solid fa-satellite-dish', text: 'Planetarium' },
            { href: 'problems.html', icon: 'fa-solid fa-rocket', text: 'Study & Practice' },
            { href: 'courses.html', icon: 'fa-solid fa-circle-play', text: 'Supernova Courses' },
            { href: 'competitions.html', icon: 'fa-solid fa-trophy', text: 'Competitions' }
        ]
    },
    {
        label: 'Tools & Analytics',
        items: [
            { href: 'analytics.html', icon: 'fa-solid fa-chart-simple', text: 'Analytics' },
            { href: 'tools.html', icon: 'fa-solid fa-calculator', text: 'Formula & Tools' },
            { href: 'notebook.html', icon: 'fa-solid fa-book-open', text: 'Mistake Notebook' },
            { href: 'resources.html', icon: 'fa-solid fa-book-atlas', text: 'External Library' }
        ]
    },
    {
        label: 'General',
        items: [
            { href: 'profile.html', icon: 'fa-solid fa-gear', text: 'Settings', id: 'profileLink' },
            { href: 'community.html', icon: 'fa-solid fa-users', text: 'Community' },
            { href: '#', icon: 'fa-solid fa-arrow-right-from-bracket', text: 'Logout', id: 'btn-logout', isAction: true }
        ]
    }
];

function isSubfolderPath(pathname) {
    return /\/(practice|handouts)\//i.test(pathname);
}

function resolveActiveRoute(pathname) {
    if (isSubfolderPath(pathname)) {
        return 'problems.html';
    }
    const cleanPath = (pathname || '').split(/[?#]/)[0];
    const fileName = cleanPath.split('/').pop().toLowerCase();
    if (fileName === 'sac2026-mock.html') {
        return 'competitions.html';
    }
    if (fileName === 'solar-lab.html') {
        return 'challenges.html';
    }
    return fileName || 'dashboard.html';
}

function buildSidebarMarkup(prefix, activeRoute) {
    const showWinterEvent = isWinterSeasonActive() || activeRoute === 'christmas.html';

    const sectionsHtml = NAV_SECTIONS.map((section) => {
        const items = section.label === 'Menu' && showWinterEvent
            ? [
                ...section.items,
                {
                    href: 'christmas.html',
                    icon: 'fa-regular fa-snowflake',
                    text: 'Winter Event',
                    isWinter: true,
                    badge: '12 NIGHTS'
                }
            ]
            : section.items;

        const itemsHtml = items.map((item) => {
            const href = item.isAction ? item.href : `${prefix}${item.href}`;
            const isActive = !item.isAction && item.href.toLowerCase() === activeRoute;
            const idAttr = item.id ? ` id="${item.id}"` : '';
            const winterClass = item.isWinter ? ' nav-item-winter' : '';
            const activeClass = isActive ? ' active' : '';
            const ariaCurrent = isActive ? ' aria-current="page"' : '';
            const badgeHtml = item.badge ? `<span class="nav-winter-pill">${item.badge}</span>` : '';
            return `<li><a href="${href}" class="nav-item${winterClass}${activeClass}"${idAttr}${ariaCurrent}><i class="${item.icon}" aria-hidden="true"></i> ${item.text}${badgeHtml}</a></li>`;
        }).join('\n            ');

        return `
        <div class="menu-label">${section.label}</div>
        <ul class="nav-menu">
            ${itemsHtml}
        </ul>`;
    }).join('\n');

    return `
        <button type="button" class="sidebar-close-btn" aria-label="Close navigation menu">
            <i class="fa-solid fa-xmark" aria-hidden="true"></i>
        </button>
        <a href="${prefix}dashboard.html" class="brand">
            <img src="${prefix}assets/img/supernova_logo.png" alt="Supernova Logo">
            <span>SUPERNOVA<br>GUIDE</span>
        </a>
        ${sectionsHtml}
    `;
}

function wireMobileDrawer(topbar, sidebar, backdrop) {
    const toggleBtn = topbar.querySelector('.mobile-menu-toggle');
    const closeBtn = sidebar.querySelector('.sidebar-close-btn');

    function openDrawer() {
        sidebar.classList.add('drawer-open');
        backdrop.classList.add('active');
        if (toggleBtn) toggleBtn.setAttribute('aria-expanded', 'true');
    }

    function closeDrawer() {
        sidebar.classList.remove('drawer-open');
        backdrop.classList.remove('active');
        if (toggleBtn) toggleBtn.setAttribute('aria-expanded', 'false');
    }

    if (toggleBtn && !toggleBtn.dataset.layoutBound) {
        toggleBtn.dataset.layoutBound = 'true';
        toggleBtn.addEventListener('click', () => {
            if (sidebar.classList.contains('drawer-open')) {
                closeDrawer();
            } else {
                openDrawer();
            }
        });
    }

    if (closeBtn && !closeBtn.dataset.layoutBound) {
        closeBtn.dataset.layoutBound = 'true';
        closeBtn.addEventListener('click', closeDrawer);
    }

    if (!backdrop.dataset.layoutBound) {
        backdrop.dataset.layoutBound = 'true';
        backdrop.addEventListener('click', closeDrawer);
    }

    if (!sidebar.dataset.layoutDrawerBound) {
        sidebar.dataset.layoutDrawerBound = 'true';

        sidebar.addEventListener('click', (e) => {
            if (window.innerWidth <= 800 && e.target.closest('.nav-item, .brand')) {
                closeDrawer();
            }
        });

        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && sidebar.classList.contains('drawer-open')) {
                closeDrawer();
            }
        });

        window.addEventListener('resize', () => {
            if (window.innerWidth > 800 && sidebar.classList.contains('drawer-open')) {
                closeDrawer();
            }
        });
    }
}

export function initLayout() {
    const pathname = window.location.pathname || '';
    const prefix = isSubfolderPath(pathname) ? '../' : '';
    const activeRoute = resolveActiveRoute(pathname);

    let sidebar = document.querySelector('aside.sidebar[data-layout-mount]');
    if (!sidebar) {
        const mountDiv = document.getElementById('app-layout-mount');
        if (mountDiv) {
            sidebar = document.createElement('aside');
            sidebar.className = 'sidebar';
            sidebar.id = 'app-sidebar';
            sidebar.setAttribute('data-layout-mount', '');
            sidebar.setAttribute('aria-label', 'Primary Navigation');
            mountDiv.replaceWith(sidebar);
        }
    }

    if (!sidebar) return;

    // Mark as layout-managed before populating so legacy mobile_nav / render_problems skip it
    sidebar.dataset.layoutManaged = 'true';

    if (sidebar.dataset.layoutRendered !== 'true') {
        sidebar.innerHTML = buildSidebarMarkup(prefix, activeRoute);
        sidebar.dataset.layoutRendered = 'true';
    }

    // Inject sticky mobile header bar right before <aside class="sidebar">
    let topbar = document.querySelector('.mobile-topbar');
    if (!topbar) {
        topbar = document.createElement('header');
        topbar.className = 'mobile-topbar';
        topbar.innerHTML = `
            <a href="${prefix}dashboard.html" class="mobile-brand">
                <img src="${prefix}assets/img/supernova_logo.png" alt="Supernova Logo">
                <span>SUPERNOVA GUIDE</span>
            </a>
            <button type="button" class="mobile-menu-toggle" id="mobile-menu-toggle" aria-label="Open navigation menu" aria-expanded="false">
                <i class="fa-solid fa-bars" aria-hidden="true"></i>
            </button>
        `;
        sidebar.parentNode.insertBefore(topbar, sidebar);
    }

    // Inject dimmed drawer backdrop right after <aside class="sidebar">
    let backdrop = document.getElementById('sidebar-backdrop') || document.querySelector('.sidebar-backdrop');
    if (!backdrop) {
        backdrop = document.createElement('div');
        backdrop.className = 'sidebar-backdrop';
        backdrop.id = 'sidebar-backdrop';
        sidebar.parentNode.insertBefore(backdrop, sidebar.nextSibling);
    }

    wireMobileDrawer(topbar, sidebar, backdrop);

    // Initialize Ctrl+K / Cmd+K quick-search modal (#quickSearchModal) & header/mobile triggers
    initQuickSearch();

    // Initialize Winter Observatory seasonal layer (auto-expires outside Dec 21 - Jan 7 UTC)
    initChristmasTheme({ prefix });
}

// Execute synchronously on module evaluation (DOM is parsed for deferred ES modules)
// so #btn-logout and #profileLink exist before js/auth.js or inline module scripts run.
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initLayout);
} else {
    initLayout();
}
