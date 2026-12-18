#!/usr/bin/env python3
"""
SAC 2026 Official Instagram Carousel Renderer (7 Slides · 1080×1350px 4:5)
==========================================================================
Reads verified competition statistics from `data/sac2026_stats.json`,
optimizes and base64-embeds `assets/img/supernova_logo.png` and all 9 sponsor
logos from `assets/img/sponsors/` in memory, generates crisp inline vector SVG
charts & cosmic motifs, and renders via headless Playwright Chromium:

  1. 7× 2x Retina PNG slides (`2160×2700px`):
     `exports/sac2026_instagram/slide_01.png` .. `slide_07.png`
  2. 1× Canva-editable multi-page vector PDF (`1080×1350px` per page, real
     selectable text layers):
     `exports/sac2026_instagram/SAC2026_Instagram_Carousel.pdf`
"""

from __future__ import annotations

import argparse
import html
import json
import math
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List

from PIL import Image
from playwright.sync_api import sync_playwright

# Allow running both as `python3 scripts/sac2026_carousel/render_carousel.py`
# and `python3 -m scripts.sac2026_carousel.render_carousel`.
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from assets import (  # noqa: E402
    ProcessedLogo,
    autumn_maple_leaves_svg,
    celestial_stars_corner_svg,
    flag_svg,
    hand_drawn_arrow_right_svg,
    hand_drawn_flow_arrow_svg,
    load_all_logos,
    ringed_planet_outro_svg,
    starfield_svg,
    textured_moon_corner_svg,
)

STATS_JSON = REPO_ROOT / "data" / "sac2026_stats.json"
DEFAULT_OUT_DIR = REPO_ROOT / "exports" / "sac2026_instagram"

SLIDE_W = 1080
SLIDE_H = 1350


def _esc(val: Any) -> str:
    return html.escape(str(val), quote=True)


def _flags_inline(codes: List[str], width: int = 24, height: int = 16) -> str:
    return '<span class="flag-group">' + "".join(
        flag_svg(code, width=width, height=height) for code in codes
    ) + "</span>"


def _progress_dots(active_idx: int, total: int = 7) -> str:
    dots = []
    for i in range(1, total + 1):
        cls = "pdot active" if i == active_idx else "pdot"
        dots.append(f'<span class="{cls}"></span>')
    return '<div class="progress-dots">' + "".join(dots) + "</div>"


def _slide_footer(slide_num: int, logos: Dict[str, ProcessedLogo]) -> str:
    return f"""
    <footer class="slide-footer">
      <div class="footer-brand">
        <img src="{logos['supernova'].data_uri}" alt="Supernova Guide" class="footer-logo"/>
        <span class="footer-brand-text">SUPERNOVA GUIDE <span class="f-sep">·</span> SAC 2026 OFFICIAL RESULTS</span>
      </div>
      <div class="footer-right">
        {_progress_dots(slide_num, 7)}
        <span class="slide-counter">{slide_num} / 7</span>
      </div>
    </footer>
    """


# =============================================================================
# VECTOR CHARTS (SLIDES 4 & 5)
# =============================================================================
def _build_country_bars_html(countries: List[Dict[str, Any]]) -> str:
    """All 12 countries as crisp horizontal bars with exact counts, shares, and flags."""
    max_count = max(c["count"] for c in countries)
    bar_colors = [
        ("linear-gradient(90deg, #35E6FF 0%, #7CFFB2 100%)", "#7CFFB2"),
        ("linear-gradient(90deg, #35E6FF 0%, #5BC0FF 100%)", "#35E6FF"),
        ("linear-gradient(90deg, #5BC0FF 0%, #B39CD0 100%)", "#A9D2FF"),
        ("linear-gradient(90deg, #B39CD0 0%, #FF75C3 100%)", "#E0A8FF"),
        ("linear-gradient(90deg, #FF75C3 0%, #FF8E6E 100%)", "#FF9BD2"),
        ("linear-gradient(90deg, #FFD166 0%, #FF9F5A 100%)", "#FFD166"),
        ("linear-gradient(90deg, #7CFFB2 0%, #35E6FF 100%)", "#7CFFB2"),
    ]
    rows: List[str] = []
    for idx, item in enumerate(countries):
        pct_width = max(5.5, (item["count"] / max_count) * 100.0)
        grad, num_col = bar_colors[idx] if idx < len(bar_colors) else (
            "linear-gradient(90deg, #6E82B8 0%, #98ACE0 100%)",
            "#B8C8F0",
        )
        rows.append(
            f"""
            <div class="cbar-row">
              <div class="cbar-label">
                {flag_svg(item['code'], width=22, height=15)}
                <span class="cbar-name">{_esc(item['country'])}</span>
              </div>
              <div class="cbar-track">
                <div class="cbar-fill" style="width:{pct_width:.1f}%; background:{grad};"></div>
              </div>
              <div class="cbar-val">
                <span class="cbar-num" style="color:{num_col};">{item['count']}</span>
                <span class="cbar-pct">({item['share_pct']:.1f}%)</span>
              </div>
            </div>
            """
        )
    return "\n".join(rows)


def _build_region_donut_svg(regions: List[Dict[str, Any]], total: int) -> Tuple[str, str]:
    """Build a crisp inline vector SVG donut chart + color-matched HTML legend."""
    palette = [
        "#35E6FF",  # Asia
        "#9B7BFF",  # Europe
        "#FFCF5C",  # Africa
        "#FF7B54",  # North America
        "#FF75C3",  # Türkiye (EU / West Asia)
        "#64F4AC",  # Oceania
        "#78A8FF",  # South America
    ]
    cx, cy, r = 113.0, 113.0, 81.0
    stroke_w = 26.0
    circumference = 2.0 * math.pi * r
    gap = 2.6

    offset = 0.0
    circles: List[str] = []
    legend_items: List[str] = []
    for idx, reg in enumerate(regions):
        col = palette[idx % len(palette)]
        frac = reg["count"] / total
        seg_len = max(3.5, frac * circumference - gap)
        circles.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" '
            f'stroke-width="{stroke_w}" stroke-dasharray="{seg_len:.2f} {circumference:.2f}" '
            f'stroke-dashoffset="{-offset:.2f}" stroke-linecap="butt"/>'
        )
        offset += frac * circumference

        short_name = reg["region"].replace("Europe / West Asia (Türkiye)", "Türkiye (EU/W. Asia)")
        legend_items.append(
            f"""
            <div class="rleg-item">
              <span class="rleg-dot" style="background:{col}; box-shadow:0 0 8px {col}88;"></span>
              <span class="rleg-name">{_esc(short_name)}</span>
              <span class="rleg-val"><strong>{reg['count']}</strong> <span>({reg['share_pct']:.1f}%)</span></span>
            </div>
            """
        )

    svg = f"""
    <svg width="226" height="226" viewBox="0 0 226 226" xmlns="http://www.w3.org/2000/svg" aria-label="Regional breakdown donut chart">
      <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="{stroke_w}"/>
      <g transform="rotate(-90 {cx} {cy})">
        {''.join(circles)}
      </g>
      <circle cx="{cx}" cy="{cy}" r="58" fill="rgba(10, 13, 24, 0.88)" stroke="rgba(255,255,255,0.08)" stroke-width="1"/>
      <text x="{cx}" y="{cy - 4}" text-anchor="middle" fill="#FFFFFF" font-family="'Space Mono', monospace" font-size="33" font-weight="700">{total}</text>
      <text x="{cx}" y="{cy + 19}" text-anchor="middle" fill="#9AA6BF" font-family="'Plus Jakarta Sans', sans-serif" font-size="12.5" font-weight="600" letter-spacing="0.09em">STUDENTS</text>
    </svg>
    """
    return svg, "\n".join(legend_items)


def _build_score_distribution_svg(standings: List[Dict[str, Any]], gf_stats: Dict[str, Any]) -> str:
    """Crisp inline SVG bar chart of all 15 Grand Final scores (20–37 / 45) with Mean & Median lines."""
    svg_w, svg_h = 916, 266
    pad_l, pad_r, pad_t, pad_b = 44, 124, 20, 34
    plot_w = svg_w - pad_l - pad_r
    plot_h = svg_h - pad_t - pad_b

    y_min, y_max = 0.0, 45.0

    def y_pos(score: float) -> float:
        return pad_t + plot_h * (1.0 - (score - y_min) / (y_max - y_min))

    tier_fills = {
        "gold": "url(#barGold)",
        "silver": "url(#barSilver)",
        "bronze": "url(#barBronze)",
        "honorable": "url(#barHonor)",
    }

    # Horizontal gridlines at 15, 25, 35, 45
    grid_parts: List[str] = []
    for tick in (15, 25, 35, 45):
        yt = y_pos(float(tick))
        grid_parts.append(
            f'<line x1="{pad_l}" y1="{yt:.1f}" x2="{pad_l + plot_w}" y2="{yt:.1f}" '
            f'stroke="rgba(255,255,255,0.08)" stroke-width="1"/>'
            f'<text x="{pad_l - 8}" y="{yt + 4:.1f}" text-anchor="end" fill="#7C89A6" '
            f'font-family="\'Space Mono\', monospace" font-size="11.5">{tick}</text>'
        )

    n = len(standings)
    step = plot_w / n
    bar_w = step * 0.68

    bar_parts: List[str] = []
    for i, entry in enumerate(standings):
        score = entry["score"]
        bx = pad_l + i * step + (step - bar_w) / 2.0
        by = y_pos(score)
        bh = (pad_t + plot_h) - by
        fill = tier_fills[entry["tier"]]
        # Place crisp dark-ink integer score neatly inside the bright upper cap of each bar
        bar_parts.append(
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" '
            f'rx="6" fill="{fill}"/>'
            f'<text x="{bx + bar_w / 2:.1f}" y="{by + 18:.1f}" text-anchor="middle" '
            f'fill="#090C16" font-family="\'Space Mono\', monospace" font-size="12.5" font-weight="700">{int(score)}</text>'
            f'<text x="{bx + bar_w / 2:.1f}" y="{pad_t + plot_h + 20:.1f}" text-anchor="middle" '
            f'fill="#96A3BE" font-family="\'Space Mono\', monospace" font-size="11.5">#{entry["rank"]}</text>'
        )

    mean_y = y_pos(gf_stats["mean_score"])
    med_y = y_pos(gf_stats["median_score"])
    x_end = pad_l + plot_w

    return f"""
    <svg width="{svg_w}" height="{svg_h}" viewBox="0 0 {svg_w} {svg_h}" xmlns="http://www.w3.org/2000/svg" aria-label="Grand Final score distribution">
      <defs>
        <linearGradient id="barGold" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#FFE484"/>
          <stop offset="100%" stop-color="#D4921D"/>
        </linearGradient>
        <linearGradient id="barSilver" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#EEF3FA"/>
          <stop offset="100%" stop-color="#8A9CB8"/>
        </linearGradient>
        <linearGradient id="barBronze" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#F5BA86"/>
          <stop offset="100%" stop-color="#A66032"/>
        </linearGradient>
        <linearGradient id="barHonor" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#D2BBF5"/>
          <stop offset="100%" stop-color="#765CA8"/>
        </linearGradient>
      </defs>
      <!-- Axis baseline & grid -->
      <line x1="{pad_l}" y1="{pad_t + plot_h}" x2="{x_end}" y2="{pad_t + plot_h}" stroke="rgba(255,255,255,0.22)" stroke-width="1.2"/>
      {''.join(grid_parts)}
      <!-- Reference lines drawn cleanly behind bars -->
      <line x1="{pad_l}" y1="{mean_y:.1f}" x2="{x_end + 8}" y2="{mean_y:.1f}"
            stroke="#35E6FF" stroke-width="1.8" stroke-dasharray="6 4" opacity="0.9"/>
      <line x1="{pad_l}" y1="{med_y:.1f}" x2="{x_end + 8}" y2="{med_y:.1f}"
            stroke="#FF75C3" stroke-width="1.8" stroke-dasharray="4 4" opacity="0.9"/>
      {''.join(bar_parts)}
      <!-- Subtle overlay tick indicators on right margin -->
      <circle cx="{x_end + 6}" cy="{mean_y:.1f}" r="3.2" fill="#35E6FF"/>
      <text x="{x_end + 14}" y="{mean_y - 3:.1f}" fill="#5CE8FF" font-family="'Space Mono', monospace" font-size="12" font-weight="700">Mean {gf_stats['mean_score']:.2f}</text>
      <circle cx="{x_end + 6}" cy="{med_y:.1f}" r="3.2" fill="#FF75C3"/>
      <text x="{x_end + 14}" y="{med_y + 13:.1f}" fill="#FFA6DB" font-family="'Space Mono', monospace" font-size="12" font-weight="700">Med {gf_stats['median_score']:.1f}</text>
    </svg>
    """


