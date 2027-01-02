#!/usr/bin/env python3
"""
Supernova Guide — Flagship 13-Slide 2026 Year-in-Review Carousel, 9:16 Story & Canva PDF
=========================================================================================
Dynamically extracts live repository telemetry (`telemetry.py`), loads in-memory dark-mode
optimized brand/sponsor logos, student portraits, 3 real GeoGebra SVG specimens, and 3 live
Playwright UI captures (`assets.py`), and renders via headless Playwright Chromium:

  1. 13× 2x Retina PNG slides (`2160×2700px`, 4:5 portrait):
     `exports/nye_2026_showcase/slide_01.png` .. `slide_13.png`
  2. 1× Matching 9:16 Instagram Story (`1080×1920px`):
     `exports/nye_2026_showcase/story_nye_2026.png`
  3. 1× Canva-editable multi-page vector PDF (`1080×1350px` per page, selectable text):
     `exports/nye_2026_showcase/Supernova_2026_Year_in_Review.pdf`
  4. `exports/nye_2026_showcase/captions.md` (Instagram caption + Discord announcement)
"""

from __future__ import annotations

import argparse
import html
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from PIL import Image
from playwright.sync_api import sync_playwright

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from assets import (  # noqa: E402
    ProcessedAsset,
    cover_orbit_arc_svg,
    flag_svg,
    load_all_logos,
    load_portraits,
    load_specimen_svgs,
    load_ui_captures,
    medal_crest_svg,
    starfield_svg,
    story_cosmos_arc_svg,
)
from telemetry import RepoTelemetry, collect_telemetry  # noqa: E402

DEFAULT_OUT_DIR = REPO_ROOT / "exports" / "nye_2026_showcase"

SLIDE_W = 1080
SLIDE_H = 1350
STORY_W = 1080
STORY_H = 1920
TOTAL_SLIDES = 13

GOOGLE_FONTS_LINK = (
    "https://fonts.googleapis.com/css2?"
    "family=Bricolage+Grotesque:wght@600;700;800&"
    "family=Inter:wght@400;500;600;700&"
    "family=Space+Mono:wght@400;700&display=swap"
)


def _esc(val: Any) -> str:
    return html.escape(str(val), quote=True)


def _fmt_date_short(iso_date: str) -> str:
    try:
        dt = datetime.strptime(iso_date, "%Y-%m-%d")
        return dt.strftime("%b %-d, %Y")
    except Exception:
        return iso_date


def _progress_segments(active: int, total: int = TOTAL_SLIDES) -> str:
    segs = []
    for i in range(1, total + 1):
        cls = "pseg active" if i == active else ("pseg done" if i < active else "pseg")
        segs.append(f'<span class="{cls}"></span>')
    return '<div class="progress-segs">' + "".join(segs) + "</div>"


def _slide_chrome(
    slide_num: int,
    eyebrow_label: str,
    accent_cls: str,
    logos: Dict[str, ProcessedAsset],
) -> tuple[str, str]:
    header = f"""
    <header class="chrome-top">
      <div class="eyebrow-pill pill-{accent_cls}">
        <span class="pill-dot dot-{accent_cls}"></span>
        <span>[{slide_num:02d}/{TOTAL_SLIDES:02d}] · {_esc(eyebrow_label)}</span>
      </div>
      <div class="chrome-brand-mini">
        <img src="{logos['supernova'].data_uri}" alt="Supernova Guide" class="mini-logo"/>
        <span>SUPERNOVA GUIDE</span>
      </div>
    </header>
    """
    footer = f"""
    <footer class="slide-footer">
      <div class="footer-left">
        <span class="footer-url">supernovaguide.com</span>
        <span class="footer-dot">·</span>
        <span class="footer-year">2026 → 2027</span>
      </div>
      <div class="footer-right">
        {_progress_segments(slide_num, TOTAL_SLIDES)}
        <span class="footer-counter">{slide_num:02d} / {TOTAL_SLIDES:02d}</span>
      </div>
    </footer>
    """
    return header, footer


def _icon_svg(kind: str, color: str) -> str:
    if kind == "vault":
        return f"""<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/><line x1="9" y1="7" x2="16" y2="7"/><line x1="9" y1="11" x2="14" y2="11"/></svg>"""
    if kind == "radar":
        return f"""<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 20 7 18 17 12 22 6 17 4 7 12 2"/><polygon points="12 7 16 10 15 15 12 17 9 15 8 10 12 7" fill="{color}" fill-opacity="0.2"/></svg>"""
    if kind == "calc":
        return f"""<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><circle cx="9" cy="12" r="1"/><circle cx="15" cy="12" r="1"/><circle cx="9" cy="16" r="1"/><circle cx="15" cy="16" r="1"/></svg>"""
    return f"""<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>"""


def _sponsor_logo_html(sponsor_id: str, logos: Dict[str, ProcessedAsset]) -> str:
    if sponsor_id == "axilone_siril":
        return (
            '<div class="sp-dual">'
            f'<img src="{logos["axilone"].data_uri}" alt="Axilone" style="max-height:38px; max-width:142px;"/>'
            f'<img src="{logos["siril"].data_uri}" alt="Siril" style="max-height:56px; max-width:56px;"/>'
            "</div>"
        )
    if sponsor_id == "photopills":
        if "photopills" in logos:
            return (
                '<div class="sp-photopills">'
                f'<img src="{logos["photopills"].data_uri}" alt="PhotoPills" style="width:46px; height:46px; border-radius:11px;"/>'
                '<span>PhotoPills</span>'
                "</div>"
            )
        return '<div class="sp-photopills"><span>PhotoPills</span></div>'

    dims = {
        "software_bisque": ("82px", "180px"),
        "aries_productions": ("82px", "82px"),
        "aops": ("56px", "210px"),
        "pavonis": ("84px", "130px"),
        "universe_sandbox": ("62px", "220px"),
        "jundroo": ("44px", "195px"),
        "ksp": ("68px", "215px"),
    }
    mh, mw = dims[sponsor_id]
    extra = " sp-pavonis" if sponsor_id == "pavonis" else ""
    return (
        f'<img src="{logos[sponsor_id].data_uri}" alt="{_esc(sponsor_id)}" '
        f'class="sp-img{extra}" style="max-height:{mh}; max-width:{mw};"/>'
    )


# =============================================================================
# ACT I — OUR BIGGEST ACHIEVEMENTS & BEST FEATURES YET (SLIDES 01–04)
# =============================================================================
def build_slide_01(t: RepoTelemetry, logos: Dict[str, ProcessedAsset]) -> str:
    return f"""
    <section class="slide slide-01" data-slide="1">
      <div class="nebula neb-01"></div>
      {starfield_svg(seed=202601, count=185, width=SLIDE_W, height=SLIDE_H)}
      <div class="slide-inner s01-inner">
        <div class="s01-top">
          <div class="s01-top-left">
            <div class="eyebrow-pill pill-cyan">
              <span class="pill-dot dot-cyan"></span>
              <span>[01/13] · 2026 YEAR IN REVIEW</span>
            </div>
            <div class="s01-launch-pill">LAUNCHED OCT 19, 2026 · BUILT IN 10 WEEKS</div>
          </div>
          <div class="s01-logo-ring">
            <img src="{logos['supernova'].data_uri}" alt="Supernova Guide" class="s01-logo"/>
          </div>
        </div>

        <div class="s01-hero">
          <h1 class="s01-h1">
            What We Built<br/>
            in <span class="col-cyan">2026</span><span class="col-gold">.</span>
          </h1>
          <p class="s01-sub">
            From zero to a global, <strong>100% free</strong> astrophysics Olympiad platform —
            and we're still just getting started.
          </p>
        </div>

        <div class="s01-stats-grid">
          <div class="stat-chip chip-cyan">
            <div class="chip-num col-cyan">{t.total_problems}+</div>
            <div class="chip-title">Olympiad Problems</div>
            <div class="chip-sub">USAAAO 2014–2026 · POTD/W/M</div>
          </div>
          <div class="stat-chip chip-violet">
            <div class="chip-num col-violet">{t.total_svgs}+</div>
            <div class="chip-title">Calibrated Vector Diagrams</div>
            <div class="chip-sub">GeoGebra-faithful astronomy SVGs</div>
          </div>
          <div class="stat-chip chip-gold">
            <div class="chip-num col-gold">12 Countries</div>
            <div class="chip-title">6 Continents · SAC 2026</div>
            <div class="chip-sub">43 verified competitors worldwide</div>
          </div>
          <div class="stat-chip chip-emerald">
            <div class="chip-num col-emerald">$2,300+</div>
            <div class="chip-title">Real Sponsor Prize Pool</div>
            <div class="chip-sub">Backed by 9 official astronomy partners</div>
          </div>
        </div>

        <div class="s01-arc-wrap">
          {cover_orbit_arc_svg()}
        </div>

        <div class="s01-bottom">
          <span class="s01-handle">supernovaguide.com · @supernovaguide</span>
          <span class="s01-swipe">Swipe for our biggest milestones &amp; SAC 2026 voices →</span>
        </div>
      </div>
    </section>
    """


def build_slide_02(
    t: RepoTelemetry,
    logos: Dict[str, ProcessedAsset],
    svgs: Dict[str, ProcessedAsset],
) -> str:
    header, footer = _slide_chrome(2, "THE ARCHIVE", "cyan", logos)
    potd_end_str = _fmt_date_short(t.potd_end_date)
    return f"""
    <section class="slide slide-02" data-slide="2">
      <div class="nebula neb-02"></div>
      {starfield_svg(seed=202602, count=145, width=SLIDE_W, height=SLIDE_H)}
      <div class="slide-inner">
        {header}
        <div class="s-head">
          <h2 class="s-h2">A Real Olympiad <span class="col-cyan">Problem Bank.</span></h2>
          <p class="s-sub">
            Every problem indexed by topic, paired with full LaTeX derivations and exact
            vector geometry — growing every single week.
          </p>
        </div>

        <div class="s02-tele-bar">
          <div class="tele-card tc-cyan">
            <div class="tele-val col-cyan">{t.total_problems}+</div>
            <div class="tele-lbl">Indexed Problems</div>
            <div class="tele-meta">USAAAO 2014–2026 + POTD/W/M</div>
          </div>
          <div class="tele-card tc-violet">
            <div class="tele-val col-violet">{t.total_svgs}+</div>
            <div class="tele-lbl">GeoGebra-Faithful SVGs</div>
            <div class="tele-meta">Publication-grade vector geometry</div>
          </div>
          <div class="tele-card tc-gold">
            <div class="tele-val col-gold">{t.total_modules} Modules</div>
            <div class="tele-lbl">Structured Curriculum</div>
            <div class="tele-meta">{t.theory_modules} Theory · {t.data_modules} Data · {t.obs_modules} Obs</div>
          </div>
        </div>

        <div class="s02-proof-grid">
          <div class="s02-proof-top">
            <div class="svg-specimen spec-cyan">
              <div class="spec-bar">
                <span class="spec-tag tag-cyan">SPHERICAL ASTRONOMY</span>
                <span class="spec-src">3D Celestial Sphere</span>
              </div>
              <div class="spec-plate">
                <img src="{svgs['spherical'].data_uri}" alt="Spherical Astronomy Vector Diagram"/>
              </div>
            </div>
            <div class="svg-specimen spec-gold">
              <div class="spec-bar">
                <span class="spec-tag tag-gold">CELESTIAL MECHANICS</span>
                <span class="spec-src">Eccentric Transit Orbit</span>
              </div>
              <div class="spec-plate">
                <img src="{svgs['orbital'].data_uri}" alt="Orbital Mechanics Vector Diagram"/>
              </div>
            </div>
          </div>
          <div class="svg-specimen spec-violet spec-wide">
            <div class="spec-bar">
              <span class="spec-tag tag-violet">ASTROPHYSICS &amp; COSMOLOGY</span>
              <span class="spec-src">Five-Component FLRW Expansion H(z) &amp; Event Horizon</span>
            </div>
            <div class="spec-plate spec-plate-wide">
              <img src="{svgs['cosmology'].data_uri}" alt="FLRW Cosmology Quantitative Plot"/>
            </div>
          </div>
        </div>

        <div class="s02-callout">
          <span class="callout-dot"></span>
          <span>
            <strong>Daily POTD</strong> ({t.total_potds} scheduled through {potd_end_str}) ·
            <strong>Weekly POTW</strong> · <strong>Monthly POTM</strong> — actively expanding into 2027.
          </span>
        </div>
      </div>
      {footer}
    </section>
    """


