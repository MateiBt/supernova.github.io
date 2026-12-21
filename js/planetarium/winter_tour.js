// js/planetarium/winter_tour.js
// Non-invasive "Winter Sky Reference Guide" drawer for planetarium.html.
// Delegates slewing strictly to the existing Go-To search/slew callback (zero 3D math changes).

import { isWinterSeasonActive } from '../christmas_theme.js';

export const WINTER_SKY_TARGETS = [
    {
        group: 'Constellations & Deep-Sky Jewels',
        items: [
            {
                name: 'Orion',
                badge: 'Ori · Con',
                kind: 'constellation',
                query: 'Orion',
                meta: 'RA 05h 35m · Dec +05° · Winter Hunter',
                note: 'Iconic winter meridian constellation framing Betelgeuse, Rigel, Orion’s Belt, and M42.'
            },
            {
                name: 'Taurus',
                badge: 'Tau · Con',
                kind: 'constellation',
                query: 'Taurus',
                meta: 'RA 04h 40m · Dec +16° · Ecliptic',
                note: 'Home to the V-shaped Hyades, orange giant Aldebaran, and the Pleiades star cluster.'
            },
            {
                name: 'Pleiades (M45)',
                badge: 'M45 · DSO',
                kind: 'dso',
                query: 'M45',
                meta: 'm_V = 1.6 · Open Cluster · ~444 ly',
                note: 'The Seven Sisters—a naked-eye winter open cluster wrapped in blue reflection nebulosity.'
            },
            {
                name: 'Orion Nebula (M42)',
                badge: 'M42 · DSO',
                kind: 'dso',
                query: 'M42',
                meta: 'm_V = 4.0 · H II Nebula · ~1,344 ly',
                note: 'Featured in Night 9: Strömgren sphere carved out by θ¹ Orionis C in the Trapezium.'
            }
        ]
    },
    {
        group: 'Winter Hexagon & Bright Stars',
        items: [
            {
                name: 'Sirius',
                badge: 'α CMa · −1.44',
                kind: 'star',
                query: 'Sirius',
                meta: 'RA 06h 45m · Dec −16.7° · A1V',
                note: 'Featured in Night 6: Brightest star in the night sky and southern anchor of the Winter Hexagon.'
            },
            {
                name: 'Capella',
                badge: 'α Aur · +0.08',
                kind: 'star',
                query: 'Capella',
                meta: 'RA 05h 17m · Dec +46.0° · G8III',
                note: 'Featured in Night 6: Northern apex of the Winter Hexagon, 65.83° from Sirius.'
            },
            {
                name: 'Aldebaran',
                badge: 'α Tau · +0.87',
                kind: 'star',
                query: 'Aldebaran',
                meta: 'RA 04h 36m · Dec +16.5° · K5III',
                note: 'Red-orange giant marking the fiery eye of Taurus in front of the Hyades.'
            },
            {
                name: 'Betelgeuse',
                badge: 'α Ori · +0.45',
                kind: 'star',
                query: 'Betelgeuse',
                meta: 'RA 05h 55m · Dec +07.4° · M2Iab',
                note: 'Red supergiant shoulder of Orion—over 700× the Sun’s radius.'
            },
            {
                name: 'Rigel',
                badge: 'β Ori · +0.18',
                kind: 'star',
                query: 'Rigel',
                meta: 'RA 05h 15m · Dec −08.2° · B8Ia',
                note: 'Luminous blue-white supergiant anchoring Orion’s southwestern foot.'
            }
        ]
    }
];