# =============================================================================
# SPONSOR LOGO RENDERING HELPER (SLIDE 1 STRIP & SLIDE 6 3x3 GRID)
# =============================================================================
def _sponsor_logo_markup(sponsor_id: str, logos: Dict[str, ProcessedLogo], compact: bool = False) -> str:
    """Return balanced dark-mode logo HTML for each of the 9 official sponsors."""
    if sponsor_id == "axilone_siril":
        ax_h = "26px" if compact else "42px"
        si_h = "36px" if compact else "62px"
        gap = "8px" if compact else "14px"
        return (
            f'<div class="dual-logo" style="gap:{gap};">'
            f'<img src="{logos["axilone"].data_uri}" alt="Axilone" style="max-height:{ax_h}; max-width:{"108px" if compact else "166px"};"/>'
            f'<img src="{logos["siril"].data_uri}" alt="Siril" style="max-height:{si_h}; max-width:{si_h};"/>'
            f"</div>"
        )
    if sponsor_id == "photopills":
        ic = "30px" if compact else "52px"
        fs = "17.5px" if compact else "28px"
        gap = "7px" if compact else "13px"
        return (
            f'<div class="photopills-lockup" style="gap:{gap};">'
            f'<img src="{logos["photopills"].data_uri}" alt="PhotoPills" style="width:{ic}; height:{ic}; border-radius:{"7px" if compact else "13px"};"/>'
            f'<span style="font-size:{fs};">PhotoPills</span>'
            f"</div>"
        )

    # Fine-tuned optical dimensions so circular badges and wide wordmarks feel equally balanced
    sizes_compact = {
        "software_bisque": ("42px", "112px"),
        "aries_productions": ("44px", "46px"),
        "pavonis": ("44px", "46px"),
        "universe_sandbox": ("32px", "140px"),
        "ksp": ("36px", "138px"),
        "jundroo": ("25px", "122px"),
        "aops": ("32px", "130px"),
    }
    sizes_grid = {
        "software_bisque": ("104px", "195px"),
        "aries_productions": ("108px", "108px"),
        "pavonis": ("108px", "108px"),
        "universe_sandbox": ("72px", "242px"),
        "ksp": ("82px", "240px"),
        "jundroo": ("52px", "220px"),
        "aops": ("70px", "232px"),
    }
    mh, mw = (sizes_compact if compact else sizes_grid)[sponsor_id]
    extra_cls = " pavonis-glow" if sponsor_id == "pavonis" else ""
    return (
        f'<img src="{logos[sponsor_id].data_uri}" alt="{_esc(sponsor_id)}" '
        f'class="sponsor-img{extra_cls}" style="max-height:{mh}; max-width:{mw};"/>'
    )


# =============================================================================
# 7 SLIDE BUILDERS
# =============================================================================
def build_slide_1(data: Dict[str, Any], logos: Dict[str, ProcessedLogo]) -> str:
    cohort = data["cohort"]
    ev = data["event"]
    row1_ids = ["software_bisque", "aries_productions", "axilone_siril", "pavonis", "universe_sandbox"]
    row2_ids = ["ksp", "jundroo", "aops", "photopills"]

    r1_html = "".join(
        f'<div class="s1-sp-pill">{_sponsor_logo_markup(sid, logos, compact=True)}</div>'
        for sid in row1_ids
    )
    r2_html = "".join(
        f'<div class="s1-sp-pill">{_sponsor_logo_markup(sid, logos, compact=True)}</div>'
        for sid in row2_ids
    )

    return f"""
    <section class="slide slide-1" data-slide="1">
      <div class="nebula nebula-1"></div>
      {starfield_svg(seed=101, count=175)}

      <div class="slide-inner s1-inner">
        <!-- Top row: Playful verified note + Official Supernova Guide circular emblem -->
        <div class="s1-top">
          <div class="s1-note-wrap">
            <span class="s1-eyebrow">SUPERNOVA ASTROPHYSICS CUP · SEASON #01</span>
            <div class="s1-playful-pill">
              <span class="pulse-dot"></span>
              Verified &amp; official · 14–21 Nov 2026
            </div>
          </div>
          <div class="s1-logo-ring">
            <img src="{logos['supernova'].data_uri}" alt="Supernova Guide" class="s1-logo"/>
          </div>
        </div>

        <!-- Center Hero Title + Autumn Maple Leaves Cluster -->
        <div class="s1-hero">
          <h1 class="s1-title-top grad-sunset">SAC 2026</h1>
          <h2 class="s1-title-sub grad-sunset">Final Results<br/>Are In!</h2>
          <div class="s1-maple-wrap">
            {autumn_maple_leaves_svg()}
          </div>
        </div>

        <!-- 3 Crisp Stat Pills -->
        <div class="s1-stats">
          <div class="s1-stat-card accent-cyan">
            <div class="s1-stat-num">{cohort['unique_verified_competitors']}</div>
            <div class="s1-stat-lbl">Competitors</div>
          </div>
          <div class="s1-stat-card accent-pink">
            <div class="s1-stat-num">{cohort['countries_count']}</div>
            <div class="s1-stat-lbl">Countries</div>
          </div>
          <div class="s1-stat-card accent-gold">
            <div class="s1-stat-num">{_esc(ev['prize_pool_usd_display'])}</div>
            <div class="s1-stat-lbl">in Prizes</div>
          </div>
        </div>

        <!-- Swipe Cue with Hand-Drawn White Arrow -->
        <div class="s1-swipe">
          <span class="s1-swipe-text grad-cosmic">Swipe for the leaderboard</span>
          {hand_drawn_arrow_right_svg(width=86, height=34)}
        </div>

        <!-- Bottom Compact 9-Sponsor Strip -->
        <div class="s1-sponsor-strip">
          <div class="s1-sp-title">MADE POSSIBLE BY {ev['official_sponsors_count']} OFFICIAL SPONSORS</div>
          <div class="s1-sp-row">{r1_html}</div>
          <div class="s1-sp-row s1-sp-row-2">{r2_html}</div>
        </div>
      </div>
    </section>
    """