def build_slide_03(
    logos: Dict[str, ProcessedAsset],
    captures: Dict[str, ProcessedAsset],
) -> str:
    header, footer = _slide_chrome(3, "BUILT FOR TRAINING", "emerald", logos)
    return f"""
    <section class="slide slide-03" data-slide="3">
      <div class="nebula neb-03"></div>
      {starfield_svg(seed=202603, count=145, width=SLIDE_W, height=SLIDE_H)}
      <div class="slide-inner">
        {header}
        <div class="s-head s03-head">
          <h2 class="s-h2">More Than <span class="col-emerald">Static PDFs.</span></h2>
          <p class="s-sub">
            Interactive tools engineered specifically for IOAA, USAAAO, and national
            Olympiad preparation — 100% free.
          </p>
        </div>

        <!-- Feature Showcase Card 1: 3D Browser Planetarium -->
        <div class="ui-showcase-card sc-cyan">
          <div class="sc-meta-row">
            <div>
              <div class="sc-title">3D Browser Planetarium &amp; 1v1 Blind-Sky ELO Arena</div>
              <div class="sc-desc">Gridless star &amp; DSO identification + live competitive sky duels.</div>
            </div>
            <span class="sc-pill pill-cyan-soft">LIVE WEBGL</span>
          </div>
          <div class="browser-bezel bezel-tall">
            <div class="bezel-bar">
              <span class="b-dots"><i></i><i></i><i></i></span>
              <span class="b-url">supernovaguide.com/planetarium.html</span>
            </div>
            <div class="bezel-img-wrap">
              <img src="{captures['planetarium'].data_uri}" alt="Supernova 3D Planetarium" class="bezel-img bezel-planet-img"/>
            </div>
          </div>
        </div>

        <!-- Feature Showcase Card 2: Interactive Workbench & Problem Hub -->
        <div class="ui-showcase-card sc-emerald">
          <div class="sc-meta-row">
            <div>
              <div class="sc-title">Interactive Labs, Data Workbenches &amp; Problem Hub</div>
              <div class="sc-desc">Real plotting &amp; data-reduction labs (D1/D2), full derivations &amp; zoom diagrams.</div>
            </div>
            <span class="sc-pill pill-emerald-soft">REAL UI</span>
          </div>
          <div class="dual-bezels">
            <div class="browser-bezel bezel-half">
              <div class="bezel-bar">
                <span class="b-dots"><i></i><i></i><i></i></span>
                <span class="b-url">solar-lab.html · Live Plotting</span>
              </div>
              <div class="bezel-img-wrap">
                <img src="{captures['workbench'].data_uri}" alt="Interactive Plotting Lab" class="bezel-focus-workbench"/>
              </div>
            </div>
            <div class="browser-bezel bezel-half">
              <div class="bezel-bar">
                <span class="b-dots"><i></i><i></i><i></i></span>
                <span class="b-url">practice/ · MathJax + Diagrams</span>
              </div>
              <div class="bezel-img-wrap">
                <img src="{captures['problems'].data_uri}" alt="Olympiad Problem Card" class="bezel-focus-problem"/>
              </div>
            </div>
          </div>
        </div>

        <!-- 4 Sleek Feature Micro-Pills -->
        <div class="micro-pills-grid">
          <div class="micro-pill">
            {_icon_svg("vault", "#35E6FF")}
            <span>Spaced-Repetition Mistake Vault</span>
          </div>
          <div class="micro-pill">
            {_icon_svg("radar", "#B39CD0")}
            <span>Competency Radar &amp; Analytics</span>
          </div>
          <div class="micro-pill">
            {_icon_svg("calc", "#FFCF5C")}
            <span>IAU Constants &amp; Astro Calculators</span>
          </div>
          <div class="micro-pill">
            {_icon_svg("grad", "#2BE38A")}
            <span>Live Courses &amp; First-Principles Handouts</span>
          </div>
        </div>
      </div>
      {footer}
    </section>
    """


def build_slide_04(logos: Dict[str, ProcessedAsset]) -> str:
    header, footer = _slide_chrome(4, "GLOBAL IMPACT", "gold", logos)
    sponsors = [
        ("software_bisque", "Software Bisque", "TheSky™ Imaging Bundle"),
        ("aries_productions", "Aries Productions", "Astro Pixel Processor"),
        ("aops", "Art of Problem Solving", "Official AoPS Partner"),
        ("axilone_siril", "Axilone & Siril", "Physical Processing Books"),
        ("photopills", "PhotoPills", "Astrophotography Suite"),
        ("pavonis", "Pavonis Interactive", "Terra Invicta"),
        ("universe_sandbox", "Giant Army", "Universe Sandbox"),
        ("jundroo", "Jundroo Games", "Juno: New Origins"),
        ("ksp", "Kerbal Space Program", "Orbital Simulation"),
    ]
    cards = []
    for sid, name, sub in sponsors:
        cards.append(
            f"""
            <div class="sp-card">
              <div class="sp-logo-stage">
                {_sponsor_logo_html(sid, logos)}
              </div>
              <div class="sp-info">
                <div class="sp-name">{_esc(name)}</div>
                <div class="sp-sub">{_esc(sub)}</div>
              </div>
            </div>
            """
        )

    return f"""
    <section class="slide slide-04" data-slide="4">
      <div class="nebula neb-04"></div>
      {starfield_svg(seed=202604, count=155, width=SLIDE_W, height=SLIDE_H)}
      <div class="slide-inner">
        {header}
        <div class="s-head s04-head">
          <h2 class="s-h2">Our First <span class="col-gold">International Cup.</span></h2>
          <p class="s-sub">
            Supernova Astrophysics Cup — Autumn 2026 ("The POTD War") proved what a
            student-led platform can pull off.
          </p>
        </div>

        <div class="kpi-ribbon">
          <div class="kpi-box kpi-cyan">
            <div class="kpi-num col-cyan">43</div>
            <div class="kpi-lbl">Verified Competitors</div>
          </div>
          <div class="kpi-box kpi-gold">
            <div class="kpi-num col-gold">12</div>
            <div class="kpi-lbl">Countries · 6 Continents</div>
          </div>
          <div class="kpi-box kpi-violet">
            <div class="kpi-num col-violet">45</div>
            <div class="kpi-lbl">Grand Final Questions</div>
          </div>
          <div class="kpi-box kpi-emerald">
            <div class="kpi-num col-emerald">$2,300+</div>
            <div class="kpi-lbl">Verified Prize Pool</div>
          </div>
        </div>

        <div class="sp-section-label">
          <span class="sp-line"></span>
          <span>9 OFFICIAL SAC 2026 SPONSORS &amp; PRIZE PARTNERS</span>
          <span class="sp-line"></span>
        </div>

        <div class="sp-grid">
          {"".join(cards)}
        </div>
      </div>
      {footer}
    </section>
    """


# =============================================================================
# ACT II — VOICES OF SAC 2026 (SLIDES 05–12)
# =============================================================================
def build_slide_05(logos: Dict[str, ProcessedAsset]) -> str:
    header, footer = _slide_chrome(5, "VOICES OF SAC 2026", "rose", logos)
    roster = [
        ("06", "Asanache David", "#1 Gold Medal", "Romania", "RO", "gold"),
        ("07", "Kerem Karagöl", "#2 Silver · #2 Ambassador", "Türkiye", "TR", "silver"),
        ("08", "Barbu Mihai Alexandru", "#3 Silver · Eurasia Duo", "Romania", "RO", "silver"),
        ("09", "Păunescu Liviu-Nicolae", "#4 Silver Medal", "Romania", "RO", "silver"),
        ("10", "Bertea Matei", "#5 Silver Medal", "Romania", "RO", "silver"),
        ("11", "Khalfani Xavier Kamil Susanto", "#1 Ambassador · Bronze", "Indonesia", "ID", "bronze"),
        ("12", "Selma Hanifah", "#3 Ambassador", "Indonesia", "ID", "rose"),
    ]
    rows = []
    for snum, name, tag, country, code, tone in roster:
        rows.append(
            f"""
            <div class="roster-row rtone-{tone}">
              <div class="rr-left">
                <span class="rr-idx">{snum}</span>
                {flag_svg(code, width=30, height=20)}
                <span class="rr-name">{_esc(name)}</span>
              </div>
              <div class="rr-right">
                <span class="rr-badge rbadge-{tone}">{_esc(tag)}</span>
                <span class="rr-country">{_esc(country)}</span>
              </div>
            </div>
            """
        )

    return f"""
    <section class="slide slide-05" data-slide="5">
      <div class="nebula neb-05"></div>
      {starfield_svg(seed=202605, count=165, width=SLIDE_W, height=SLIDE_H)}
      <div class="slide-inner">
        {header}
        <div class="s-head s05-head">
          <h2 class="s-h2 s05-h2">Meet the Students<br/>Behind <span class="col-gold">SAC 2026.</span></h2>
          <p class="s-sub">
            We asked our top medalists and student ambassadors across Romania, Türkiye,
            and Indonesia how they started, how they trained, and their advice for 2027.
          </p>
        </div>

        <div class="roster-divider">
          <span class="rd-line"></span>
          <span>7 FEATURED VOICES · MEDALISTS &amp; AMBASSADORS · SLIDES 06–12</span>
          <span class="rd-line"></span>
        </div>

        <div class="roster-list">
          {"".join(rows)}
        </div>
      </div>
      {footer}
    </section>
    """