function escapeHtml(str) {
    return String(str ?? '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
}

export function initWinterSkyGuide({ onSlewTarget, isDrillActive, onCloseOtherDrawers } = {}) {
    const triggerBtn = document.getElementById('btn-winter-sky-drawer');
    const drawer = document.getElementById('winter-sky-drawer');
    const closeBtn = document.getElementById('btn-winter-sky-close');
    const listWrap = document.getElementById('winter-sky-target-list');
    if (!triggerBtn || !drawer || !listWrap) return { close: () => {}, handleUrlTarget: () => {} };

    const params = new URLSearchParams(window.location.search);
    const hasExplicitTarget = Boolean(params.get('target'));
    const showSeasonal = isWinterSeasonActive() || hasExplicitTarget;

    if (!showSeasonal) {
        triggerBtn.style.display = 'none';
        return { close: () => {}, handleUrlTarget: () => {} };
    }

    function openDrawer() {
        if (typeof isDrillActive === 'function' && isDrillActive()) return;
        if (typeof onCloseOtherDrawers === 'function') onCloseOtherDrawers();
        drawer.classList.add('open');
        triggerBtn.classList.add('active');
        triggerBtn.setAttribute('aria-expanded', 'true');
    }

    function closeDrawer() {
        drawer.classList.remove('open');
        triggerBtn.classList.remove('active');
        triggerBtn.setAttribute('aria-expanded', 'false');
    }

    // Render curated Winter Sky highlights
    listWrap.innerHTML = WINTER_SKY_TARGETS.map((group) => `
        <div class="wsky-group">
            <div class="wsky-group-label">${escapeHtml(group.group)}</div>
            <div class="wsky-card-list">
                ${group.items.map((item) => `
                    <div class="wsky-card">
                        <div class="wsky-card-top">
                            <strong>${escapeHtml(item.name)}</strong>
                            <span class="wsky-badge kind-${item.kind}">${escapeHtml(item.badge)}</span>
                        </div>
                        <div class="wsky-meta">${escapeHtml(item.meta)}</div>
                        <p class="wsky-note">${escapeHtml(item.note)}</p>
                        <button type="button" class="wsky-slew-btn" data-query="${escapeHtml(item.query)}" data-kind="${escapeHtml(item.kind)}">
                            <i class="fa-solid fa-crosshairs" aria-hidden="true"></i> Slew &amp; Inspect
                        </button>
                    </div>
                `).join('')}
            </div>
        </div>
    `).join('');

    listWrap.querySelectorAll('.wsky-slew-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
            if (typeof isDrillActive === 'function' && isDrillActive()) return;
            const query = btn.dataset.query;
            const kind = btn.dataset.kind;
            if (typeof onSlewTarget === 'function') {
                onSlewTarget(query, kind);
            }
            if (window.innerWidth <= 900) {
                closeDrawer();
            }
        });
    });

    triggerBtn.addEventListener('click', () => {
        if (drawer.classList.contains('open')) closeDrawer();
        else openDrawer();
    });

    if (closeBtn) closeBtn.addEventListener('click', closeDrawer);

    document.querySelectorAll('.hud-mode-btn').forEach((btn) => {
        btn.addEventListener('click', closeDrawer);
    });

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && drawer.classList.contains('open')) {
            closeDrawer();
        }
    });

    // Close automatically if observatory drill mode starts
    const topHud = document.getElementById('obs-top-hud');
    if (topHud && typeof MutationObserver !== 'undefined') {
        const obs = new MutationObserver(() => {
            if (topHud.classList.contains('hidden-for-drill')) {
                closeDrawer();
            }
        });
        obs.observe(topHud, { attributes: true, attributeFilter: ['class'] });
    }

    function handleUrlTarget() {
        const rawSeed = params.get('seed');
        const rawTarget = params.get('target');
        if (rawSeed || !rawTarget) return;
        if (typeof isDrillActive === 'function' && isDrillActive()) return;

        const cleanTarget = rawTarget.trim();
        if (cleanTarget && typeof onSlewTarget === 'function') {
            onSlewTarget(cleanTarget, null);
            if (params.get('winter') === '1' && window.innerWidth > 900) {
                openDrawer();
            }
        }
    }

    return { open: openDrawer, close: closeDrawer, handleUrlTarget };
}