def build_slide_2(data: Dict[str, Any], logos: Dict[str, ProcessedLogo]) -> str:
    st = data["grand_final_standings"]
    e1, e2, e3, e4, e5 = st[0], st[1], st[2], st[3], st[4]

    def _duo_card(entry: Dict[str, Any]) -> str:
        sub_badge = (
            f'<span class="duo-sub-tag">{_esc(entry["subtitle"])}</span>'
            if entry.get("subtitle")
            else ""
        )
        return f"""
        <div class="podium-silver-card">
          <div class="ps-top">
            <span class="medal-badge badge-silver">#{entry['rank']} · SILVER MEDAL</span>
            <span class="entry-kind">DUO TEAM</span>
          </div>
          <div class="ps-name-row">
            <h3 class="ps-name">{_esc(entry['callsign'])}</h3>
            {sub_badge}
          </div>
          <div class="ps-bib">{_esc(entry['bib_display'])}</div>
          <div class="ps-country">
            {_flags_inline(entry['country_codes'], width=24, height=16)}
            <span>{_esc(entry['country'])}</span>
          </div>
          <div class="ps-score-bar">
            <div class="ps-score-main">
              <span class="ps-score-val">{entry['score']:.1f}</span>
              <span class="ps-score-den">/ 45</span>
            </div>
            <span class="tb-chip">TB {entry['tie_breaker']:.2f}</span>
          </div>
          <div class="podium-meter">
            <div class="podium-meter-fill silver-fill" style="width:{entry['score_pct']:.1f}%;"></div>
          </div>
        </div>
        """

    def _silver_row(entry: Dict[str, Any]) -> str:
        callsign_disp = (
            f'<span class="srow-callsign">{_esc(entry["callsign"])}</span>'
            if entry["callsign"] != "Solo"
            else '<span class="srow-solo-tag">Solo</span>'
        )
        return f"""
        <div class="silver-row-card">
          <div class="srow-left">
            <span class="rank-box rank-silver">#{entry['rank']}</span>
            <div class="srow-id">
              <div class="srow-top-line">
                <span class="srow-bib">{_esc(entry['bib_display'])}</span>
                {callsign_disp}
              </div>
              <div class="srow-meta">
                {_flags_inline(entry['country_codes'], width=22, height=15)}
                <span>{_esc(entry['country'])}</span>
                <span class="meta-dot">·</span>
                <span class="silver-txt">Silver Medal</span>
              </div>
            </div>
          </div>
          <div class="srow-right">
            <span class="srow-score">{entry['score']:.1f} <span>/ 45</span></span>
            <span class="tb-chip">TB {entry['tie_breaker']:.2f}</span>
          </div>
        </div>
        """

    return f"""
    <section class="slide slide-2" data-slide="2">
      <div class="nebula nebula-2"></div>
      {starfield_svg(seed=202, count=155)}
      <div class="corner-stars-tr">{celestial_stars_corner_svg(flip=False)}</div>
      <div class="corner-stars-bl">{celestial_stars_corner_svg(flip=True)}</div>

      <div class="slide-inner">
        <header class="slide-header s2-header">
          <span class="eyebrow-pill eyebrow-gold">OFFICIAL GRAND FINAL PODIUM · TOP 5</span>
          <h2 class="slide-h2 grad-gold-sunset">Meet the SAC 2026 Podium</h2>
          <p class="slide-sub">Grand Final: The POTD War · 45 MCQs · 90 Min · 45.0 pt Scale</p>
        </header>

        <!-- #1 GOLD CHAMPION HERO CARD -->
        <div class="champion-card">
          <div class="champ-top-row">
            <span class="medal-badge badge-gold">★ #1 · GOLD MEDAL · CHAMPION</span>
            <span class="tiebreak-callout">Won a 37–37 tie by 0.12 TB!</span>
          </div>
          <div class="champ-main">
            <div class="champ-left">
              <div class="champ-name">{_esc(e1['callsign'])}</div>
              <div class="champ-meta-row">
                <span class="champ-bib">{_esc(e1['bib_display'])}</span>
                <span class="champ-country">
                  {_flags_inline(e1['country_codes'], width=26, height=18)}
                  <span>{_esc(e1['country'])}</span>
                </span>
              </div>
            </div>
            <div class="champ-right">
              <div class="champ-score">{e1['score']:.1f}<span>/ 45</span></div>
              <div class="champ-sub-metrics">
                <span class="pct-pill-gold">{e1['score_pct']:.1f}%</span>
                <span class="tb-chip tb-gold">TB {e1['tie_breaker']:.2f}</span>
              </div>
            </div>
          </div>
          <div class="podium-meter champ-meter">
            <div class="podium-meter-fill gold-fill" style="width:{e1['score_pct']:.1f}%;"></div>
          </div>
        </div>

        <!-- #2 & #3 SILVER DUO CARDS -->
        <div class="podium-duo-grid">
          {_duo_card(e2)}
          {_duo_card(e3)}
        </div>

        <!-- #4 & #5 SILVER MEDALIST ROWS -->
        <div class="silver-rows-stack">
          {_silver_row(e4)}
          {_silver_row(e5)}
        </div>

        <!-- Swipe cue -->
        <div class="s2-swipe">
          <span class="s2-swipe-text grad-cosmic">Swipe for #6–#15</span>
          {hand_drawn_arrow_right_svg(width=76, height=30)}
        </div>
      </div>

      {_slide_footer(2, logos)}
    </section>
    """


def build_slide_3(data: Dict[str, Any], logos: Dict[str, ProcessedLogo]) -> str:
    st = data["grand_final_standings"]
    bronze_entries = st[5:10]
    honor_entries = st[10:15]

    def _lb_row(entry: Dict[str, Any], tier: str) -> str:
        rank_cls = "rank-bronze" if tier == "bronze" else "rank-honor"
        row_cls = "lb-row lb-row-honor-star" if entry.get("highest_tb") else "lb-row"
        callsign_html = ""
        if entry["callsign"] != "Solo":
            callsign_html = f'<span class="lb-callsign">{_esc(entry["callsign"])}</span>'
        else:
            callsign_html = '<span class="lb-solo">Solo</span>'

        highest_tag = (
            '<span class="highest-tb-tag">★ Highest TB</span>'
            if entry.get("highest_tb")
            else ""
        )

        code_label = " / ".join(entry["country_codes"])
        tb_cls = "tb-chip lb-tb tb-highest" if entry.get("highest_tb") else "tb-chip lb-tb"
        tb_html = f'<span class="{tb_cls}">TB {entry["tie_breaker"]:.2f}</span>'

        return f"""
        <div class="{row_cls}">
          <div class="lb-left">
            <span class="rank-box {rank_cls}">#{entry['rank']}</span>
            <div class="lb-identity">
              <span class="lb-bib">{_esc(entry['bib_display'])}</span>
              {callsign_html}
              {highest_tag}
            </div>
          </div>
          <div class="lb-right">
            <span class="lb-country">
              {_flags_inline(entry['country_codes'], width=24, height=16)}
              <span>{_esc(code_label)}</span>
            </span>
            <span class="lb-score">{entry['score']:.1f}<span>/45</span></span>
            {tb_html}
          </div>
        </div>
        """

    bronze_rows = "".join(_lb_row(e, "bronze") for e in bronze_entries)
    honor_rows = "".join(_lb_row(e, "honor") for e in honor_entries)

    return f"""
    <section class="slide slide-3" data-slide="3">
      <div class="nebula nebula-3"></div>
      {starfield_svg(seed=303, count=155)}
      <div class="corner-moon-tr">{textured_moon_corner_svg(size=156)}</div>

      <div class="slide-inner">
        <header class="slide-header s3-header">
          <span class="eyebrow-pill eyebrow-cosmic">FULL GRAND FINAL STANDINGS · #6 – #15</span>
          <h2 class="slide-h2 grad-cosmic">Bronze Medalists &amp; Finalists</h2>
          <p class="slide-sub">15 placed entries (18 finalists across 7 nations) · 45.0 pt Scale</p>
        </header>

        <!-- Section A: Bronze Medal (#6 - #10) -->
        <div class="lb-section">
          <div class="lb-sec-head bronze-head">
            <span class="sec-dot bronze-dot"></span>
            <span>BRONZE MEDAL · #6 – #10</span>
          </div>
          <div class="lb-stack">
            {bronze_rows}
          </div>
        </div>

        <!-- Section B: Honorable Mention (#11 - #15) -->
        <div class="lb-section">
          <div class="lb-sec-head honor-head">
            <span class="sec-dot honor-dot"></span>
            <span>HONORABLE MENTION · #11 – #15</span>
          </div>
          <div class="lb-stack">
            {honor_rows}
          </div>
        </div>

        <!-- Bottom Privacy & Certificates Pill -->
        <div class="privacy-pill">
          <span class="priv-icon">✦</span>
          <span>Public standings shown by Bib ID &amp; callsign for student privacy · Full certificates emailed!</span>
        </div>
      </div>

      {_slide_footer(3, logos)}
    </section>
    """


def build_slide_4(data: Dict[str, Any], logos: Dict[str, ProcessedLogo]) -> str:
    cohort = data["cohort"]
    c_stats = cohort["country_distribution_stats"]
    bars_html = _build_country_bars_html(cohort["countries"])
    donut_svg, legend_html = _build_region_donut_svg(
        cohort["regions"], cohort["unique_verified_competitors"]
    )

    delegations_html = "".join(
        f"""
        <div class="del-chip">
          {flag_svg(d['code'], width=18, height=12)}
          <span class="del-school">{_esc(d['school'])}</span>
          <span class="del-count">{d['count']}</span>
        </div>
        """
        for d in cohort["largest_school_delegations"]
    )

    return f"""
    <section class="slide slide-4" data-slide="4">
      <div class="nebula nebula-4"></div>
      {starfield_svg(seed=404, count=155)}

      <div class="slide-inner">
        <header class="slide-header s4-header">
          <span class="eyebrow-pill eyebrow-mint">GLOBAL REACH &amp; DEMOGRAPHICS · N = {cohort['unique_verified_competitors']}</span>
          <h2 class="slide-h2 grad-mint">6 Continents. 12 Nations. 28 Cities.</h2>
          <p class="slide-sub">
            {cohort['unique_verified_competitors']} unique verified competitors ({cohort['raw_registrations']} registrations, {cohort['duplicates_merged']} merged)
            · Mean {c_stats['mean']:.2f} · Median {c_stats['median']:.2f} · SD {c_stats['sd_sample']:.2f} / nation
          </p>
        </header>

        <!-- Chart 1: 12-Country Horizontal Bar Chart -->
        <div class="glass-card chart-card-countries">
          <div class="card-kicker">COMPETITORS BY COUNTRY — ALL 12 PARTICIPATING NATIONS</div>
          <div class="cbar-list">
            {bars_html}
          </div>
        </div>

        <!-- Chart 2: Regional Breakdown Donut + Legend -->
        <div class="glass-card chart-card-regions">
          <div class="card-kicker">REGIONAL BREAKDOWN ACROSS 6 INHABITED CONTINENTS</div>
          <div class="region-grid">
            <div class="donut-wrap">{donut_svg}</div>
            <div class="rleg-list">{legend_html}</div>
          </div>
        </div>

        <!-- Bottom Highlight: Largest School Delegations -->
        <div class="glass-card delegation-card">
          <div class="card-kicker">LARGEST SCHOOL DELEGATIONS</div>
          <div class="del-cloud">
            {delegations_html}
          </div>
        </div>
      </div>

      {_slide_footer(4, logos)}
    </section>
    """