def build_spotlight_slide(
    slide_num: int,
    eyebrow_label: str,
    badge_text: str,
    name: str,
    country: str,
    country_code: str,
    accent_key: str,
    accent_hex: str,
    glow_hex: str,
    pull_quote: str,
    qa_blocks: List[tuple[str, str]],
    logos: Dict[str, ProcessedAsset],
    portrait: Optional[ProcessedAsset] = None,
    crest_rank: str = "",
    crest_sub: str = "",
    school: Optional[str] = None,
    handle: Optional[str] = None,
    portrait_pos: str = "center 20%",
) -> str:
    header, footer = _slide_chrome(slide_num, eyebrow_label, accent_key, logos)

    # Identity credit lines (strictly honoring each student's exact credit specification)
    credit_parts = [f'<span class="id-country">{flag_svg(country_code, width=26, height=18)}<span>{_esc(country)}</span></span>']
    if school:
        credit_parts.append(f'<span class="id-sep">·</span><span class="id-school">{_esc(school)}</span>')
    if handle:
        credit_parts.append(f'<span class="id-handle">{_esc(handle)}</span>')

    if portrait is not None:
        media_block = f"""
        <div class="portrait-frame pframe-{accent_key}">
          <img src="{portrait.data_uri}" alt="{_esc(name)}"
               style="object-fit: cover; object-position: {portrait_pos};"/>
        </div>
        """
        header_cls = "spot-identity has-portrait"
    else:
        media_block = f"""
        <div class="crest-wrap">
          {medal_crest_svg(crest_rank, crest_sub, accent_hex, glow_hex)}
        </div>
        """
        header_cls = "spot-identity has-crest"

    # Optional school line on a clean second subline if school is long so nothing crowds
    if school and handle:
        meta_html = f"""
          <div class="id-meta-row">
            <span class="id-country">{flag_svg(country_code, width=26, height=18)}<span>{_esc(country)}</span></span>
            <span class="id-handle-pill">{_esc(handle)}</span>
          </div>
          <div class="id-school-line">{_esc(school)}</div>
        """
    elif school:
        meta_html = f"""
          <div class="id-meta-row">
            <span class="id-country">{flag_svg(country_code, width=26, height=18)}<span>{_esc(country)}</span></span>
          </div>
          <div class="id-school-line">{_esc(school)}</div>
        """
    elif handle:
        meta_html = f"""
          <div class="id-meta-row">
            <span class="id-country">{flag_svg(country_code, width=26, height=18)}<span>{_esc(country)}</span></span>
            <span class="id-handle-pill">{_esc(handle)}</span>
          </div>
        """
    else:
        meta_html = f"""
          <div class="id-meta-row">
            <span class="id-country">{flag_svg(country_code, width=26, height=18)}<span>{_esc(country)}</span></span>
          </div>
        """

    qa_html = []
    for label, text in qa_blocks:
        qa_html.append(
            f"""
            <div class="qa-card">
              <div class="qa-label" style="color:{accent_hex};">{_esc(label)}</div>
              <p class="qa-body">“{_esc(text)}”</p>
            </div>
            """
        )

    name_cls = "spot-name spot-name-long" if len(name) >= 24 else "spot-name"

    return f"""
    <section class="slide slide-spot slide-{slide_num:02d}" data-slide="{slide_num}">
      <div class="nebula neb-spot-{accent_key}"></div>
      {starfield_svg(seed=202600 + slide_num, count=140, width=SLIDE_W, height=SLIDE_H)}
      <div class="slide-inner spot-inner">
        {header}

        <div class="{header_cls}">
          {media_block}
          <div class="spot-id-text">
            <div class="medal-pill mpill-{accent_key}">{_esc(badge_text)}</div>
            <h2 class="{name_cls}">{_esc(name)}</h2>
            {meta_html}
          </div>
        </div>

        <div class="pull-quote-card" style="border-left-color:{accent_hex};">
          <div class="pq-mark" style="color:{accent_hex};">“</div>
          <blockquote class="pq-text">{_esc(pull_quote)}</blockquote>
        </div>

        <div class="qa-stack {'qa-stack-portrait' if portrait is not None else ''}">
          {"".join(qa_html)}
        </div>
      </div>
      {footer}
    </section>
    """


# =============================================================================
# ACT III — STILL BUILDING: 2027 ROADMAP (SLIDE 13)
# =============================================================================
def build_slide_13(logos: Dict[str, ProcessedAsset]) -> str:
    header, footer = _slide_chrome(13, "WE'RE JUST GETTING STARTED", "emerald", logos)
    milestones = [
        (
            "01",
            "TONIGHT · DEC 31 (23:59)",
            "rose",
            "Final Hours: Marketing & Observational Team",
            "Applications close tonight at midnight — help launch MOTD (Map of the Day) & our new night-sky section.",
        ),
        (
            "02",
            "EARLY JANUARY",
            "cyan",
            "Archive Vector Figures, POTDs & Handouts",
            "Finishing our remaining archive vector figures, rolling out fresh POTD rotations, and publishing new first-principles handouts.",
        ),
        (
            "03",
            "MONDAY · JAN 11",
            "violet",
            "Season 1 Student Ambassador Challenge",
            "Sponsored 2027 prize pool + verified official certificates for student leaders sharing astrophysics globally.",
        ),
        (
            "04",
            "FEBRUARY 2027",
            "emerald",
            "Supernova Winter Cup 2027",
            "Our next international astrophysics Olympiad competition — bigger reach, fresh problems, global leaderboard.",
        ),
    ]
    items_html = []
    for idx, date_pill, tone, title, desc in milestones:
        items_html.append(
            f"""
            <div class="tl-item tl-{tone}">
              <div class="tl-node node-{tone}">{idx}</div>
              <div class="tl-card tcard-{tone}">
                <div class="tl-date-pill dpill-{tone}">{_esc(date_pill)}</div>
                <div class="tl-title">{_esc(title)}</div>
                <p class="tl-desc">{_esc(desc)}</p>
              </div>
            </div>
            """
        )

    return f"""
    <section class="slide slide-13" data-slide="13">
      <div class="nebula neb-13"></div>
      {starfield_svg(seed=202613, count=175, width=SLIDE_W, height=SLIDE_H)}
      <div class="slide-inner">
        {header}
        <div class="s-head s13-head">
          <h2 class="s-h2">2026 Was Just the <span class="col-emerald">Launchpad.</span></h2>
          <p class="s-sub">
            We're nowhere near done — here's what drops next on <strong>supernovaguide.com</strong>:
          </p>
        </div>

        <div class="timeline-wrap">
          <div class="timeline-rail"></div>
          {"".join(items_html)}
        </div>

        <div class="cta-strip">
          <div class="cta-main">Train free today at <span class="col-cyan">supernovaguide.com</span> <span class="cta-bio">(link in bio)</span></div>
          <div class="cta-sub">Clear skies in 2027 :) <span class="cta-sep">·</span> <span class="col-gold">@supernovaguide</span></div>
        </div>
      </div>
      {footer}
    </section>
    """


# =============================================================================
# CAROUSEL STYLESHEET & DOCUMENT BUILDER
# =============================================================================
def build_carousel_html(
    t: RepoTelemetry,
    logos: Dict[str, ProcessedAsset],
    portraits: Dict[str, ProcessedAsset],
    svgs: Dict[str, ProcessedAsset],
    captures: Dict[str, ProcessedAsset],
) -> str:
    slides = [
        build_slide_01(t, logos),
        build_slide_02(t, logos, svgs),
        build_slide_03(logos, captures),
        build_slide_04(logos),
        build_slide_05(logos),
        # Slide 06 — Asanache David (#1 Gold · Romania · WITH PORTRAIT · NO IG, NO school)
        build_spotlight_slide(
            slide_num=6,
            eyebrow_label="PODIUM SPOTLIGHT",
            badge_text="#1 GOLD MEDAL · GRAND CHAMPION",
            name="Asanache David",
            country="Romania",
            country_code="RO",
            accent_key="gold",
            accent_hex="#FFCF5C",
            glow_hex="#FF9F45",
            pull_quote="Never limit yourself to a syllabus — the real beauty of astronomy shows up when you learn out of curiosity.",
            qa_blocks=[
                (
                    "THE SPARK",
                    "It started in 6th grade after watching science videos online — I realized my intense need to explain what happens around me and uncover what's hidden in the Universe could be fulfilled through physics and astronomy, leading me straight into Olympiads.",
                ),
                (
                    "SAC 2026 & PREP",
                    "Preparation came from genuinely having fun with astronomy — mostly solving POTDs and the mock test. The Grand Final was a great test of time management under real competition pressure.",
                ),
                (
                    "ADVICE FOR 2027",
                    "Try contests even when they look impossible at first. Enjoy them as much as possible, challenge yourself, and learn from every mistake.",
                ),
            ],
            logos=logos,
            portrait=portraits.get("asanache_david"),
            portrait_pos="center 20%",
        ),
        # Slide 07 — Kerem Karagöl (#2 Silver · Team Tefla · #2 Ambassador)
        build_spotlight_slide(
            slide_num=7,
            eyebrow_label="PODIUM & AMBASSADOR SPOTLIGHT",
            badge_text="#2 SILVER · TEAM TEFLA · #2 AMBASSADOR",
            name="Kerem Karagöl",
            country="Türkiye",
            country_code="TR",
            school="TÜBİTAK Science High School",
            accent_key="silver",
            accent_hex="#9CC8FF",
            glow_hex="#35E6FF",
            pull_quote="You can't grow without being challenged — study one stage ahead, and understand the 'why' behind every formula.",
            qa_blocks=[
                (
                    "THE SPARK",
                    "My interest in astrophysics took off through the Turkish National Astronomy & Astrophysics Olympiad. In my prep year I didn't even pass the first stage — I got motivated over the summer, pushed hard, and here I am now.",
                ),
                (
                    "TEAM TEFLA & PREP",
                    "Competing with Yusuf in The POTD War was unforgettable — knowing each other's strengths made tough problems reassuring. Working through past medal rounds and Supernova Guide's POTD series right before my national medal exam helped massively.",
                ),
                (
                    "ADVICE FOR 2027",
                    "Don't memorize formulas blindly — see how they're derived so you can apply and rebuild them. And never let rankings dull your curiosity.",
                ),
            ],
            logos=logos,
            crest_rank="#2",
            crest_sub="SILVER",
        ),
        # Slide 08 — Barbu Mihai Alexandru (#3 Silver · Eurasia Duo · @altak.bm)
        build_spotlight_slide(
            slide_num=8,
            eyebrow_label="PODIUM SPOTLIGHT",
            badge_text="#3 SILVER · EURASIA DUO",
            name="Barbu Mihai Alexandru",
            country="Romania",
            country_code="RO",
            school='Colegiul Național "Ion C. Brătianu"',
            handle="@altak.bm",
            accent_key="silver",
            accent_hex="#9CC8FF",
            glow_hex="#B39CD0",
            pull_quote="Competitions are about intuition and connecting ideas — not just grinding through memorized equations.",
            qa_blocks=[
                (
                    "THE SPARK",
                    "In 6th grade, my physics teacher asked if I wanted to try the astronomy olympiad. I went to the county stage in 2024, qualified for nationals, met great people, and placed 2nd — after that I knew I wanted to keep competing.",
                ),
                (
                    "EURASIA DUO (ROMANIA × MONGOLIA)",
                    "Getting randomly paired with someone from another country was such a fun, unexpected experience. Even across time zones and different problem-solving styles, we clicked immediately and took 3rd in The POTD War.",
                ),
                (
                    "ADVICE FOR 2027",
                    "Focus on understanding the concepts behind the problems — it gets way easier to improve when you enjoy the process alongside people who share your passion.",
                ),
            ],
            logos=logos,
            crest_rank="#3",
            crest_sub="SILVER",
        ),
        # Slide 09 — Păunescu Liviu-Nicolae (#4 Silver · Romania · WITH PORTRAIT · placeholder IG)
        build_spotlight_slide(
            slide_num=9,
            eyebrow_label="PODIUM SPOTLIGHT",
            badge_text="#4 SILVER MEDAL",
            name="Păunescu Liviu-Nicolae",
            country="Romania",
            country_code="RO",
            handle="[INSERT_LIVIU_IG_HANDLE_OR_REMOVE]",
            accent_key="silver",
            accent_hex="#9CC8FF",
            glow_hex="#35E6FF",
            pull_quote="Even as a little kid, I used to stay up late watching the stars from my grandmother's garden.",
            qa_blocks=[
                (
                    "THE SPARK",
                    "I've always loved astronomy — those late nights under the sky sparked a fascination that never really left.",
                ),
                (
                    "SAC 2026 & PREP",
                    "I solved as many celestial mechanics problems as I could in the two days leading up to the competition. The Grand Final was super engaging — especially the story woven through the problems.",
                ),
                (
                    "ADVICE FOR 2027",
                    "Always nail the easy problems cleanly first because they're essentially guaranteed points — and on the harder ones, write down every relevant physical formula you know and work forward from there.",
                ),
            ],
            logos=logos,
            portrait=portraits.get("liviu_paunescu"),
            portrait_pos="center 20%",
        ),
        # Slide 10 — Bertea Matei (#5 Silver · Romania)
        build_spotlight_slide(
            slide_num=10,
            eyebrow_label="PODIUM SPOTLIGHT",
            badge_text="#5 SILVER MEDAL",
            name="Bertea Matei",
            country="Romania",
            country_code="RO",
            accent_key="silver",
            accent_hex="#9CC8FF",
            glow_hex="#35E6FF",
            pull_quote="Never back down, never give up — stop stalling and get to work.",
            qa_blocks=[
                (
                    "THE SPARK",
                    "Pure curiosity and passion from a young age — sparked by falling down late-night space video rabbit holes and wanting to understand how the universe actually works.",
                ),
                (
                    "SAC 2026 & PREP",
                    "Organized formula sheets, steady problem practice, and a healthy dose of hope and prayers heading into The POTD War.",
                ),
                (
                    "ADVICE FOR 2027",
                    "Keep showing up, stay disciplined even when it gets tough, and put in the work.",
                ),
            ],
            logos=logos,
            crest_rank="#5",
            crest_sub="SILVER",
        ),
        # Slide 11 — Khalfani Xavier Kamil Susanto (#1 Ambassador · Bronze · Indonesia)
        build_spotlight_slide(
            slide_num=11,
            eyebrow_label="AMBASSADOR SPOTLIGHT",
            badge_text="#1 SAC 2026 AMBASSADOR · BRONZE MEDAL",
            name="Khalfani Xavier Kamil Susanto",
            country="Indonesia",
            country_code="ID",
            accent_key="bronze",
            accent_hex="#F0A875",
            glow_hex="#FF75C3",
            pull_quote="Scientific knowledge becomes more meaningful when it is shared.",
            qa_blocks=[
                (
                    "THE SPARK",
                    "I first entered astronomy through Earth Science Olympiads. What started as competition prep quickly turned into genuine curiosity about celestial mechanics and the physics governing celestial objects.",
                ),
                (
                    "WHY SHARE ASTRONOMY",
                    "I love introducing opportunities like SAC 2026 so astronomy feels accessible to students in my community who have never considered entering an international competition.",
                ),
                (
                    "ADVICE FOR 2027",
                    "Don't be intimidated by how advanced astrophysics looks at first — build strong math and physics fundamentals, stay curious, and enjoy discovering how the universe works.",
                ),
            ],
            logos=logos,
            crest_rank="#1",
            crest_sub="AMBASSADOR",
        ),
        # Slide 12 — Selma Hanifah (#3 Ambassador · Indonesia · STRICTLY name + country only!)
        build_spotlight_slide(
            slide_num=12,
            eyebrow_label="AMBASSADOR SPOTLIGHT",
            badge_text="#3 SAC 2026 AMBASSADOR",
            name="Selma Hanifah",
            country="Indonesia",
            country_code="ID",
            accent_key="rose",
            accent_hex="#FF75C3",
            glow_hex="#B39CD0",
            pull_quote="Don't be scared to ask for help — it's completely normal not to understand everything at first.",
            qa_blocks=[
                (
                    "THE SPARK",
                    "I've always been fascinated by the universe, so when I found out my school had an Astronomy Club I joined immediately. Astrophysics felt tricky at first, and I slowly got the hang of it thanks to my talented seniors.",
                ),
                (
                    "WHY SHARE ASTRONOMY",
                    "Competing showed me how few students join astronomy competitions compared to other sciences — for a subject this fascinating, it deserves way more participants.",
                ),
                (
                    "ADVICE FOR 2027",
                    "Lean on peers and seniors when you're stuck — that support makes all the difference. See you guys in the Winter Cup!",
                ),
            ],
            logos=logos,
            crest_rank="#3",
            crest_sub="AMBASSADOR",
        ),
        build_slide_13(logos),
    ]

    css = f"""
    @page {{
      size: {SLIDE_W}px {SLIDE_H}px;
      margin: 0;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    html, body {{
      margin: 0;
      padding: 0;
      background: #0A0A0C;
      color: #F2F5FA;
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      -webkit-font-smoothing: antialiased;
      text-rendering: geometricPrecision;
      print-color-adjust: exact;
      -webkit-print-color-adjust: exact;
    }}

    .slide {{
      position: relative;
      width: {SLIDE_W}px;
      height: {SLIDE_H}px;
      overflow: hidden;
      background: radial-gradient(circle at 50% 10%, #0E1324 0%, #0A0A0C 64%, #07080B 100%);
      page-break-after: always;
      break-after: page;
    }}
    .slide:last-child {{
      page-break-after: auto;
      break-after: auto;
    }}

    .starfield, .nebula {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
    }}
    .nebula {{ z-index: 0; }}
    .starfield {{ z-index: 1; }}

    /* Ambient Glows — Restrained Dark Astrophysics Palette */
    .neb-01 {{
      background:
        radial-gradient(ellipse 680px 440px at 84% 14%, rgba(53, 230, 255, 0.14) 0%, transparent 72%),
        radial-gradient(ellipse 620px 460px at 14% 72%, rgba(179, 156, 208, 0.12) 0%, transparent 72%),
        radial-gradient(ellipse 520px 320px at 56% 90%, rgba(255, 207, 92, 0.10) 0%, transparent 70%);
    }}
    .neb-02 {{
      background:
        radial-gradient(ellipse 660px 420px at 80% 14%, rgba(53, 230, 255, 0.13) 0%, transparent 72%),
        radial-gradient(ellipse 640px 440px at 18% 82%, rgba(179, 156, 208, 0.11) 0%, transparent 72%);
    }}
    .neb-03 {{
      background:
        radial-gradient(ellipse 680px 420px at 82% 16%, rgba(43, 227, 138, 0.12) 0%, transparent 72%),
        radial-gradient(ellipse 620px 440px at 16% 78%, rgba(53, 230, 255, 0.11) 0%, transparent 72%);
    }}
    .neb-04 {{
      background:
        radial-gradient(ellipse 700px 440px at 80% 16%, rgba(255, 207, 92, 0.14) 0%, transparent 72%),
        radial-gradient(ellipse 620px 440px at 18% 80%, rgba(53, 230, 255, 0.10) 0%, transparent 72%);
    }}
    .neb-05 {{
      background:
        radial-gradient(ellipse 660px 440px at 80% 16%, rgba(255, 207, 92, 0.12) 0%, transparent 72%),
        radial-gradient(ellipse 640px 440px at 18% 82%, rgba(255, 117, 195, 0.12) 0%, transparent 72%);
    }}
    .neb-spot-gold {{
      background:
        radial-gradient(ellipse 660px 440px at 18% 18%, rgba(255, 207, 92, 0.15) 0%, transparent 72%),
        radial-gradient(ellipse 600px 440px at 86% 82%, rgba(53, 230, 255, 0.08) 0%, transparent 72%);
    }}
    .neb-spot-silver {{
      background:
        radial-gradient(ellipse 660px 440px at 20% 18%, rgba(156, 200, 255, 0.13) 0%, transparent 72%),
        radial-gradient(ellipse 600px 440px at 84% 82%, rgba(179, 156, 208, 0.10) 0%, transparent 72%);
    }}
    .neb-spot-bronze {{
      background:
        radial-gradient(ellipse 660px 440px at 20% 18%, rgba(240, 168, 117, 0.14) 0%, transparent 72%),
        radial-gradient(ellipse 600px 440px at 84% 82%, rgba(255, 117, 195, 0.10) 0%, transparent 72%);
    }}
    .neb-spot-rose {{
      background:
        radial-gradient(ellipse 660px 440px at 20% 18%, rgba(255, 117, 195, 0.14) 0%, transparent 72%),
        radial-gradient(ellipse 600px 440px at 84% 82%, rgba(179, 156, 208, 0.12) 0%, transparent 72%);
    }}
    .neb-13 {{
      background:
        radial-gradient(ellipse 680px 440px at 82% 16%, rgba(43, 227, 138, 0.13) 0%, transparent 72%),
        radial-gradient(ellipse 640px 440px at 18% 82%, rgba(53, 230, 255, 0.11) 0%, transparent 72%),
        radial-gradient(ellipse 460px 300px at 52% 96%, rgba(255, 207, 92, 0.08) 0%, transparent 72%);
    }}

    /* Accent Text Helpers (Solid colors so Canva PDF preserves 100% editable vector text) */
    .col-cyan {{ color: #35E6FF; }}
    .col-gold {{ color: #FFCF5C; }}
    .col-violet {{ color: #C5AEEC; }}
    .col-emerald {{ color: #2BE38A; }}
    .col-rose {{ color: #FF75C3; }}

    .slide-inner {{
      position: relative;
      z-index: 3;
      width: 100%;
      height: 100%;
      padding: 46px 60px 88px;
      display: flex;
      flex-direction: column;
    }}

    /* =========================================================================
       GLOBAL CHROME (SLIDES 02–13)
       ========================================================================= */
    .chrome-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 18px;
      flex-shrink: 0;
    }}
    .eyebrow-pill {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      padding: 8px 16px;
      border-radius: 999px;
      background: rgba(21, 22, 26, 0.88);
    }}
    .pill-cyan {{ border: 1px solid rgba(53, 230, 255, 0.36); color: #6CEEFF; }}
    .pill-gold {{ border: 1px solid rgba(255, 207, 92, 0.38); color: #FFD97D; }}
    .pill-violet {{ border: 1px solid rgba(179, 156, 208, 0.40); color: #D7C6F2; }}
    .pill-emerald {{ border: 1px solid rgba(43, 227, 138, 0.36); color: #63F0AC; }}
    .pill-rose {{ border: 1px solid rgba(255, 117, 195, 0.38); color: #FF9BD5; }}
    .pill-silver {{ border: 1px solid rgba(156, 200, 255, 0.38); color: #C2DEFF; }}
    .pill-bronze {{ border: 1px solid rgba(240, 168, 117, 0.40); color: #F7C19A; }}

    .pill-dot {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      flex-shrink: 0;
    }}
    .dot-cyan {{ background: #35E6FF; box-shadow: 0 0 10px rgba(53, 230, 255, 0.8); }}
    .dot-gold {{ background: #FFCF5C; box-shadow: 0 0 10px rgba(255, 207, 92, 0.8); }}
    .dot-violet {{ background: #B39CD0; box-shadow: 0 0 10px rgba(179, 156, 208, 0.8); }}
    .dot-emerald {{ background: #2BE38A; box-shadow: 0 0 10px rgba(43, 227, 138, 0.8); }}
    .dot-rose {{ background: #FF75C3; box-shadow: 0 0 10px rgba(255, 117, 195, 0.8); }}
    .dot-silver {{ background: #9CC8FF; box-shadow: 0 0 10px rgba(156, 200, 255, 0.8); }}
    .dot-bronze {{ background: #F0A875; box-shadow: 0 0 10px rgba(240, 168, 117, 0.8); }}

    .chrome-brand-mini {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-family: 'Space Mono', monospace;
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: #8E99AD;
    }}
    .mini-logo {{
      width: 30px;
      height: 30px;
      border-radius: 50%;
      border: 1px solid rgba(255,255,255,0.16);
    }}

    .slide-footer {{
      position: absolute;
      left: 60px;
      right: 60px;
      bottom: 26px;
      height: 44px;
      z-index: 4;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-top: 1px solid rgba(255, 255, 255, 0.10);
      padding-top: 12px;
    }}
    .footer-left {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      color: #8C97AB;
      letter-spacing: 0.05em;
    }}
    .footer-url {{ color: #C2CCDC; font-weight: 700; }}
    .footer-dot {{ color: rgba(255,255,255,0.3); }}
    .footer-right {{
      display: inline-flex;
      align-items: center;
      gap: 14px;
    }}
    .progress-segs {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }}
    .pseg {{
      width: 11px;
      height: 4px;
      border-radius: 99px;
      background: rgba(255, 255, 255, 0.14);
    }}
    .pseg.done {{
      background: rgba(53, 230, 255, 0.42);
    }}
    .pseg.active {{
      width: 24px;
      background: #35E6FF;
      box-shadow: 0 0 8px rgba(53, 230, 255, 0.7);
    }}
    .footer-counter {{
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      color: #B4C0D4;
      letter-spacing: 0.06em;
    }}

    /* Section Headings */
    .s-head {{
      margin-bottom: 22px;
      flex-shrink: 0;
    }}
    .s-h2 {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 56px;
      font-weight: 800;
      line-height: 1.06;
      letter-spacing: -0.025em;
      color: #FFFFFF;
      margin-bottom: 10px;
    }}
    .s-sub {{
      font-size: 23.5px;
      font-weight: 400;
      line-height: 1.40;
      color: #C3CCD9;
    }}
    .s-sub strong {{ color: #FFFFFF; font-weight: 600; }}

    /* =========================================================================
       SLIDE 01 — FLAGSHIP COVER
       ========================================================================= */
    .s01-inner {{
      padding: 52px 62px 44px;
      justify-content: space-between;
    }}
    .s01-top {{
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 20px;
    }}
    .s01-top-left {{
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      gap: 12px;
    }}
    .s01-launch-pill {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.09em;
      color: #FFD97D;
      background: rgba(255, 207, 92, 0.10);
      border: 1px solid rgba(255, 207, 92, 0.30);
      padding: 7px 14px;
      border-radius: 10px;
    }}
    .s01-logo-ring {{
      width: 118px;
      height: 118px;
      border-radius: 50%;
      padding: 7px;
      background: rgba(21, 22, 26, 0.90);
      border: 1.5px solid rgba(53, 230, 255, 0.34);
      box-shadow: 0 0 34px rgba(53, 230, 255, 0.18);
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .s01-logo {{
      width: 100%;
      height: 100%;
      border-radius: 50%;
      object-fit: cover;
    }}
    .s01-hero {{
      margin-top: 8px;
    }}
    .s01-h1 {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 88px;
      font-weight: 800;
      line-height: 0.99;
      letter-spacing: -0.032em;
      color: #FFFFFF;
      margin-bottom: 20px;
    }}
    .s01-sub {{
      font-size: 26.5px;
      line-height: 1.42;
      color: #C9D2E0;
      max-width: 880px;
    }}
    .s01-sub strong {{ color: #FFFFFF; font-weight: 700; }}

    .s01-stats-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 20px;
      margin-top: 12px;
    }}
    .stat-chip {{
      background: rgba(21, 22, 26, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 22px;
      padding: 24px 28px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
      position: relative;
      overflow: hidden;
    }}
    .stat-chip::before {{
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 3px;
    }}
    .chip-cyan::before {{ background: #35E6FF; }}
    .chip-violet::before {{ background: #B39CD0; }}
    .chip-gold::before {{ background: #FFCF5C; }}
    .chip-emerald::before {{ background: #2BE38A; }}
    .chip-num {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 52px;
      font-weight: 800;
      line-height: 1.05;
      letter-spacing: -0.025em;
      margin-bottom: 6px;
    }}
    .chip-title {{
      font-size: 23px;
      font-weight: 700;
      color: #F4F7FC;
      margin-bottom: 4px;
    }}
    .chip-sub {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      color: #93A0B4;
    }}

    .s01-arc-wrap {{
      width: 100%;
      margin: 4px 0 -4px;
    }}
    .cover-orbit-svg {{
      width: 100%;
      height: 176px;
      display: block;
    }}
    .s01-bottom {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-top: 1px solid rgba(255, 255, 255, 0.11);
      padding-top: 18px;
    }}
    .s01-handle {{
      font-family: 'Space Mono', monospace;
      font-size: 15px;
      color: #93A0B4;
    }}
    .s01-swipe {{
      font-family: 'Space Mono', monospace;
      font-size: 15.5px;
      font-weight: 700;
      color: #6CEEFF;
      background: rgba(53, 230, 255, 0.10);
      border: 1px solid rgba(53, 230, 255, 0.30);
      padding: 9px 18px;
      border-radius: 999px;
    }}

    /* =========================================================================
       SLIDE 02 — PROBLEM BANK & GEOGEBRA VECTOR ENGINE
       ========================================================================= */
    .s02-tele-bar {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 16px;
      margin-bottom: 20px;
      flex-shrink: 0;
    }}
    .tele-card {{
      background: rgba(21, 22, 26, 0.90);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 18px;
      padding: 16px 20px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }}
    .tc-cyan {{ border-top: 3px solid #35E6FF; }}
    .tc-violet {{ border-top: 3px solid #B39CD0; }}
    .tc-gold {{ border-top: 3px solid #FFCF5C; }}
    .tele-val {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 40px;
      font-weight: 800;
      line-height: 1.08;
      margin-bottom: 4px;
    }}
    .tele-lbl {{
      font-size: 18px;
      font-weight: 700;
      color: #F4F7FC;
      margin-bottom: 3px;
    }}
    .tele-meta {{
      font-family: 'Space Mono', monospace;
      font-size: 12.5px;
      color: #93A0B4;
      line-height: 1.3;
    }}

    .s02-proof-grid {{
      display: flex;
      flex-direction: column;
      gap: 16px;
      flex: 1;
      min-height: 0;
    }}
    .s02-proof-top {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      height: 276px;
      flex-shrink: 0;
      overflow: hidden;
    }}
    .svg-specimen {{
      background: rgba(21, 22, 26, 0.92);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 20px;
      padding: 12px 14px 14px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      min-height: 0;
      overflow: hidden;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }}
    .spec-wide {{
      flex: 1;
      min-height: 0;
      height: 312px;
      overflow: hidden;
    }}
    .spec-bar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-shrink: 0;
    }}
    .spec-tag {{
      font-family: 'Space Mono', monospace;
      font-size: 12.5px;
      font-weight: 700;
      letter-spacing: 0.07em;
      padding: 4px 10px;
      border-radius: 999px;
    }}
    .tag-cyan {{ background: rgba(53, 230, 255, 0.14); color: #6CEEFF; border: 1px solid rgba(53, 230, 255, 0.34); }}
    .tag-gold {{ background: rgba(255, 207, 92, 0.14); color: #FFD97D; border: 1px solid rgba(255, 207, 92, 0.34); }}
    .tag-violet {{ background: rgba(179, 156, 208, 0.16); color: #D7C6F2; border: 1px solid rgba(179, 156, 208, 0.36); }}
    .spec-src {{
      font-family: 'Space Mono', monospace;
      font-size: 12.5px;
      color: #9AA6BA;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .spec-plate {{
      flex: 1;
      min-height: 0;
      height: 100%;
      background: #FFFFFF;
      border-radius: 13px;
      padding: 6px 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
      border: 1px solid rgba(255, 255, 255, 0.25);
    }}
    .spec-plate img {{
      width: 100%;
      height: 100%;
      max-width: 100%;
      max-height: 100%;
      object-fit: contain;
      display: block;
    }}
    .spec-plate-wide {{
      padding: 6px 14px;
    }}

    .s02-callout {{
      margin-top: 16px;
      background: rgba(21, 22, 26, 0.88);
      border: 1px solid rgba(53, 230, 255, 0.28);
      border-radius: 16px;
      padding: 15px 20px;
      display: flex;
      align-items: center;
      gap: 12px;
      font-size: 20px;
      color: #D2DBE8;
      flex-shrink: 0;
    }}
    .s02-callout strong {{ color: #FFFFFF; }}
    .callout-dot {{
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: #35E6FF;
      box-shadow: 0 0 12px rgba(53, 230, 255, 0.9);
      flex-shrink: 0;
    }}

    /* =========================================================================
       SLIDE 03 — INTERACTIVE FEATURES WITH REAL UI SCREENSHOTS
       ========================================================================= */
    .s03-head {{ margin-bottom: 16px; }}
    .ui-showcase-card {{
      background: rgba(21, 22, 26, 0.90);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 22px;
      padding: 16px 18px 18px;
      margin-bottom: 16px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }}
    .sc-cyan {{ border-top: 2.5px solid rgba(53, 230, 255, 0.72); }}
    .sc-emerald {{ border-top: 2.5px solid rgba(43, 227, 138, 0.72); }}
    .sc-meta-row {{
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 12px;
    }}
    .sc-title {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 26px;
      font-weight: 800;
      color: #FFFFFF;
      line-height: 1.15;
      margin-bottom: 4px;
    }}
    .sc-desc {{
      font-size: 21px;
      color: #BCC6D6;
      line-height: 1.32;
    }}
    .sc-pill {{
      font-family: 'Space Mono', monospace;
      font-size: 12.5px;
      font-weight: 700;
      letter-spacing: 0.08em;
      padding: 6px 12px;
      border-radius: 999px;
      flex-shrink: 0;
    }}
    .pill-cyan-soft {{ background: rgba(53, 230, 255, 0.12); color: #6CEEFF; border: 1px solid rgba(53, 230, 255, 0.34); }}
    .pill-emerald-soft {{ background: rgba(43, 227, 138, 0.12); color: #63F0AC; border: 1px solid rgba(43, 227, 138, 0.34); }}

    .browser-bezel {{
      background: #0A0C12;
      border: 1px solid rgba(255, 255, 255, 0.14);
      border-radius: 14px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
    }}
    .bezel-tall {{ height: 322px; }}
    .dual-bezels {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
    }}
    .bezel-half {{ height: 242px; }}
    .bezel-bar {{
      height: 28px;
      background: #141722;
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
      padding: 0 12px;
      display: flex;
      align-items: center;
      gap: 10px;
      flex-shrink: 0;
    }}
    .b-dots {{
      display: inline-flex;
      gap: 5px;
    }}
    .b-dots i {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      display: block;
    }}
    .b-dots i:nth-child(1) {{ background: #FF5F57; }}
    .b-dots i:nth-child(2) {{ background: #FEBC2E; }}
    .b-dots i:nth-child(3) {{ background: #28C840; }}
    .b-url {{
      font-family: 'Space Mono', monospace;
      font-size: 11.5px;
      color: #8E99AD;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .bezel-img-wrap {{
      flex: 1;
      min-height: 0;
      overflow: hidden;
      background: #08090D;
      position: relative;
    }}
    .bezel-img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center center;
      display: block;
    }}
    .bezel-planet-img {{
      width: 106%;
      height: 100%;
      margin-left: -6%;
      object-fit: cover;
      object-position: center bottom;
    }}
    .bezel-focus-workbench {{
      width: 138%;
      height: auto;
      margin-left: -37.5%;
      margin-top: -22px;
      display: block;
    }}
    .bezel-focus-problem {{
      width: 138%;
      height: auto;
      margin-left: -37.5%;
      margin-top: -62px;
      display: block;
    }}

    .micro-pills-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      margin-top: auto;
    }}
    .micro-pill {{
      background: rgba(21, 22, 26, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 14px;
      padding: 13px 16px;
      display: flex;
      align-items: center;
      gap: 12px;
      font-size: 20px;
      font-weight: 600;
      color: #E7EDF6;
    }}
    .micro-pill svg {{ flex-shrink: 0; }}

    /* =========================================================================
       SLIDE 04 — SAC 2026 & 9 OFFICIAL SPONSORS
       ========================================================================= */
    .s04-head {{ margin-bottom: 18px; }}
    .kpi-ribbon {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 14px;
      margin-bottom: 22px;
      flex-shrink: 0;
    }}
    .kpi-box {{
      background: rgba(21, 22, 26, 0.90);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 18px;
      padding: 16px 14px;
      text-align: center;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }}
    .kpi-cyan {{ border-top: 3px solid #35E6FF; }}
    .kpi-gold {{ border-top: 3px solid #FFCF5C; }}
    .kpi-violet {{ border-top: 3px solid #B39CD0; }}
    .kpi-emerald {{ border-top: 3px solid #2BE38A; }}
    .kpi-num {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 42px;
      font-weight: 800;
      line-height: 1.05;
      margin-bottom: 6px;
    }}
    .kpi-lbl {{
      font-family: 'Space Mono', monospace;
      font-size: 12.5px;
      font-weight: 700;
      color: #B4C0D4;
      line-height: 1.25;
    }}

    .sp-section-label {{
      display: flex;
      align-items: center;
      gap: 14px;
      margin-bottom: 16px;
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.10em;
      color: #FFD97D;
      flex-shrink: 0;
    }}
    .sp-line {{
      flex: 1;
      height: 1px;
      background: rgba(255, 207, 92, 0.25);
    }}

    .sp-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 16px;
      flex: 1;
      min-height: 0;
    }}
    .sp-card {{
      background: rgba(21, 22, 26, 0.90);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 20px;
      padding: 16px 14px 14px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      text-align: center;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }}
    .sp-logo-stage {{
      flex: 1;
      width: 100%;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 6px 4px;
    }}
    .sp-img {{
      object-fit: contain;
      display: block;
    }}
    .sp-pavonis {{
      filter: drop-shadow(0 0 10px rgba(120, 190, 255, 0.32));
    }}
    .sp-dual {{
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 12px;
    }}
    .sp-photopills {{
      display: inline-flex;
      align-items: center;
      gap: 11px;
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 27px;
      font-weight: 800;
      color: #FFFFFF;
      letter-spacing: -0.02em;
    }}
    .sp-info {{
      width: 100%;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      padding-top: 10px;
      margin-top: 6px;
    }}
    .sp-name {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 20px;
      font-weight: 700;
      color: #FFFFFF;
      line-height: 1.15;
      margin-bottom: 3px;
    }}
    .sp-sub {{
      font-family: 'Space Mono', monospace;
      font-size: 12.5px;
      color: #93A0B4;
    }}

    /* =========================================================================
       SLIDE 05 — VOICES OF SAC 2026 SECTION DIVIDER
       ========================================================================= */
    .s05-head {{ margin-bottom: 24px; }}
    .s05-h2 {{ font-size: 62px; }}
    .roster-divider {{
      display: flex;
      align-items: center;
      gap: 14px;
      margin: 6px 0 22px;
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.10em;
      color: #FF9BD5;
      flex-shrink: 0;
    }}
    .rd-line {{
      flex: 1;
      height: 1px;
      background: rgba(255, 117, 195, 0.28);
    }}
    .roster-list {{
      display: flex;
      flex-direction: column;
      gap: 15px;
      flex: 1;
      justify-content: flex-start;
    }}
    .roster-row {{
      background: rgba(21, 22, 26, 0.90);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 18px;
      padding: 21px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.07);
    }}
    .rtone-gold {{ border-left: 4px solid #FFCF5C; }}
    .rtone-silver {{ border-left: 4px solid #9CC8FF; }}
    .rtone-bronze {{ border-left: 4px solid #F0A875; }}
    .rtone-rose {{ border-left: 4px solid #FF75C3; }}

    .rr-left {{
      display: flex;
      align-items: center;
      gap: 14px;
      min-width: 0;
    }}
    .rr-idx {{
      font-family: 'Space Mono', monospace;
      font-size: 15px;
      font-weight: 700;
      color: #7D899E;
      width: 24px;
      flex-shrink: 0;
    }}
    .rr-name {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 26px;
      font-weight: 800;
      color: #FFFFFF;
      white-space: nowrap;
    }}
    .rr-right {{
      display: flex;
      align-items: center;
      gap: 12px;
      flex-shrink: 0;
    }}
    .rr-badge {{
      font-family: 'Space Mono', monospace;
      font-size: 13px;
      font-weight: 700;
      padding: 6px 12px;
      border-radius: 999px;
      white-space: nowrap;
    }}
    .rbadge-gold {{ background: rgba(255, 207, 92, 0.15); color: #FFD97D; border: 1px solid rgba(255, 207, 92, 0.36); }}
    .rbadge-silver {{ background: rgba(156, 200, 255, 0.13); color: #C2DEFF; border: 1px solid rgba(156, 200, 255, 0.34); }}
    .rbadge-bronze {{ background: rgba(240, 168, 117, 0.15); color: #F7C19A; border: 1px solid rgba(240, 168, 117, 0.36); }}
    .rbadge-rose {{ background: rgba(255, 117, 195, 0.14); color: #FF9BD5; border: 1px solid rgba(255, 117, 195, 0.36); }}
    .rr-country {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      color: #93A0B4;
      width: 96px;
      text-align: right;
    }}

    /* =========================================================================
       SLIDES 06–12 — EDITORIAL STUDENT SPOTLIGHTS
       ========================================================================= */
    .spot-inner {{
      gap: 18px;
    }}
    .spot-identity {{
      display: flex;
      align-items: center;
      gap: 26px;
      flex-shrink: 0;
    }}
    .portrait-frame {{
      width: 225px;
      height: 225px;
      border-radius: 26px;
      padding: 5px;
      background: rgba(21, 22, 26, 0.94);
      flex-shrink: 0;
    }}
    .pframe-gold {{
      border: 2px solid rgba(255, 207, 92, 0.65);
      box-shadow: 0 0 32px rgba(255, 207, 92, 0.22);
    }}
    .pframe-silver {{
      border: 2px solid rgba(156, 200, 255, 0.62);
      box-shadow: 0 0 32px rgba(156, 200, 255, 0.20);
    }}
    .portrait-frame img {{
      width: 100%;
      height: 100%;
      border-radius: 20px;
      display: block;
    }}
    .crest-wrap {{
      width: 136px;
      height: 136px;
      flex-shrink: 0;
    }}
    .crest-svg {{
      width: 136px;
      height: 136px;
      display: block;
    }}

    .spot-id-text {{
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      gap: 10px;
      min-width: 0;
      flex: 1;
    }}
    .medal-pill {{
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.07em;
      padding: 7px 14px;
      border-radius: 999px;
      text-transform: uppercase;
    }}
    .mpill-gold {{ background: rgba(255, 207, 92, 0.14); color: #FFD97D; border: 1px solid rgba(255, 207, 92, 0.42); }}
    .mpill-silver {{ background: rgba(156, 200, 255, 0.13); color: #C5E0FF; border: 1px solid rgba(156, 200, 255, 0.38); }}
    .mpill-bronze {{ background: rgba(240, 168, 117, 0.14); color: #F7C19A; border: 1px solid rgba(240, 168, 117, 0.42); }}
    .mpill-rose {{ background: rgba(255, 117, 195, 0.14); color: #FF9BD5; border: 1px solid rgba(255, 117, 195, 0.42); }}

    .spot-name {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 48px;
      font-weight: 800;
      line-height: 1.04;
      letter-spacing: -0.025em;
      color: #FFFFFF;
    }}
    .spot-name-long {{
      font-size: 42px;
    }}
    .id-meta-row {{
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
    }}
    .id-country {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-size: 22px;
      font-weight: 600;
      color: #D7E0EE;
    }}
    .flag-svg {{
      border-radius: 3px;
      flex-shrink: 0;
      display: inline-block;
    }}
    .id-handle-pill {{
      font-family: 'Space Mono', monospace;
      font-size: 14.5px;
      font-weight: 700;
      color: #6CEEFF;
      background: rgba(53, 230, 255, 0.10);
      border: 1px solid rgba(53, 230, 255, 0.30);
      padding: 5px 12px;
      border-radius: 999px;
    }}
    .id-school-line {{
      font-size: 20px;
      font-weight: 500;
      color: #9AA6BA;
      line-height: 1.28;
    }}

    /* Hero Pull-Quote Card */
    .pull-quote-card {{
      position: relative;
      background: rgba(24, 26, 34, 0.92);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-left: 6px solid #FFCF5C;
      border-radius: 20px;
      padding: 20px 28px 22px 30px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
      flex-shrink: 0;
    }}
    .pq-mark {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 52px;
      font-weight: 800;
      line-height: 0.65;
      margin-bottom: 6px;
      opacity: 0.85;
    }}
    .pq-text {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 31px;
      font-weight: 700;
      line-height: 1.24;
      letter-spacing: -0.015em;
      color: #FFFFFF;
    }}

    /* 3 Crisp Q&A Cards */
    .qa-stack {{
      display: flex;
      flex-direction: column;
      gap: 15px;
      flex: 1;
      justify-content: space-between;
      min-height: 0;
    }}
    .qa-stack-portrait {{
      gap: 12px;
    }}
    .qa-card {{
      background: rgba(21, 22, 26, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.10);
      border-radius: 18px;
      padding: 18px 24px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06);
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }}
    .qa-stack-portrait .qa-card {{
      padding: 15px 22px;
    }}
    .qa-label {{
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.10em;
      text-transform: uppercase;
      margin-bottom: 7px;
    }}
    .qa-body {{
      font-size: 23.5px;
      font-weight: 400;
      line-height: 1.40;
      color: #DFE7F2;
    }}
    .qa-stack-portrait .qa-body {{
      font-size: 22.8px;
      line-height: 1.36;
    }}

    /* =========================================================================
       SLIDE 13 — 2027 ROADMAP
       ========================================================================= */
    .s13-head {{ margin-bottom: 22px; }}
    .timeline-wrap {{
      position: relative;
      display: flex;
      flex-direction: column;
      gap: 18px;
      flex: 1;
      justify-content: center;
      padding-left: 4px;
    }}
    .timeline-rail {{
      position: absolute;
      left: 26px;
      top: 32px;
      bottom: 32px;
      width: 3px;
      background: linear-gradient(180deg, #FF75C3 0%, #35E6FF 35%, #B39CD0 68%, #2BE38A 100%);
      border-radius: 99px;
      opacity: 0.65;
    }}
    .tl-item {{
      position: relative;
      display: flex;
      align-items: center;
      gap: 20px;
    }}
    .tl-node {{
      width: 48px;
      height: 48px;
      border-radius: 50%;
      background: #10131E;
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: 'Space Mono', monospace;
      font-size: 15px;
      font-weight: 700;
      flex-shrink: 0;
      z-index: 2;
    }}
    .node-rose {{ border: 2px solid #FF75C3; color: #FF9BD5; box-shadow: 0 0 18px rgba(255, 117, 195, 0.36); }}
    .node-cyan {{ border: 2px solid #35E6FF; color: #6CEEFF; box-shadow: 0 0 18px rgba(53, 230, 255, 0.34); }}
    .node-violet {{ border: 2px solid #B39CD0; color: #D7C6F2; box-shadow: 0 0 18px rgba(179, 156, 208, 0.34); }}
    .node-emerald {{ border: 2px solid #2BE38A; color: #63F0AC; box-shadow: 0 0 18px rgba(43, 227, 138, 0.34); }}

    .tl-card {{
      flex: 1;
      background: rgba(21, 22, 26, 0.90);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 20px;
      padding: 18px 24px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }}
    .tcard-rose {{ border-color: rgba(255, 117, 195, 0.36); background: rgba(30, 20, 30, 0.90); }}
    .tl-date-pill {{
      display: inline-block;
      font-family: 'Space Mono', monospace;
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 0.08em;
      padding: 5px 12px;
      border-radius: 999px;
      margin-bottom: 8px;
    }}
    .dpill-rose {{ background: rgba(255, 117, 195, 0.18); color: #FF9BD5; border: 1px solid rgba(255, 117, 195, 0.42); }}
    .dpill-cyan {{ background: rgba(53, 230, 255, 0.14); color: #6CEEFF; border: 1px solid rgba(53, 230, 255, 0.36); }}
    .dpill-violet {{ background: rgba(179, 156, 208, 0.16); color: #D7C6F2; border: 1px solid rgba(179, 156, 208, 0.38); }}
    .dpill-emerald {{ background: rgba(43, 227, 138, 0.14); color: #63F0AC; border: 1px solid rgba(43, 227, 138, 0.38); }}

    .tl-title {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 27px;
      font-weight: 800;
      color: #FFFFFF;
      line-height: 1.15;
      margin-bottom: 6px;
    }}
    .tl-desc {{
      font-size: 22.5px;
      color: #CDD6E4;
      line-height: 1.36;
    }}

    .cta-strip {{
      margin-top: 20px;
      background: rgba(18, 24, 36, 0.94);
      border: 1.5px solid rgba(53, 230, 255, 0.38);
      border-radius: 20px;
      padding: 20px 26px;
      text-align: center;
      box-shadow: 0 0 28px rgba(53, 230, 255, 0.12);
      flex-shrink: 0;
    }}
    .cta-main {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 28px;
      font-weight: 800;
      color: #FFFFFF;
      margin-bottom: 6px;
    }}
    .cta-bio {{
      font-weight: 600;
      color: #B4C0D4;
      font-size: 23px;
    }}
    .cta-sub {{
      font-family: 'Space Mono', monospace;
      font-size: 16.5px;
      font-weight: 700;
      color: #CFD8E6;
      letter-spacing: 0.04em;
    }}
    .cta-sep {{ color: rgba(255,255,255,0.35); margin: 0 8px; }}
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>Supernova Guide — 2026 Year in Review (13 Slides)</title>
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link href="{GOOGLE_FONTS_LINK}" rel="stylesheet"/>
  <style>{css}</style>
</head>
<body>
  {"".join(slides)}
</body>
</html>
"""