def build_slide_5(data: Dict[str, Any], logos: Dict[str, ProcessedLogo]) -> str:
    gf = data["exam_statistics"]["grand_final"]
    p1 = data["exam_statistics"]["phase1"]
    funnel = data["funnel"]
    ambassadors = data["ambassador_challenge"]
    dist_svg = _build_score_distribution_svg(data["grand_final_standings"], gf)

    amb_medals = ["#1", "#2", "#3"]
    amb_classes = ["amb-gold", "amb-silver", "amb-bronze"]
    amb_cards = []
    for idx, amb in enumerate(ambassadors):
        sub_txt = (
            f"{amb['bib']} · {amb['verified_referrals']} referrals"
            if amb.get("verified_referrals")
            else f"{amb['bib']} · Verified referrer"
        )
        amb_cards.append(
            f"""
            <div class="amb-chip {amb_classes[idx]}">
              <div class="amb-top">
                <span class="amb-rank">{amb_medals[idx]}</span>
                <span class="amb-handle">{_esc(amb['handle'])}</span>
              </div>
              <div class="amb-sub">{_esc(sub_txt)}</div>
            </div>
            """
        )

    return f"""
    <section class="slide slide-5" data-slide="5">
      <div class="nebula nebula-5"></div>
      {starfield_svg(seed=505, count=155)}
      <div class="corner-stars-tr">{celestial_stars_corner_svg(flip=False)}</div>

      <div class="slide-inner">
        <header class="slide-header s5-header">
          <span class="eyebrow-pill eyebrow-gold">INSIDE THE NUMBERS · EXAM &amp; TOURNAMENT ANALYTICS</span>
          <h2 class="slide-h2 grad-gold-sunset">SAC 2026 By The Numbers</h2>
          <p class="slide-sub">Grand Final: 45 MCQs (10 Easy · 20 Medium · 15 Hard) · +1.0 pt / 0 negative marking</p>
        </header>

        <!-- 2x2 Hero Stat Cards -->
        <div class="kpi-grid-2x2">
          <div class="kpi-card kpi-cyan">
            <div class="kpi-val">{gf['mean_score']:.1f} <span>/ 45</span></div>
            <div class="kpi-title">Mean ({gf['mean_score_pct']:.1f}%) · Median {gf['median_score']:.1f} ({gf['median_score_pct']:.1f}%)</div>
            <div class="kpi-sub">Grand Final across {gf['entries_count']} placed entries · Range {gf['min_score']:.0f}–{gf['max_score_achieved']:.0f}</div>
          </div>
          <div class="kpi-card kpi-mint">
            <div class="kpi-val">30 <span>/ 30</span></div>
            <div class="kpi-title">Perfect Phase 1 Qualifier</div>
            <div class="kpi-sub">{_esc(p1['top_scorer_bib'])} · Difficulty TB {p1['top_scorer_tb']:.2f}</div>
          </div>
          <div class="kpi-card kpi-gold">
            <div class="kpi-val">{gf['championship_tb_margin']:.2f} <span>TB</span></div>
            <div class="kpi-title">Championship Margin for Gold</div>
            <div class="kpi-sub">37–37 tie settled by difficulty weight (4.43 vs 4.31)</div>
          </div>
          <div class="kpi-card kpi-pink">
            <div class="kpi-val">{gf['highest_tie_breaker']['value']:.2f} <span>TB</span></div>
            <div class="kpi-title">Highest Difficulty Tie-Breaker</div>
            <div class="kpi-sub">{_esc(gf['highest_tie_breaker']['bib'])} · Average weight of solved problems</div>
          </div>
        </div>

        <!-- Grand Final Score Distribution SVG Bar Chart -->
        <div class="glass-card dist-card">
          <div class="dist-head">
            <span class="card-kicker">GRAND FINAL SCORE DISTRIBUTION (N = 15 ENTRIES · 20–37 / 45)</span>
            <div class="dist-legend">
              <span class="dl-item"><i class="dl-sw" style="background:#FFCF5C;"></i>Gold</span>
              <span class="dl-item"><i class="dl-sw" style="background:#D8E0EA;"></i>Silver</span>
              <span class="dl-item"><i class="dl-sw" style="background:#E09F67;"></i>Bronze</span>
              <span class="dl-item"><i class="dl-sw" style="background:#B39CD0;"></i>Hon. Mention</span>
            </div>
          </div>
          <div class="dist-svg-wrap">{dist_svg}</div>
        </div>

        <!-- Compact Tournament Journey Mini-Flow with White Curved Arrows -->
        <div class="glass-card journey-card">
          <div class="card-kicker">TOURNAMENT JOURNEY</div>
          <div class="journey-flow">
            <div class="j-stage">
              <div class="j-num">{funnel['registered_students']} Registered</div>
              <div class="j-meta">{funnel['registered_entries']} Entries ({funnel['registered_solo_entries']} Solo · {funnel['registered_duo_teams']} Duo)</div>
            </div>
            {hand_drawn_flow_arrow_svg(width=48, height=24)}
            <div class="j-stage">
              <div class="j-num">Phase 1 · 14 Nov</div>
              <div class="j-meta">30 MCQs · {funnel['qualified_grand_final_entries']} Qualified ({funnel['qualified_grand_final_bibs']} Bibs)</div>
            </div>
            {hand_drawn_flow_arrow_svg(width=48, height=24)}
            <div class="j-stage j-stage-gold">
              <div class="j-num">Grand Final · 21 Nov</div>
              <div class="j-meta">45 MCQs · {funnel['placed_grand_final_entries']} Placed ({funnel['placed_grand_final_students']} Finalists)</div>
            </div>
          </div>
          <div class="j-footnote">Phase 2 Semifinals merged into Grand Final · Official Warm-Up Mock held 19 Nov 2026</div>
        </div>

        <!-- Top 3 Ambassadors Shoutout -->
        <div class="glass-card amb-card">
          <div class="card-kicker">AMBASSADOR CHALLENGE — TOP 3 VERIFIED REFERRERS</div>
          <div class="amb-grid">
            {''.join(amb_cards)}
          </div>
        </div>
      </div>

      {_slide_footer(5, logos)}
    </section>
    """


def build_slide_6(data: Dict[str, Any], logos: Dict[str, ProcessedLogo]) -> str:
    cards: List[str] = []
    for sp in data["sponsors"]:
        cards.append(
            f"""
            <div class="sponsor-card">
              <div class="sponsor-stage">
                {_sponsor_logo_markup(sp['id'], logos, compact=False)}
              </div>
              <div class="sponsor-name">{_esc(sp['name'])}</div>
              <div class="sponsor-prize">{_esc(sp['prize_summary'])}</div>
            </div>
            """
        )

    return f"""
    <section class="slide slide-6" data-slide="6">
      <div class="nebula nebula-6"></div>
      {starfield_svg(seed=606, count=160)}

      <div class="slide-inner">
        <header class="slide-header s6-header">
          <span class="eyebrow-pill eyebrow-pink-gold">9 OFFICIAL SAC 2026 PARTNERS · {_esc(data['event']['prize_pool_usd_display'])} PRIZE POOL</span>
          <h2 class="slide-h2 grad-pink-gold">Over $2,300+ in Prizes —<br/>Thank You Sponsors!</h2>
        </header>

        <div class="sponsor-grid-3x3">
          {''.join(cards)}
        </div>

        <div class="s6-bottom-pill">
          <span class="s6-star">★</span>
          <span>Every single Top 15 finalist walked away with verified prizes &amp; diplomas :)</span>
        </div>
      </div>

      {_slide_footer(6, logos)}
    </section>
    """


def build_slide_7(data: Dict[str, Any], logos: Dict[str, ProcessedLogo]) -> str:
    ev = data["event"]
    nxt = ev["next_season"]
    return f"""
    <section class="slide slide-7" data-slide="7">
      <div class="nebula nebula-7"></div>
      {starfield_svg(seed=707, count=200)}

      <!-- Signature Large Dark Ringed Planet Backdrop -->
      <div class="s7-planet-layer">
        {ringed_planet_outro_svg()}
      </div>

      <div class="slide-inner s7-inner">
        <!-- Top Brand Mark + Headline -->
        <div class="s7-top">
          <div class="s7-brand-chip">
            <img src="{logos['supernova'].data_uri}" alt="Supernova Guide" class="s7-mini-logo"/>
            <span>SUPERNOVA GUIDE</span>
          </div>
          <h2 class="s7-headline grad-pink-gold">Thank you for<br/>competing :)!</h2>
        </div>

        <!-- Warm Gold Core Content Over the Ringed Planet -->
        <div class="s7-planet-content">
          <div class="s7-quote">“May the force be with you”</div>
          <div class="s7-divider">
            <span class="s7-div-line"></span>
            <span class="s7-div-star">✦</span>
            <span class="s7-div-line"></span>
          </div>
          <div class="s7-next-eyebrow">NEXT UP · SEASON #02</div>
          <div class="s7-next-title">{_esc(nxt['title'])}</div>
          <div class="s7-next-date">{_esc(nxt['date'])} · {_esc(nxt['status'])}</div>
          <div class="s7-see-you">See you in February 2027!</div>
        </div>

        <!-- Bottom Bio & Website CTA Pill -->
        <div class="s7-bottom-wrap">
          <div class="s7-cta-pill">
            <div class="s7-cta-top">All links, full standings &amp; free training in bio</div>
            <div class="s7-cta-url">{_esc(ev['website'])}</div>
          </div>
          <div class="s7-progress-wrap">
            {_progress_dots(7, 7)}
            <span class="slide-counter">7 / 7</span>
          </div>
        </div>
      </div>
    </section>
    """