# =============================================================================
# MATCHING 9:16 INSTAGRAM STORY (1080×1920px)
# =============================================================================
def build_story_html(t: RepoTelemetry, logos: Dict[str, ProcessedAsset]) -> str:
    css = f"""
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      margin: 0;
      padding: 0;
      background: #0A0A0C;
      color: #F2F5FA;
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      -webkit-font-smoothing: antialiased;
    }}
    .story {{
      position: relative;
      width: {STORY_W}px;
      height: {STORY_H}px;
      overflow: hidden;
      background: radial-gradient(circle at 50% 14%, #0E1428 0%, #0A0A0C 60%, #07080B 100%);
    }}
    .starfield {{
      position: absolute;
      inset: 0;
      z-index: 1;
      pointer-events: none;
    }}
    .story-nebula {{
      position: absolute;
      inset: 0;
      z-index: 0;
      background:
        radial-gradient(ellipse 720px 520px at 84% 12%, rgba(53, 230, 255, 0.16) 0%, transparent 72%),
        radial-gradient(ellipse 680px 500px at 14% 48%, rgba(255, 117, 195, 0.13) 0%, transparent 72%),
        radial-gradient(ellipse 660px 440px at 50% 88%, rgba(255, 207, 92, 0.10) 0%, transparent 74%);
    }}
    .story-arc-wrap {{
      position: absolute;
      left: 0;
      right: 0;
      bottom: 0;
      height: 340px;
      z-index: 1;
      pointer-events: none;
    }}
    .story-arc-svg {{
      width: 100%;
      height: 100%;
      display: block;
    }}
    .story-inner {{
      position: relative;
      z-index: 3;
      width: 100%;
      height: 100%;
      padding: 106px 68px 72px;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
    }}
    .st-brand-pill {{
      display: inline-flex;
      align-items: center;
      gap: 14px;
      background: rgba(21, 22, 26, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.14);
      border-radius: 999px;
      padding: 10px 22px 10px 12px;
      margin-bottom: 34px;
    }}
    .st-logo {{
      width: 44px;
      height: 44px;
      border-radius: 50%;
    }}
    .st-brand-txt {{
      font-family: 'Space Mono', monospace;
      font-size: 16px;
      font-weight: 700;
      letter-spacing: 0.10em;
      color: #E8EFF8;
    }}
    .st-kicker {{
      font-family: 'Space Mono', monospace;
      font-size: 16px;
      font-weight: 700;
      letter-spacing: 0.11em;
      color: #6CEEFF;
      margin-bottom: 18px;
    }}
    .st-h1 {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 86px;
      font-weight: 800;
      line-height: 1.00;
      letter-spacing: -0.03em;
      color: #FFFFFF;
      margin-bottom: 22px;
    }}
    .st-sub {{
      font-size: 27px;
      line-height: 1.38;
      color: #C7D1E0;
      max-width: 840px;
      margin-bottom: 38px;
    }}
    .st-metrics {{
      width: 100%;
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 16px;
      margin-bottom: 16px;
    }}
    .st-mcard {{
      background: rgba(21, 22, 26, 0.90);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 22px;
      padding: 24px 14px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }}
    .stm-cyan {{ border-top: 3px solid #35E6FF; }}
    .stm-gold {{ border-top: 3px solid #FFCF5C; }}
    .stm-emerald {{ border-top: 3px solid #2BE38A; }}
    .st-mval {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 46px;
      font-weight: 800;
      line-height: 1.05;
      margin-bottom: 8px;
    }}
    .st-mlbl {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      font-weight: 700;
      color: #B4C0D4;
      line-height: 1.25;
    }}
    .st-svg-note {{
      font-family: 'Space Mono', monospace;
      font-size: 15px;
      color: #9AA6BA;
      margin-bottom: 40px;
    }}
    .st-urgent {{
      width: 100%;
      background: rgba(34, 20, 32, 0.92);
      border: 1.8px solid rgba(255, 117, 195, 0.50);
      border-radius: 26px;
      padding: 30px 34px;
      box-shadow: 0 0 38px rgba(255, 117, 195, 0.14);
    }}
    .st-urgent-pill {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-family: 'Space Mono', monospace;
      font-size: 15px;
      font-weight: 700;
      letter-spacing: 0.09em;
      color: #FF9BD5;
      background: rgba(255, 117, 195, 0.16);
      border: 1px solid rgba(255, 117, 195, 0.44);
      padding: 8px 18px;
      border-radius: 999px;
      margin-bottom: 16px;
    }}
    .st-udot {{
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: #FF75C3;
      box-shadow: 0 0 10px #FF75C3;
    }}
    .st-urgent-title {{
      font-family: 'Bricolage Grotesque', sans-serif;
      font-size: 38px;
      font-weight: 800;
      color: #FFFFFF;
      line-height: 1.14;
      margin-bottom: 12px;
    }}
    .st-urgent-desc {{
      font-size: 24px;
      color: #DCE3F0;
      line-height: 1.38;
    }}

    /* Clean open dark negative space in the lower third for native Instagram Link Sticker */
    .st-sticker-zone {{
      flex: 1;
      width: 100%;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: flex-start;
      padding-top: 46px;
    }}
    .st-sticker-cue {{
      font-family: 'Space Mono', monospace;
      font-size: 15px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: rgba(108, 238, 255, 0.72);
    }}

    .st-footer {{
      width: 100%;
      padding-top: 20px;
      border-top: 1px solid rgba(255, 255, 255, 0.12);
      font-family: 'Space Mono', monospace;
      font-size: 16.5px;
      color: #B4C0D4;
    }}
    .st-footer strong {{ color: #FFCF5C; }}
    .col-cyan {{ color: #35E6FF; }}
    .col-gold {{ color: #FFCF5C; }}
    .col-emerald {{ color: #2BE38A; }}
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>Supernova Guide — 2026 Year in Review Story (9:16)</title>
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link href="{GOOGLE_FONTS_LINK}" rel="stylesheet"/>
  <style>{css}</style>
</head>
<body>
  <section class="story">
    <div class="story-nebula"></div>
    {starfield_svg(seed=202699, count=210, width=STORY_W, height=STORY_H)}
    <div class="story-arc-wrap">
      {story_cosmos_arc_svg()}
    </div>
    <div class="story-inner">
      <div class="st-brand-pill">
        <img src="{logos['supernova'].data_uri}" alt="Supernova Guide" class="st-logo"/>
        <span class="st-brand-txt">SUPERNOVA GUIDE · 2026 → 2027</span>
      </div>

      <div class="st-kicker">LAUNCHED OCT 19, 2026 · 10 WEEKS IN ORBIT</div>
      <h1 class="st-h1">What We Built<br/>in <span class="col-cyan">2026</span><span class="col-gold">.</span></h1>
      <p class="st-sub">
        New 13-slide Year-in-Review + SAC 2026 student voices just dropped on our feed.
      </p>

      <div class="st-metrics">
        <div class="st-mcard stm-cyan">
          <div class="st-mval col-cyan">{t.total_problems}+</div>
          <div class="st-mlbl">OLYMPIAD PROBLEMS</div>
        </div>
        <div class="st-mcard stm-gold">
          <div class="st-mval col-gold">12</div>
          <div class="st-mlbl">COUNTRIES · 6 CONTINENTS</div>
        </div>
        <div class="st-mcard stm-emerald">
          <div class="st-mval col-emerald">$2,300+</div>
          <div class="st-mlbl">SPONSOR PRIZE POOL</div>
        </div>
      </div>

      <div class="st-svg-note">{t.total_svgs}+ Calibrated Vector Diagrams · 16 Modules · 100% Free</div>

      <div class="st-urgent">
        <div class="st-urgent-pill">
          <span class="st-udot"></span>
          <span>FINAL HOURS · CLOSES TONIGHT AT 23:59</span>
        </div>
        <div class="st-urgent-title">Marketing &amp; Observational Team Applications</div>
        <p class="st-urgent-desc">
          Help launch MOTD (Map of the Day), our new night-sky section, and global astronomy content for 2027.
        </p>
      </div>

      <!-- Intentional clean open dark negative space in lower third for Instagram Link Sticker -->
      <div class="st-sticker-zone">
        <div class="st-sticker-cue">↓ ADD LINK STICKER HERE ↓</div>
      </div>

      <div class="st-footer">
        Clear skies in 2027 :) · <strong>@supernovaguide</strong> · supernovaguide.com
      </div>
    </div>
  </section>
</body>
</html>
"""


# =============================================================================
# CAPTIONS & DISCORD ANNOUNCEMENT (LIVE TELEMETRY)
# =============================================================================
def build_captions_markdown(t: RepoTelemetry) -> str:
    potd_end_str = _fmt_date_short(t.potd_end_date)
    return f"""# Supernova Guide — 2026 Year-in-Review Captions & Announcements

> Populated directly from verified live repository telemetry (`{t.total_problems}` unique indexed problems, `{t.total_svgs}` GeoGebra-faithful vector SVGs, `{t.total_potds}` scheduled POTDs through `{potd_end_str}`, `{t.total_modules}` curriculum modules).

---

## Instagram Carousel Caption (13 Slides)

10 weeks ago (October 19, 2026), we launched Supernova Guide with a simple goal: build a genuinely great, **100% free** astrophysics Olympiad platform made by students, for students.

We are nowhere near finished — and that's the most exciting part. Here is what we built together before 2026 closes out:

🔭 **{t.total_problems}+ Indexed Olympiad & Rotation Problems** — USAAAO First Round & NAO/NAC (2014–2026: {t.usaaao_total} problems) + {t.total_potds} scheduled POTDs (running through {potd_end_str}), {t.total_potws} POTWs, and {t.total_potms} POTMs across all **{t.total_modules} curriculum modules** ({t.theory_modules} Theory · {t.data_modules} Data Analysis · {t.obs_modules} Observational)
📐 **{t.total_svgs}+ Calibrated Vector Diagrams** — publication-grade GeoGebra-faithful SVGs across spherical astronomy, celestial mechanics, radiative physics, and cosmology
🌌 **Interactive Training Engine** — 3D browser Planetarium (8,920 stars · 134 DSOs · 88 IAU constellations) & 1v1 Blind-Sky ELO Arena, live plotting & solar physics workbenches, Spaced-Repetition Mistake Vault, and IAU calculators
🏆 **Inaugural Supernova Astrophysics Cup (SAC 2026 — "The POTD War")** — **43 verified competitors** across **12 countries & all 6 inhabited continents**, backed by **9 official sponsors** and a **$2,300+ verified prize pool**

Swipe to **Slides 05–12** to read the real stories, prep routines, and 2027 advice from our SAC 2026 medalists and student ambassadors:
🥇 **#1 Gold** — Asanache David (Romania)
🥈 **#2 Silver & #2 Ambassador** — Kerem Karagöl (TÜBİTAK Science High School, Türkiye)
🥈 **#3 Silver (Eurasia Duo)** — Barbu Mihai Alexandru (@altak.bm · Colegiul Național "Ion C. Brătianu", Romania)
🥈 **#4 Silver** — Păunescu Liviu-Nicolae ([INSERT_LIVIU_IG_HANDLE_OR_REMOVE] · Romania)
🥈 **#5 Silver** — Bertea Matei (Romania)
🥉 **#1 Ambassador & Bronze** — Khalfani Xavier Kamil Susanto (Indonesia)
✨ **#3 Ambassador** — Selma Hanifah (Indonesia)

Massive thank-you to our 9 SAC 2026 sponsors: Software Bisque, Aries Productions, Art of Problem Solving (AoPS), Axilone & Siril, PhotoPills, Pavonis Interactive, Giant Army (Universe Sandbox), Jundroo Games, and Kerbal Space Program.

🚀 **What drops next in 2027:**
• **TONIGHT · Dec 31 (23:59)** — Final hours to apply for the Marketing & Observational Team (launching MOTD — Map of the Day & our new night-sky section!)
• **Early January** — Finishing our remaining archive vector figures, fresh POTD rotations & new first-principles handouts
• **Monday · Jan 11** — Season 1 Student Ambassador Challenge (sponsored 2027 prize pool + verified certificates)
• **February 2027** — Supernova Winter Cup 2027

Train free today at **supernovaguide.com** (link in bio).
Clear skies in 2027 :) ✨

#SupernovaGuide #Astrophysics #AstronomyOlympiad #IOAA #USAAAO #SAC2026 #Astronomy #PhysicsOlympiad #STEMStudents #SpaceScience #Astrophotography #2026InReview

---

## Matching Discord Announcement (`#announcements`)

@everyone ✨ **2026 Year in Review — What We Built in 10 Weeks (and What Drops Next in 2027)** 🚀

When we went live on **October 19, 2026**, Supernova Guide was just getting off the ground. We're still actively building and expanding every single week, so before the clock hits midnight we wanted to celebrate our biggest milestones so far — and spotlight the students who made **SAC 2026** unforgettable:

### 📊 Live Platform Snapshot (Dec 31, 2026)
- **`{t.total_problems}` unique indexed problems** live on **supernovaguide.com** (`{t.usaaao_total}` USAAAO 2014–2026 First Round, Practice & NAO/NAC + `{t.total_potds}` POTDs scheduled through `{potd_end_str}` + `{t.total_potws}` POTWs + `{t.total_potms}` POTMs)
- **`{t.total_svgs}` GeoGebra-faithful vector SVG diagrams** across `{t.total_modules}` curriculum modules (`{t.theory_modules}` Theory · `{t.data_modules}` Data Analysis · `{t.obs_modules}` Observational)
- **Live 3D Planetarium & 1v1 Blind-Sky ELO Arena**, interactive plotting labs, Spaced-Repetition Mistake Vault, IAU tools, and our first-principles handouts

### 🏆 SAC 2026 ("The POTD War") Highlights
- **43 verified competitors** across **12 countries & all 6 continents**
- **$2,300+ verified prize pool** generously sponsored by **Software Bisque, Aries Productions, AoPS, Axilone & Siril, PhotoPills, Pavonis Interactive, Universe Sandbox, Jundroo Games, and Kerbal Space Program**
- Check out our new **13-slide Instagram Year-in-Review** featuring interviews & 2027 advice from **Asanache David, Kerem Karagöl, Barbu Mihai Alexandru, Păunescu Liviu-Nicolae, Bertea Matei, Khalfani Xavier Kamil Susanto, and Selma Hanifah**!

### 🗓️ What's Next in 2027
1. **TONIGHT · Dec 31 (23:59)** — **FINAL HOURS** to apply for our **Marketing & Observational Team** *(launching MOTD — Map of the Day & our new night-sky section)*!
2. **Early January** — Wrapping up remaining archive vector figures, launching fresh POTD rotations, and publishing new first-principles handouts
3. **Monday · Jan 11** — **Season 1 Student Ambassador Challenge** *(sponsored 2027 prize pool + verified certificates)*
4. **February 2027** — **Supernova Winter Cup 2027**

Thank you to every competitor, ambassador, sponsor, and student who studied with us this year. 2026 was just the launchpad — **clear skies in 2027 :)** 🌌
🔗 https://supernovaguide.com
"""