# =============================================================================
# FULL DOCUMENT ASSEMBLY
# =============================================================================
def build_html(data: Dict[str, Any], logos: Dict[str, ProcessedLogo]) -> str:
    slides = "\n".join(
        [
            build_slide_1(data, logos),
            build_slide_2(data, logos),
            build_slide_3(data, logos),
            build_slide_4(data, logos),
            build_slide_5(data, logos),
            build_slide_6(data, logos),
            build_slide_7(data, logos),
        ]
    )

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
      background: #05060E;
      color: #FFFFFF;
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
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
      background: radial-gradient(circle at 50% 18%, #0E142B 0%, #070A16 58%, #04050B 100%);
      page-break-after: always;
      break-after: page;
    }}
    .slide:last-child {{
      page-break-after: auto;
      break-after: auto;
    }}

    .bg-stars {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: 1;
      pointer-events: none;
    }}

    .nebula {{
      position: absolute;
      inset: 0;
      z-index: 0;
      pointer-events: none;
    }}
    .nebula-1 {{
      background:
        radial-gradient(ellipse 680px 480px at 50% 34%, rgba(255, 123, 84, 0.16) 0%, rgba(255, 78, 106, 0.06) 45%, transparent 75%),
        radial-gradient(ellipse 520px 380px at 84% 12%, rgba(53, 230, 255, 0.14) 0%, transparent 70%),
        radial-gradient(ellipse 600px 420px at 18% 82%, rgba(179, 156, 208, 0.14) 0%, transparent 70%);
    }}
    .nebula-2 {{
      background:
        radial-gradient(ellipse 720px 420px at 50% 24%, rgba(255, 207, 92, 0.15) 0%, transparent 72%),
        radial-gradient(ellipse 520px 420px at 88% 78%, rgba(179, 156, 208, 0.13) 0%, transparent 70%);
    }}
    .nebula-3 {{
      background:
        radial-gradient(ellipse 640px 400px at 20% 16%, rgba(255, 117, 195, 0.13) 0%, transparent 72%),
        radial-gradient(ellipse 620px 460px at 84% 72%, rgba(91, 192, 255, 0.12) 0%, transparent 72%);
    }}
    .nebula-4 {{
      background:
        radial-gradient(ellipse 700px 440px at 50% 16%, rgba(53, 230, 255, 0.14) 0%, transparent 70%),
        radial-gradient(ellipse 580px 420px at 18% 78%, rgba(124, 255, 178, 0.10) 0%, transparent 72%);
    }}
    .nebula-5 {{
      background:
        radial-gradient(ellipse 680px 420px at 22% 16%, rgba(255, 207, 92, 0.13) 0%, transparent 72%),
        radial-gradient(ellipse 640px 440px at 82% 76%, rgba(53, 230, 255, 0.11) 0%, transparent 72%);
    }}
    .nebula-6 {{
      background:
        radial-gradient(ellipse 740px 440px at 50% 18%, rgba(255, 117, 195, 0.13) 0%, rgba(255, 207, 92, 0.08) 45%, transparent 75%),
        radial-gradient(ellipse 640px 440px at 50% 82%, rgba(139, 108, 255, 0.13) 0%, transparent 72%);
    }}
    .nebula-7 {{
      background:
        radial-gradient(ellipse 780px 480px at 50% 18%, rgba(255, 117, 195, 0.14) 0%, transparent 70%),
        radial-gradient(ellipse 840px 640px at 50% 56%, rgba(53, 230, 255, 0.14) 0%, rgba(125, 92, 255, 0.09) 48%, transparent 78%);
    }}

    .slide-inner {{
      position: relative;
      z-index: 3;
      width: 100%;
      height: 100%;
      padding: 46px 56px 94px;
      display: flex;
      flex-direction: column;
    }}

    /* --- SIGNATURE GRADIENT TEXT --- */
    .grad-sunset {{
      background: linear-gradient(100deg, #FFD166 0%, #FF844B 52%, #FF4E6A 100%);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      color: #FFD166;
    }}
    .grad-gold-sunset {{
      background: linear-gradient(96deg, #FFF0A6 0%, #FFCF5C 42%, #FF7B54 100%);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      color: #FFCF5C;
    }}
    .grad-cosmic {{
      background: linear-gradient(95deg, #FF75C3 0%, #C6A4F7 52%, #5BC0FF 100%);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      color: #C6A4F7;
    }}
    .grad-mint {{
      background: linear-gradient(95deg, #35E6FF 0%, #7CFFB2 100%);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      color: #35E6FF;
    }}
    .grad-pink-gold {{
      background: linear-gradient(95deg, #FF75C3 0%, #FFB56B 54%, #FFE07D 100%);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      color: #FFB56B;
    }}

    /* --- COMMON HEADERS & CARDS --- */
    .slide-header {{
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      gap: 8px;
      margin-bottom: 20px;
    }}
    .eyebrow-pill {{
      font-family: 'Space Mono', monospace;
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      padding: 6px 14px;
      border-radius: 999px;
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }}
    .eyebrow-gold {{
      background: rgba(255, 207, 92, 0.13);
      border: 1px solid rgba(255, 207, 92, 0.38);
      color: #FFD770;
    }}
    .eyebrow-cosmic {{
      background: rgba(179, 156, 208, 0.15);
      border: 1px solid rgba(255, 117, 195, 0.36);
      color: #F0B6FF;
    }}
    .eyebrow-mint {{
      background: rgba(53, 230, 255, 0.12);
      border: 1px solid rgba(124, 255, 178, 0.36);
      color: #7CFFB2;
    }}
    .eyebrow-pink-gold {{
      background: rgba(255, 117, 195, 0.14);
      border: 1px solid rgba(255, 207, 92, 0.42);
      color: #FFD482;
    }}

    .slide-h2 {{
      font-family: 'Poppins', sans-serif;
      font-size: 49px;
      font-weight: 800;
      line-height: 1.09;
      letter-spacing: -0.025em;
    }}
    .slide-sub {{
      font-size: 17.5px;
      font-weight: 500;
      color: #B4C0D8;
      line-height: 1.38;
    }}

    .glass-card {{
      background: rgba(16, 18, 28, 0.86);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 20px;
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.42);
    }}

    .card-kicker {{
      font-family: 'Space Mono', monospace;
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.09em;
      text-transform: uppercase;
      color: #93A5C9;
      margin-bottom: 12px;
    }}

    .flag-group {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
      vertical-align: middle;
    }}
    .flag-svg {{
      display: inline-block;
      flex-shrink: 0;
    }}

    .tb-chip {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      font-weight: 700;
      color: #5CE8FF;
      background: rgba(53, 230, 255, 0.11);
      border: 1px solid rgba(53, 230, 255, 0.28);
      padding: 5px 11px;
      border-radius: 9px;
      white-space: nowrap;
    }}
    .tb-gold {{
      color: #FFE082;
      background: rgba(255, 207, 92, 0.16);
      border-color: rgba(255, 207, 92, 0.44);
    }}
    .tb-highest {{
      color: #FFE48F;
      background: linear-gradient(90deg, rgba(255, 207, 92, 0.24), rgba(255, 117, 195, 0.20));
      border: 1px solid rgba(255, 207, 92, 0.62);
      font-size: 13px;
      padding: 5px 10px;
    }}

    /* --- CONSISTENT FOOTER (SLIDES 2-6) --- */
    .slide-footer {{
      position: absolute;
      left: 56px;
      right: 56px;
      bottom: 28px;
      height: 48px;
      z-index: 5;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-top: 1px solid rgba(255, 255, 255, 0.09);
      padding-top: 12px;
    }}
    .footer-brand {{
      display: flex;
      align-items: center;
      gap: 11px;
    }}
    .footer-logo {{
      width: 32px;
      height: 32px;
      border-radius: 50%;
      object-fit: contain;
    }}
    .footer-brand-text {{
      font-family: 'Space Mono', monospace;
      font-size: 12.5px;
      font-weight: 700;
      letter-spacing: 0.07em;
      color: #8E9CB8;
    }}
    .f-sep {{ color: #FFCF5C; margin: 0 4px; }}
    .footer-right {{
      display: flex;
      align-items: center;
      gap: 14px;
    }}
    .progress-dots {{
      display: flex;
      align-items: center;
      gap: 7px;
    }}
    .pdot {{
      width: 8px;
      height: 8px;
      border-radius: 99px;
      background: rgba(255, 255, 255, 0.20);
    }}
    .pdot.active {{
      width: 24px;
      background: linear-gradient(90deg, #FFD166, #FF75C3);
    }}
    .slide-counter {{
      font-family: 'Space Mono', monospace;
      font-size: 13px;
      font-weight: 700;
      color: #B9C4DC;
    }}

    /* =====================================================================
       SLIDE 1: COVER
       ===================================================================== */
    .s1-inner {{
      padding: 44px 54px 40px;
      justify-content: space-between;
    }}
    .s1-top {{
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 20px;
    }}
    .s1-note-wrap {{
      display: flex;
      flex-direction: column;
      gap: 12px;
      padding-top: 8px;
    }}
    .s1-eyebrow {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: #9FB2D6;
    }}
    .s1-playful-pill {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      background: rgba(20, 24, 40, 0.86);
      border: 1px solid rgba(255, 209, 102, 0.42);
      color: #FFE49E;
      padding: 10px 20px;
      border-radius: 999px;
      font-size: 19px;
      font-weight: 600;
      width: fit-content;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
    }}
    .pulse-dot {{
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: #2BE38A;
      box-shadow: 0 0 12px #2BE38A;
    }}
    .s1-logo-ring {{
      width: 146px;
      height: 146px;
      border-radius: 50%;
      padding: 4px;
      background: radial-gradient(circle, rgba(53, 230, 255, 0.35) 0%, rgba(179, 156, 208, 0.18) 65%, transparent 100%);
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .s1-logo {{
      width: 136px;
      height: 136px;
      border-radius: 50%;
      object-fit: contain;
    }}

    .s1-hero {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      margin-top: -10px;
    }}
    .s1-title-top {{
      font-family: 'Poppins', sans-serif;
      font-size: 118px;
      font-weight: 900;
      line-height: 0.96;
      letter-spacing: -0.03em;
    }}
    .s1-title-sub {{
      font-family: 'Poppins', sans-serif;
      font-size: 80px;
      font-weight: 800;
      line-height: 1.04;
      letter-spacing: -0.025em;
      margin-top: 8px;
    }}
    .s1-maple-wrap {{
      margin-top: 12px;
      display: flex;
      justify-content: center;
    }}

    .s1-stats {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 18px;
    }}
    .s1-stat-card {{
      background: rgba(16, 18, 28, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 20px;
      padding: 20px 16px;
      text-align: center;
      position: relative;
      overflow: hidden;
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.42);
    }}
    .s1-stat-card::before {{
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 4px;
    }}
    .accent-cyan::before {{ background: linear-gradient(90deg, #35E6FF, #7CFFB2); }}
    .accent-pink::before {{ background: linear-gradient(90deg, #FF75C3, #B39CD0); }}
    .accent-gold::before {{ background: linear-gradient(90deg, #FFD166, #FF7B54); }}
    .s1-stat-num {{
      font-family: 'Space Mono', monospace;
      font-size: 46px;
      font-weight: 700;
      line-height: 1.1;
      color: #FFFFFF;
    }}
    .accent-cyan .s1-stat-num {{ color: #6EF3FF; }}
    .accent-pink .s1-stat-num {{ color: #F5A3E8; }}
    .accent-gold .s1-stat-num {{ color: #FFCF5C; }}
    .s1-stat-lbl {{
      font-size: 18px;
      font-weight: 600;
      color: #C7D2E8;
      margin-top: 4px;
    }}

    .s1-swipe {{
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 16px;
      padding: 2px 0;
    }}
    .s1-swipe-text {{
      font-family: 'Poppins', sans-serif;
      font-size: 32px;
      font-weight: 700;
      letter-spacing: -0.01em;
    }}

    .s1-sponsor-strip {{
      background: rgba(14, 17, 28, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 22px;
      padding: 16px 20px 18px;
      display: flex;
      flex-direction: column;
      gap: 11px;
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.44);
    }}
    .s1-sp-title {{
      font-family: 'Space Mono', monospace;
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.11em;
      text-align: center;
      color: #FFCF5C;
    }}
    .s1-sp-row {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 10px;
      align-items: center;
    }}
    .s1-sp-row-2 {{
      grid-template-columns: repeat(4, 1fr);
      padding: 0 38px;
    }}
    .s1-sp-pill {{
      background: rgba(255, 255, 255, 0.035);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 12px;
      height: 54px;
      padding: 6px 10px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .dual-logo {{
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .dual-logo img {{
      object-fit: contain;
      display: block;
    }}
    .sponsor-img {{
      object-fit: contain;
      display: block;
    }}
    .pavonis-glow {{
      filter: drop-shadow(0 0 8px rgba(91, 192, 255, 0.35));
    }}
    .photopills-lockup {{
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: 'Poppins', sans-serif;
      font-weight: 700;
      color: #FFFFFF;
      letter-spacing: -0.015em;
    }}

    /* =====================================================================
       SLIDE 2: PODIUM (#1 - #5)
       ===================================================================== */
    .corner-stars-tr {{
      position: absolute;
      top: 24px;
      right: 26px;
      z-index: 2;
      pointer-events: none;
    }}
    .corner-stars-bl {{
      position: absolute;
      bottom: 84px;
      left: 16px;
      z-index: 2;
      opacity: 0.65;
      pointer-events: none;
    }}

    .s2-header {{ margin-bottom: 26px; }}
    .champion-card {{
      background: linear-gradient(135deg, rgba(255, 207, 92, 0.15) 0%, rgba(22, 20, 32, 0.92) 48%, rgba(16, 18, 28, 0.92) 100%);
      border: 1.8px solid rgba(255, 207, 92, 0.58);
      border-radius: 24px;
      padding: 30px 32px 26px;
      margin-bottom: 24px;
      box-shadow: 0 18px 46px rgba(0, 0, 0, 0.50), inset 0 1px 0 rgba(255, 232, 150, 0.25);
    }}
    .champ-top-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 20px;
    }}
    .medal-badge {{
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.06em;
      padding: 7px 14px;
      border-radius: 999px;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }}
    .badge-gold {{
      background: rgba(255, 207, 92, 0.22);
      border: 1px solid rgba(255, 207, 92, 0.62);
      color: #FFE17D;
    }}
    .badge-silver {{
      background: rgba(216, 224, 234, 0.15);
      border: 1px solid rgba(216, 224, 234, 0.44);
      color: #E8EFF8;
    }}
    .tiebreak-callout {{
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 15.5px;
      font-weight: 700;
      color: #121016;
      background: linear-gradient(90deg, #FFE07D 0%, #FFAE52 100%);
      padding: 8px 18px;
      border-radius: 999px;
      box-shadow: 0 6px 20px rgba(255, 190, 80, 0.35);
    }}
    .champ-main {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
    }}
    .champ-left {{
      display: flex;
      flex-direction: column;
      gap: 14px;
    }}
    .champ-name {{
      font-family: 'Poppins', sans-serif;
      font-size: 42px;
      font-weight: 800;
      line-height: 1.08;
      color: #FFFFFF;
      letter-spacing: -0.02em;
    }}
    .champ-meta-row {{
      display: flex;
      align-items: center;
      gap: 14px;
      flex-wrap: wrap;
    }}
    .champ-bib {{
      font-family: 'Space Mono', monospace;
      font-size: 17.5px;
      font-weight: 700;
      color: #5CF2A9;
      background: rgba(43, 227, 138, 0.12);
      border: 1px solid rgba(43, 227, 138, 0.34);
      padding: 6px 13px;
      border-radius: 8px;
    }}
    .champ-country {{
      display: inline-flex;
      align-items: center;
      gap: 9px;
      font-size: 19.5px;
      font-weight: 600;
      color: #E6ECF8;
    }}
    .champ-right {{
      text-align: right;
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      gap: 10px;
      flex-shrink: 0;
    }}
    .champ-score {{
      font-family: 'Space Mono', monospace;
      font-size: 58px;
      font-weight: 700;
      line-height: 1;
      color: #FFCF5C;
    }}
    .champ-score span {{
      font-size: 24px;
      color: #B8A574;
      margin-left: 4px;
    }}
    .champ-sub-metrics {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .pct-pill-gold {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      font-weight: 700;
      color: #FFE494;
      background: rgba(255, 255, 255, 0.06);
      border: 1px solid rgba(255, 255, 255, 0.12);
      padding: 5px 10px;
      border-radius: 9px;
    }}
    .podium-meter {{
      width: 100%;
      height: 7px;
      background: rgba(255, 255, 255, 0.07);
      border-radius: 99px;
      overflow: hidden;
      margin-top: 6px;
    }}
    .champ-meter {{
      height: 8px;
      margin-top: 22px;
    }}
    .podium-meter-fill {{
      height: 100%;
      border-radius: 99px;
    }}
    .gold-fill {{
      background: linear-gradient(90deg, #FFD166 0%, #FF8C42 100%);
    }}
    .silver-fill {{
      background: linear-gradient(90deg, #D8E0EA 0%, #7CC7FF 100%);
    }}

    .podium-duo-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 22px;
      margin-bottom: 24px;
    }}
    .podium-silver-card {{
      background: linear-gradient(155deg, rgba(216, 224, 234, 0.09) 0%, rgba(16, 18, 28, 0.90) 58%);
      border: 1.4px solid rgba(216, 224, 234, 0.34);
      border-radius: 22px;
      padding: 26px 26px 24px;
      display: flex;
      flex-direction: column;
      gap: 15px;
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.44);
    }}
    .ps-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .entry-kind {{
      font-family: 'Space Mono', monospace;
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.08em;
      color: #93A5C9;
    }}
    .ps-name-row {{
      display: flex;
      align-items: baseline;
      gap: 10px;
      flex-wrap: wrap;
    }}
    .ps-name {{
      font-family: 'Poppins', sans-serif;
      font-size: 33px;
      font-weight: 800;
      color: #FFFFFF;
      line-height: 1.12;
    }}
    .duo-sub-tag {{
      font-family: 'Space Mono', monospace;
      font-size: 12.5px;
      font-weight: 700;
      color: #C7B2FF;
      background: rgba(179, 156, 208, 0.16);
      border: 1px solid rgba(179, 156, 208, 0.34);
      padding: 3px 9px;
      border-radius: 99px;
    }}
    .ps-bib {{
      font-family: 'Space Mono', monospace;
      font-size: 16px;
      font-weight: 700;
      color: #5CF2A9;
    }}
    .ps-country {{
      display: flex;
      align-items: center;
      gap: 9px;
      font-size: 17.5px;
      font-weight: 600;
      color: #CFD8EB;
    }}
    .ps-score-bar {{
      margin-top: 8px;
      padding-top: 16px;
      border-top: 1px solid rgba(255, 255, 255, 0.09);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .ps-score-val {{
      font-family: 'Space Mono', monospace;
      font-size: 38px;
      font-weight: 700;
      color: #EEF3FA;
    }}
    .ps-score-den {{
      font-family: 'Space Mono', monospace;
      font-size: 18px;
      color: #8A98B5;
      margin-left: 4px;
    }}

    .silver-rows-stack {{
      display: flex;
      flex-direction: column;
      gap: 18px;
    }}
    .silver-row-card {{
      background: rgba(16, 18, 28, 0.88);
      border: 1px solid rgba(216, 224, 234, 0.26);
      border-radius: 20px;
      padding: 23px 28px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      box-shadow: 0 10px 28px rgba(0, 0, 0, 0.38);
    }}
    .srow-left {{
      display: flex;
      align-items: center;
      gap: 20px;
    }}
    .rank-box {{
      font-family: 'Space Mono', monospace;
      font-size: 20px;
      font-weight: 700;
      min-width: 58px;
      height: 50px;
      border-radius: 13px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .rank-silver {{
      background: rgba(216, 224, 234, 0.15);
      border: 1px solid rgba(216, 224, 234, 0.42);
      color: #ECF2FA;
    }}
    .rank-bronze {{
      background: rgba(224, 159, 103, 0.16);
      border: 1px solid rgba(224, 159, 103, 0.46);
      color: #F0B47E;
      min-width: 56px;
      height: 44px;
      font-size: 17.5px;
      border-radius: 11px;
    }}
    .rank-honor {{
      background: rgba(179, 156, 208, 0.16);
      border: 1px solid rgba(179, 156, 208, 0.44);
      color: #D7C4F4;
      min-width: 56px;
      height: 44px;
      font-size: 17.5px;
      border-radius: 11px;
    }}
    .srow-id {{
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}
    .srow-top-line {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}
    .srow-bib {{
      font-family: 'Space Mono', monospace;
      font-size: 21px;
      font-weight: 700;
      color: #FFFFFF;
    }}
    .srow-callsign {{
      font-family: 'Poppins', sans-serif;
      font-size: 21px;
      font-weight: 700;
      color: #FFCF5C;
    }}
    .srow-solo-tag {{
      font-family: 'Space Mono', monospace;
      font-size: 13px;
      font-weight: 700;
      color: #93A5C9;
      background: rgba(255, 255, 255, 0.06);
      padding: 3px 10px;
      border-radius: 6px;
    }}
    .srow-meta {{
      display: flex;
      align-items: center;
      gap: 9px;
      font-size: 16px;
      color: #B8C4DC;
      font-weight: 500;
    }}
    .meta-dot {{ color: #647394; }}
    .silver-txt {{ color: #D8E0EA; font-weight: 600; }}
    .srow-right {{
      display: flex;
      align-items: center;
      gap: 16px;
    }}
    .srow-score {{
      font-family: 'Space Mono', monospace;
      font-size: 30px;
      font-weight: 700;
      color: #FFFFFF;
    }}
    .srow-score span {{
      font-size: 16.5px;
      color: #8493B2;
    }}

    .s2-swipe {{
      margin-top: auto;
      display: flex;
      align-items: center;
      justify-content: flex-end;
      gap: 14px;
      padding-top: 18px;
    }}
    .s2-swipe-text {{
      font-family: 'Poppins', sans-serif;
      font-size: 27px;
      font-weight: 700;
    }}

    /* =====================================================================
       SLIDE 3: FULL STANDINGS (#6 - #15)
       ===================================================================== */
    .corner-moon-tr {{
      position: absolute;
      top: 18px;
      right: 22px;
      z-index: 2;
      pointer-events: none;
      opacity: 0.92;
    }}
    .s3-header {{
      margin-bottom: 22px;
      max-width: 790px;
    }}
    .lb-section {{
      margin-bottom: 22px;
    }}
    .lb-sec-head {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.1em;
      display: flex;
      align-items: center;
      gap: 9px;
      margin-bottom: 12px;
    }}
    .bronze-head {{ color: #F0B47E; }}
    .honor-head {{ color: #D7C4F4; }}
    .sec-dot {{
      width: 10px;
      height: 10px;
      border-radius: 50%;
    }}
    .bronze-dot {{ background: #E09F67; box-shadow: 0 0 10px #E09F67; }}
    .honor-dot {{ background: #B39CD0; box-shadow: 0 0 10px #B39CD0; }}

    .lb-stack {{
      display: flex;
      flex-direction: column;
      gap: 10.5px;
    }}
    .lb-row {{
      background: rgba(16, 18, 28, 0.87);
      border: 1px solid rgba(255, 255, 255, 0.10);
      border-radius: 16px;
      padding: 14px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
    }}
    .lb-row-honor-star {{
      border-color: rgba(255, 207, 92, 0.44);
      background: linear-gradient(90deg, rgba(255, 207, 92, 0.09) 0%, rgba(16, 18, 28, 0.90) 52%);
    }}
    .lb-left {{
      display: flex;
      align-items: center;
      gap: 15px;
      min-width: 0;
    }}
    .lb-identity {{
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }}
    .lb-bib {{
      font-family: 'Space Mono', monospace;
      font-size: 18px;
      font-weight: 700;
      color: #FFFFFF;
      white-space: nowrap;
    }}
    .lb-callsign {{
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 17px;
      font-weight: 700;
      color: #FFD77A;
      white-space: nowrap;
    }}
    .lb-solo {{
      font-family: 'Space Mono', monospace;
      font-size: 12.5px;
      font-weight: 700;
      color: #8E9DBB;
      background: rgba(255, 255, 255, 0.055);
      padding: 3px 9px;
      border-radius: 6px;
    }}
    .highest-tb-tag {{
      font-family: 'Space Mono', monospace;
      font-size: 12px;
      font-weight: 700;
      color: #FFE48F;
      background: linear-gradient(90deg, rgba(255, 207, 92, 0.24), rgba(255, 117, 195, 0.20));
      border: 1px solid rgba(255, 207, 92, 0.56);
      padding: 3px 10px;
      border-radius: 99px;
      white-space: nowrap;
    }}
    .lb-right {{
      display: flex;
      align-items: center;
      gap: 16px;
      flex-shrink: 0;
    }}
    .lb-country {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-family: 'Space Mono', monospace;
      font-size: 14.5px;
      font-weight: 700;
      color: #D2DCF0;
      min-width: 64px;
    }}
    .lb-score {{
      font-family: 'Space Mono', monospace;
      font-size: 22px;
      font-weight: 700;
      color: #FFFFFF;
      min-width: 86px;
      text-align: right;
    }}
    .lb-score span {{
      font-size: 14px;
      color: #8493B2;
      margin-left: 1px;
    }}
    .lb-tb {{
      min-width: 96px;
      text-align: center;
    }}

    .privacy-pill {{
      margin-top: auto;
      background: rgba(53, 230, 255, 0.08);
      border: 1px solid rgba(53, 230, 255, 0.30);
      border-radius: 15px;
      padding: 15px 22px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      font-size: 16px;
      font-weight: 600;
      color: #C7E8FF;
      text-align: center;
    }}
    .priv-icon {{ color: #35E6FF; font-size: 16px; }}

    /* =====================================================================
       SLIDE 4: GLOBAL REACH & DEMOGRAPHICS
       ===================================================================== */
    .s4-header {{ margin-bottom: 20px; }}
    .s4-header .slide-h2 {{ font-size: 46px; }}
    .s4-header .slide-sub {{ font-size: 15.5px; }}

    .chart-card-countries {{
      padding: 22px 26px;
      margin-bottom: 20px;
    }}
    .cbar-list {{
      display: flex;
      flex-direction: column;
      gap: 10.5px;
    }}
    .cbar-row {{
      display: grid;
      grid-template-columns: 172px 1fr 118px;
      align-items: center;
      gap: 14px;
    }}
    .cbar-label {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .cbar-name {{
      font-size: 16.5px;
      font-weight: 600;
      color: #EDF2FA;
      white-space: nowrap;
    }}
    .cbar-track {{
      height: 18px;
      background: rgba(255, 255, 255, 0.06);
      border-radius: 99px;
      overflow: hidden;
    }}
    .cbar-fill {{
      height: 100%;
      border-radius: 99px;
    }}
    .cbar-val {{
      font-family: 'Space Mono', monospace;
      text-align: right;
      white-space: nowrap;
    }}
    .cbar-num {{
      font-size: 17px;
      font-weight: 700;
    }}
    .cbar-pct {{
      font-size: 13px;
      color: #8E9CB8;
      margin-left: 3px;
    }}

    .chart-card-regions {{
      padding: 22px 26px;
      margin-bottom: 20px;
    }}
    .region-grid {{
      display: grid;
      grid-template-columns: 236px 1fr;
      gap: 24px;
      align-items: center;
    }}
    .donut-wrap {{
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .rleg-list {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 11px 16px;
    }}
    .rleg-item {{
      display: flex;
      align-items: center;
      gap: 9px;
      background: rgba(255, 255, 255, 0.035);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 11px;
      padding: 10px 13px;
    }}
    .rleg-dot {{
      width: 10px;
      height: 10px;
      border-radius: 50%;
      flex-shrink: 0;
    }}
    .rleg-name {{
      font-size: 14.5px;
      font-weight: 600;
      color: #E2E9F7;
      flex: 1;
      white-space: nowrap;
    }}
    .rleg-val {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      color: #FFFFFF;
      white-space: nowrap;
    }}
    .rleg-val span {{
      font-size: 11.5px;
      color: #8E9CB8;
    }}

    .delegation-card {{
      padding: 20px 24px;
      margin-top: auto;
    }}
    .del-cloud {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }}
    .del-chip {{
      display: inline-flex;
      align-items: center;
      gap: 9px;
      background: rgba(255, 255, 255, 0.045);
      border: 1px solid rgba(124, 255, 178, 0.28);
      border-radius: 11px;
      padding: 10px 14px;
    }}
    .del-school {{
      font-size: 14.5px;
      font-weight: 600;
      color: #EEF3FA;
    }}
    .del-count {{
      font-family: 'Space Mono', monospace;
      font-size: 14.5px;
      font-weight: 700;
      color: #7CFFB2;
      background: rgba(124, 255, 178, 0.14);
      padding: 2px 9px;
      border-radius: 6px;
    }}

    /* =====================================================================
       SLIDE 5: INSIDE THE NUMBERS
       ===================================================================== */
    .s5-header {{ margin-bottom: 18px; }}
    .s5-header .slide-h2 {{ font-size: 50px; }}

    .kpi-grid-2x2 {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      margin-bottom: 18px;
    }}
    .kpi-card {{
      background: rgba(16, 18, 28, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 19px;
      padding: 19px 22px;
      position: relative;
      overflow: hidden;
    }}
    .kpi-card::before {{
      content: '';
      position: absolute;
      left: 0;
      top: 0;
      bottom: 0;
      width: 4px;
    }}
    .kpi-cyan::before {{ background: #35E6FF; }}
    .kpi-mint::before {{ background: #7CFFB2; }}
    .kpi-gold::before {{ background: #FFCF5C; }}
    .kpi-pink::before {{ background: #FF75C3; }}

    .kpi-val {{
      font-family: 'Space Mono', monospace;
      font-size: 40px;
      font-weight: 700;
      line-height: 1.05;
      color: #FFFFFF;
    }}
    .kpi-cyan .kpi-val {{ color: #5CE8FF; }}
    .kpi-mint .kpi-val {{ color: #7CFFB2; }}
    .kpi-gold .kpi-val {{ color: #FFCF5C; }}
    .kpi-pink .kpi-val {{ color: #FF94D2; }}
    .kpi-val span {{
      font-size: 19px;
      color: #8C9AB8;
    }}
    .kpi-title {{
      font-size: 16.5px;
      font-weight: 700;
      color: #F2F5FC;
      margin-top: 7px;
    }}
    .kpi-sub {{
      font-size: 13.5px;
      color: #97A5C4;
      margin-top: 4px;
      line-height: 1.35;
    }}

    .dist-card {{
      padding: 18px 24px 14px;
      margin-bottom: 18px;
    }}
    .dist-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 8px;
    }}
    .dist-head .card-kicker {{ margin-bottom: 0; }}
    .dist-legend {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}
    .dl-item {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-family: 'Space Mono', monospace;
      font-size: 11px;
      color: #AEBBD6;
    }}
    .dl-sw {{
      width: 9px;
      height: 9px;
      border-radius: 3px;
      display: inline-block;
    }}
    .dist-svg-wrap {{
      display: flex;
      justify-content: center;
    }}

    .journey-card {{
      padding: 18px 24px 16px;
      margin-bottom: 18px;
    }}
    .journey-flow {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }}
    .j-stage {{
      flex: 1;
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 14px;
      padding: 14px 14px;
      text-align: center;
    }}
    .j-stage-gold {{
      background: rgba(255, 207, 92, 0.10);
      border-color: rgba(255, 207, 92, 0.42);
    }}
    .j-num {{
      font-family: 'Poppins', sans-serif;
      font-size: 18px;
      font-weight: 700;
      color: #FFFFFF;
    }}
    .j-stage-gold .j-num {{ color: #FFE07D; }}
    .j-meta {{
      font-family: 'Space Mono', monospace;
      font-size: 12px;
      color: #A4B2CE;
      margin-top: 5px;
      line-height: 1.38;
    }}
    .flow-arrow {{ flex-shrink: 0; }}
    .j-footnote {{
      font-size: 13px;
      color: #8E9CB8;
      text-align: center;
      margin-top: 11px;
    }}

    .amb-card {{
      padding: 18px 22px 18px;
      margin-top: auto;
    }}
    .amb-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 13px;
    }}
    .amb-chip {{
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.10);
      border-radius: 13px;
      padding: 12px 14px;
    }}
    .amb-gold {{ border-color: rgba(255, 207, 92, 0.44); background: rgba(255, 207, 92, 0.08); }}
    .amb-silver {{ border-color: rgba(216, 224, 234, 0.34); }}
    .amb-bronze {{ border-color: rgba(224, 159, 103, 0.36); }}
    .amb-top {{
      display: flex;
      align-items: center;
      gap: 7px;
    }}
    .amb-rank {{
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      color: #FFCF5C;
    }}
    .amb-silver .amb-rank {{ color: #D8E0EA; }}
    .amb-bronze .amb-rank {{ color: #E09F67; }}
    .amb-handle {{
      font-family: 'Space Mono', monospace;
      font-size: 13px;
      font-weight: 700;
      color: #FFFFFF;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }}
    .amb-sub {{
      font-size: 12.5px;
      color: #9FB0CF;
      margin-top: 5px;
    }}

    /* =====================================================================
       SLIDE 6: 9 OFFICIAL SPONSORS
       ===================================================================== */
    .s6-header {{
      align-items: center;
      text-align: center;
      margin-bottom: 24px;
    }}
    .s6-header .slide-h2 {{
      font-size: 48px;
      line-height: 1.12;
    }}
    .sponsor-grid-3x3 {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 20px;
    }}
    .sponsor-card {{
      background: rgba(16, 18, 28, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 22px;
      padding: 20px 18px 22px;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.44);
    }}
    .sponsor-stage {{
      width: 100%;
      height: 158px;
      border-radius: 16px;
      background: radial-gradient(circle at 50% 50%, rgba(255, 255, 255, 0.055) 0%, rgba(255, 255, 255, 0.018) 100%);
      border: 1px solid rgba(255, 255, 255, 0.08);
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 16px;
      margin-bottom: 16px;
    }}
    .sponsor-name {{
      font-family: 'Poppins', sans-serif;
      font-size: 19.5px;
      font-weight: 700;
      color: #FFFFFF;
      line-height: 1.2;
      margin-bottom: 7px;
    }}
    .sponsor-prize {{
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 14.5px;
      font-weight: 600;
      color: #B8C6E0;
      line-height: 1.35;
      min-height: 40px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .s6-bottom-pill {{
      margin-top: auto;
      background: linear-gradient(90deg, rgba(255, 207, 92, 0.14) 0%, rgba(255, 117, 195, 0.11) 50%, rgba(53, 230, 255, 0.12) 100%);
      border: 1px solid rgba(255, 207, 92, 0.44);
      border-radius: 16px;
      padding: 18px 26px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 11px;
      font-size: 18.5px;
      font-weight: 700;
      color: #FFF0BE;
      text-align: center;
    }}
    .s6-star {{ color: #FFCF5C; font-size: 20px; }}

    /* =====================================================================
       SLIDE 7: CLOSING RINGED PLANET OUTRO
       ===================================================================== */
    .s7-planet-layer {{
      position: absolute;
      left: 0;
      right: 0;
      top: 300px;
      z-index: 2;
      display: flex;
      justify-content: center;
      pointer-events: none;
    }}
    .s7-inner {{
      padding: 50px 56px 42px;
      align-items: center;
      justify-content: space-between;
      text-align: center;
    }}
    .s7-top {{
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 16px;
    }}
    .s7-brand-chip {{
      display: inline-flex;
      align-items: center;
      gap: 12px;
      background: rgba(16, 18, 28, 0.84);
      border: 1px solid rgba(255, 255, 255, 0.14);
      padding: 8px 20px 8px 10px;
      border-radius: 999px;
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: #DCE5F8;
    }}
    .s7-mini-logo {{
      width: 40px;
      height: 40px;
      border-radius: 50%;
    }}
    .s7-headline {{
      font-family: 'Poppins', sans-serif;
      font-size: 66px;
      font-weight: 800;
      line-height: 1.07;
      letter-spacing: -0.025em;
    }}

    .s7-planet-content {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 14px;
      max-width: 600px;
      padding: 28px 34px;
      margin-top: -12px;
      background: radial-gradient(ellipse at center, rgba(7, 10, 22, 0.78) 0%, rgba(7, 10, 22, 0.42) 56%, rgba(7, 10, 22, 0.0) 80%);
      border-radius: 999px;
    }}
    .s7-quote {{
      font-family: 'Poppins', sans-serif;
      font-size: 32px;
      font-weight: 700;
      font-style: italic;
      color: #FFE07D;
      text-shadow: 0 4px 22px rgba(0, 0, 0, 0.92);
    }}
    .s7-divider {{
      display: flex;
      align-items: center;
      gap: 14px;
      width: 240px;
    }}
    .s7-div-line {{
      flex: 1;
      height: 1px;
      background: linear-gradient(90deg, transparent, rgba(255, 207, 92, 0.65), transparent);
    }}
    .s7-div-star {{
      color: #35E6FF;
      font-size: 16px;
    }}
    .s7-next-eyebrow {{
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.14em;
      color: #5CE8FF;
      margin-top: 2px;
    }}
    .s7-next-title {{
      font-family: 'Poppins', sans-serif;
      font-size: 33px;
      font-weight: 800;
      line-height: 1.15;
      color: #FFFFFF;
      white-space: nowrap;
      text-shadow: 0 4px 20px rgba(0, 0, 0, 0.92);
    }}
    .s7-next-date {{
      font-size: 18px;
      font-weight: 600;
      color: #D2DEF5;
      background: rgba(9, 13, 27, 0.88);
      border: 1px solid rgba(53, 230, 255, 0.40);
      padding: 8px 20px;
      border-radius: 999px;
    }}
    .s7-see-you {{
      font-family: 'Poppins', sans-serif;
      font-size: 24px;
      font-weight: 700;
      color: #FFCF5C;
      margin-top: 2px;
      text-shadow: 0 4px 16px rgba(0, 0, 0, 0.95);
    }}

    .s7-bottom-wrap {{
      width: 100%;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 18px;
    }}
    .s7-cta-pill {{
      width: 100%;
      max-width: 780px;
      background: rgba(14, 17, 29, 0.90);
      border: 1.5px solid rgba(53, 230, 255, 0.42);
      border-radius: 22px;
      padding: 20px 30px;
      box-shadow: 0 16px 42px rgba(0, 0, 0, 0.55);
    }}
    .s7-cta-top {{
      font-size: 19px;
      font-weight: 600;
      color: #FFE49E;
      margin-bottom: 6px;
    }}
    .s7-cta-url {{
      font-family: 'Space Mono', monospace;
      font-size: 24px;
      font-weight: 700;
      color: #35E6FF;
      letter-spacing: -0.01em;
    }}
    .s7-progress-wrap {{
      display: flex;
      align-items: center;
      gap: 14px;
    }}

    /* --- CANVA-EDITABLE VECTOR PDF PRINT CLEANUP ---
       Keeps full multi-stop CSS gradients & text-shadows on the 2x Retina PNGs,
       while ensuring Chromium's PDF backend emits crisp native editable text
       objects with zero 1px background-clip hairlines and zero duplicated
       text-shadow glyphs when imported into Canva. */
    @media print {{
      .grad-sunset,
      .grad-gold-sunset,
      .grad-cosmic,
      .grad-mint,
      .grad-pink-gold {{
        background: none !important;
        -webkit-background-clip: border-box !important;
        background-clip: border-box !important;
        -webkit-text-fill-color: currentColor !important;
      }}
      .grad-sunset {{ color: #FF8E52 !important; }}
      .s1-title-top.grad-sunset {{ color: #FFD166 !important; }}
      .grad-gold-sunset {{ color: #FFCF5C !important; }}
      .grad-cosmic {{ color: #E29BFF !important; }}
      .grad-mint {{ color: #5CF0E8 !important; }}
      .grad-pink-gold {{ color: #FF9F7A !important; }}
      .s7-quote,
      .s7-next-title,
      .s7-see-you {{
        text-shadow: none !important;
      }}
    }}
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>SAC 2026 — Official Final Leaderboard (Instagram Carousel)</title>
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Poppins:ital,wght@0,600;0,700;0,800;0,900;1,700&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet"/>
  <style>{css}</style>
</head>
<body>
{slides}
</body>
</html>
"""


def render_carousel(out_dir: Path, save_html: bool = False) -> None:
    if not STATS_JSON.exists():
        raise FileNotFoundError(
            f"Missing {STATS_JSON}. Run `python3 scripts/sac2026_stats.py` first."
        )

    data = json.loads(STATS_JSON.read_text(encoding="utf-8"))
    logos = load_all_logos()
    print("Loaded & dark-mode optimized logo assets:")
    for key, asset in logos.items():
        print(f"  - {key:18s} ({asset.width}x{asset.height}): {asset.notes}")

    html_doc = build_html(data, logos)
    out_dir.mkdir(parents=True, exist_ok=True)

    if save_html:
        html_path = out_dir / "carousel_preview.html"
        html_path.write_text(html_doc, encoding="utf-8")
        print(f"Saved preview HTML: {html_path}")

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".html", encoding="utf-8", delete=False
    ) as tmp:
        tmp.write(html_doc)
        tmp_path = Path(tmp.name)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            context = browser.new_context(
                viewport={"width": SLIDE_W, "height": SLIDE_H},
                device_scale_factor=2,
            )
            page = context.new_page()
            page.goto(tmp_path.as_uri(), wait_until="networkidle")
            page.evaluate("() => document.fonts.ready")
            page.wait_for_timeout(450)

            # Verify loaded Google fonts
            loaded_fonts = page.evaluate(
                "() => [...document.fonts].filter(f => f.status === 'loaded').map(f => `${f.family}:${f.weight}`)"
            )
            print(f"Loaded web fonts ({len(loaded_fonts)} faces): {', '.join(sorted(set(loaded_fonts))[:10])}")

            # 1. Render 7× 2x Retina PNG slides (2160x2700px)
            slide_els = page.locator("section.slide")
            count = slide_els.count()
            assert count == 7, f"Expected 7 slides, found {count}"
            for i in range(count):
                png_path = out_dir / f"slide_{i + 1:02d}.png"
                slide_els.nth(i).screenshot(path=str(png_path), type="png")
                with Image.open(png_path) as im:
                    w, h = im.size
                assert (w, h) == (SLIDE_W * 2, SLIDE_H * 2), (
                    f"Slide {i + 1} unexpected size {w}x{h}"
                )
                print(f"  Rendered {png_path.relative_to(REPO_ROOT)} ({w}x{h}px)")

            # 2. Render Canva-Editable Multi-Page Vector PDF (1080x1350px per page)
            pdf_path = out_dir / "SAC2026_Instagram_Carousel.pdf"
            page.pdf(
                path=str(pdf_path),
                width=f"{SLIDE_W}px",
                height=f"{SLIDE_H}px",
                margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
                print_background=True,
                prefer_css_page_size=True,
            )
            print(f"  Rendered {pdf_path.relative_to(REPO_ROOT)} ({pdf_path.stat().st_size / 1024:.1f} KB)")
            browser.close()
    finally:
        tmp_path.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render SAC 2026 7-Slide Instagram Carousel")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=DEFAULT_OUT_DIR,
        help="Output directory for PNGs and Canva-editable PDF",
    )
    parser.add_argument(
        "--save-html",
        action="store_true",
        help="Also save the generated HTML document alongside exports",
    )
    args = parser.parse_args()
    render_carousel(args.out_dir, save_html=args.save_html)


if __name__ == "__main__":
    main()