# =============================================================================
# RENDER PIPELINE + AUTOMATED OVERFLOW & EDITORIAL GUARDRAILS
# =============================================================================
def _check_editorial_guardrails(text: str, source_name: str) -> None:
    lower = text.lower()
    forbidden = [
        "100% complete",
        "archive is complete",
        "archive complete",
        "fully complete",
        "platform is finished",
        "completely finished",
    ]
    for phrase in forbidden:
        assert phrase not in lower, f"Editorial violation in {source_name}: forbidden phrase '{phrase}' found!"


def render_all(out_dir: Path, save_html: bool = False) -> RepoTelemetry:
    telemetry = collect_telemetry(REPO_ROOT)
    print("=== LIVE VERIFIED REPO TELEMETRY ===")
    print(
        f"  TOTAL_PROBLEMS = {telemetry.total_problems} "
        f"(USAAAO: {telemetry.usaaao_total} [Practice {telemetry.usaaao_practice}, FR {telemetry.usaaao_first_round}, NAO {telemetry.usaaao_nao}] "
        f"+ Rotations: {telemetry.total_rotations} [POTD {telemetry.total_potds}, POTW {telemetry.total_potws}, POTM {telemetry.total_potms}])"
    )
    print(f"  TOTAL_SVGS     = {telemetry.total_svgs} {telemetry.svg_breakdown}")
    print(f"  TOTAL_POTDS    = {telemetry.total_potds} ({telemetry.potd_start_date} -> {telemetry.potd_end_date})")
    print(
        f"  MODULES        = {telemetry.total_modules} "
        f"({telemetry.theory_modules} Theory, {telemetry.data_modules} Data, {telemetry.obs_modules} Obs)"
    )
    print(
        f"  HANDOUTS       = {telemetry.handout_module_pages} module pages + "
        f"{telemetry.handout_t1_published_chapters} published T1 deep chapters"
    )

    logos = load_all_logos()
    portraits = load_portraits()
    svgs = load_specimen_svgs()
    captures = load_ui_captures()
    print(f"Loaded {len(logos)} logos, {len(portraits)} portraits ({sorted(portraits.keys())}), {len(svgs)} SVGs, {len(captures)} UI captures")

    carousel_html = build_carousel_html(telemetry, logos, portraits, svgs, captures)
    story_html = build_story_html(telemetry, logos)
    captions_md = build_captions_markdown(telemetry)

    _check_editorial_guardrails(carousel_html, "carousel_html")
    _check_editorial_guardrails(story_html, "story_html")
    _check_editorial_guardrails(captions_md, "captions_md")

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "captions.md").write_text(captions_md, encoding="utf-8")
    print(f"  Wrote {(out_dir / 'captions.md').relative_to(REPO_ROOT)}")

    if save_html:
        (out_dir / "carousel_preview.html").write_text(carousel_html, encoding="utf-8")
        (out_dir / "story_preview.html").write_text(story_html, encoding="utf-8")

    with tempfile.NamedTemporaryFile(mode="w", suffix=".html", encoding="utf-8", delete=False) as tf_c:
        tf_c.write(carousel_html)
        tmp_carousel = Path(tf_c.name)

    with tempfile.NamedTemporaryFile(mode="w", suffix=".html", encoding="utf-8", delete=False) as tf_s:
        tf_s.write(story_html)
        tmp_story = Path(tf_s.name)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)

            # 1. 13× 2x Retina Carousel PNGs + Multi-page Vector PDF
            ctx = browser.new_context(
                viewport={"width": SLIDE_W, "height": SLIDE_H},
                device_scale_factor=2,
            )
            page = ctx.new_page()
            page.goto(tmp_carousel.as_uri(), wait_until="networkidle", timeout=30000)
            page.evaluate("() => document.fonts.ready")
            page.wait_for_timeout(500)

            loaded_fonts = page.evaluate(
                "() => [...document.fonts].filter(f => f.status === 'loaded').map(f => `${f.family}:${f.weight}`)"
            )
            print(f"Loaded fonts ({len(loaded_fonts)}): {', '.join(sorted(set(loaded_fonts)))}")

            # Overflow audit on every slide before screenshotting
            overflows = page.evaluate(
                """() => {
                    const out = [];
                    document.querySelectorAll('section.slide').forEach((s, idx) => {
                        const inner = s.querySelector('.slide-inner');
                        const sh = inner ? inner.scrollHeight : s.scrollHeight;
                        const ch = inner ? inner.clientHeight : s.clientHeight;
                        if (sh > ch + 2) {
                            out.push({ slide: idx + 1, scrollHeight: sh, clientHeight: ch, delta: sh - ch });
                        }
                    });
                    return out;
                }"""
            )
            if overflows:
                print(f"WARNING — Overflow detected on slides: {overflows}")
            else:
                print("Overflow audit PASSED: 0/13 slides overflow container bounds.")

            slide_els = page.locator("section.slide")
            count = slide_els.count()
            assert count == TOTAL_SLIDES, f"Expected {TOTAL_SLIDES} slides, found {count}"
            for i in range(count):
                png_path = out_dir / f"slide_{i + 1:02d}.png"
                slide_els.nth(i).screenshot(path=str(png_path), type="png")
                with Image.open(png_path) as im:
                    w, h = im.size
                assert (w, h) == (SLIDE_W * 2, SLIDE_H * 2), f"Slide {i + 1} size mismatch: {w}x{h}"
                print(f"  Rendered {png_path.relative_to(REPO_ROOT)} ({w}x{h}px)")

            pdf_path = out_dir / "Supernova_2026_Year_in_Review.pdf"
            page.pdf(
                path=str(pdf_path),
                width=f"{SLIDE_W}px",
                height=f"{SLIDE_H}px",
                margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
                print_background=True,
                prefer_css_page_size=True,
            )
            print(
                f"  Rendered {pdf_path.relative_to(REPO_ROOT)} "
                f"({pdf_path.stat().st_size / 1024:.1f} KB)"
            )
            ctx.close()

            # 2. Matching 9:16 Instagram Story PNG (1080x1920px)
            story_ctx = browser.new_context(
                viewport={"width": STORY_W, "height": STORY_H},
                device_scale_factor=1,
            )
            story_page = story_ctx.new_page()
            story_page.goto(tmp_story.as_uri(), wait_until="networkidle", timeout=30000)
            story_page.evaluate("() => document.fonts.ready")
            story_page.wait_for_timeout(450)

            story_ov = story_page.evaluate(
                """() => {
                    const inner = document.querySelector('.story-inner');
                    return inner ? { sh: inner.scrollHeight, ch: inner.clientHeight } : null;
                }"""
            )
            print(f"Story layout check: {story_ov}")

            story_path = out_dir / "story_nye_2026.png"
            story_page.locator("section.story").screenshot(path=str(story_path), type="png")
            with Image.open(story_path) as im:
                sw, sh = im.size
            assert (sw, sh) == (STORY_W, STORY_H), f"Story size mismatch: {sw}x{sh}"
            print(f"  Rendered {story_path.relative_to(REPO_ROOT)} ({sw}x{sh}px)")

            story_ctx.close()
            browser.close()
    finally:
        tmp_carousel.unlink(missing_ok=True)
        tmp_story.unlink(missing_ok=True)

    return telemetry


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render Supernova Guide 13-Slide 2026 Year-in-Review Carousel, 9:16 Story & Canva PDF"
    )
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR)
    parser.add_argument("--save-html", action="store_true")
    args = parser.parse_args()
    render_all(args.out_dir, save_html=args.save_html)


if __name__ == "__main__":
    main()
