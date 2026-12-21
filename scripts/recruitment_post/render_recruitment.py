#!/usr/bin/env python3
"""
Supernova Guide — Team Recruitment Instagram Carousel (5 Slides) & Story Renderer
=================================================================================
Builds cohesive dark-cosmos HTML/CSS + inline SVG templates using the canonical
Supernova Guide design system (`#0A0A0C` -> `#0D111E`, `#15161A` cards,
`Bricolage Grotesque`, `Inter`, `Space Mono`, `#35E6FF` cyan, `#FFCF5C` gold,
`#B39CD0` violet, `#FFC1CC` rose, `#2BE38A` green) and renders via headless
Playwright Chromium:

  1. 5× 2x Retina PNG carousel slides (`2160×2700px`, 4:5):
     `exports/recruitment_instagram/slide_01.png` .. `slide_05.png`
  2. 1× Canva-editable multi-page vector PDF (`1080×1350px` per page, real
     selectable text layers):
     `exports/recruitment_instagram/Supernova_Team_Recruitment_Carousel.pdf`
  3. 1× Matching 9:16 Instagram Story PNG (`1080×1920px`) with intentional open
     dark cosmos zone in the lower-middle third for an Instagram Link Sticker:
     `exports/recruitment_instagram/story_announcement.png`
"""

from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from assets import (  # noqa: E402
    cover_planet_constellation_svg,
    load_supernova_logo_data_uri,
    marketing_studio_svg,
    observational_reticle_svg,
    starfield_svg,
    story_bottom_cosmos_svg,
)

DEFAULT_OUT_DIR = REPO_ROOT / "exports" / "recruitment_instagram"

SLIDE_W = 1080
SLIDE_H = 1350
STORY_W = 1080
STORY_H = 1920

GOOGLE_FONTS_LINK = (
    "https://fonts.googleapis.com/css2?"
    "family=Bricolage+Grotesque:wght@600;700;800&"
    "family=Inter:wght@400;500;600;700&"
    "family=Space+Mono:wght@400;700&display=swap"
)


def _progress_dots(active_idx: int, total: int = 5) -> str:
    dots = []
    for i in range(1, total + 1):
        cls = "pdot active" if i == active_idx else "pdot"
        dots.append(f'<span class="{cls}"></span>')
    return '<div class="progress-dots">' + "".join(dots) + "</div>"


def _slide_footer(slide_num: int, logo_uri: str) -> str:
    return f"""
    <footer class="slide-footer">
      <div class="footer-brand">
        <img src="{logo_uri}" alt="Supernova Guide" class="footer-logo"/>
        <span class="footer-brand-text">SUPERNOVA GUIDE <span class="f-sep">·</span> TEAM RECRUITMENT</span>
      </div>
      <div class="footer-right">
        {_progress_dots(slide_num, 5)}
        <span class="slide-counter">0{slide_num} / 05</span>
      </div>
    </footer>
    """


# =============================================================================
# 5 CAROUSEL SLIDES (1080x1350px)
# =============================================================================
def build_slide_1(logo_uri: str) -> str:
    return f"""
    <section class="slide slide-1" data-slide="1">
      <div class="nebula nebula-1"></div>
      {starfield_svg(seed=1011, count=175, width=SLIDE_W, height=SLIDE_H)}

      <div class="slide-inner s1-inner">
        <!-- Top row: badge + official circular logo -->
        <div class="s1-top">
          <div class="top-badge badge-cyan">
            <span class="badge-dot dot-cyan"></span>
            [01/05] · WE'RE EXPANDING THE TEAM
          </div>
          <div class="s1-logo-ring">
            <img src="{logo_uri}" alt="Supernova Guide" class="s1-logo"/>
          </div>
        </div>

        <!-- Hero Headline & Subline -->
        <div class="s1-hero">
          <h1 class="s1-headline">
            Join the<br/>
            <span class="accent-grad-hero">Supernova Guide</span><br/>
            Team
          </h1>
          <p class="s1-subline">
            We're looking for <strong>2 new members</strong> to help build our astronomy community.
          </p>
        </div>

        <!-- Two Role Preview Pills -->
        <div class="s1-roles-row">
          <div class="role-preview-pill pill-violet">
            <span class="rp-dot rp-dot-violet"></span>
            <span class="rp-code">01 ·</span>
            <span class="rp-name">Marketing Team</span>
          </div>
          <div class="role-preview-pill pill-gold">
            <span class="rp-dot rp-dot-gold"></span>
            <span class="rp-code">02 ·</span>
            <span class="rp-name">Observational Team</span>
          </div>
        </div>

        <!-- Application Window Pill -->
        <div class="s1-date-wrap">
          <div class="date-pill">
            <span class="date-dot"></span>
            <span class="date-label">Applications Open:</span>
            <span class="date-val">20 – 31 December</span>
          </div>
        </div>

        <!-- Bottom Ringed Planet & Constellation Motif -->
        <div class="s1-motif-wrap">
          {cover_planet_constellation_svg()}
        </div>

        <!-- Bottom Swipe Cue -->
        <div class="s1-bottom-bar">
          <span class="s1-handle">@supernovaguide · supernovaguide.com</span>
          <div class="s1-swipe-cue">
            <span>Swipe for roles &amp; timeline →</span>
          </div>
        </div>
      </div>
    </section>
    """


def build_slide_2(logo_uri: str) -> str:
    return f"""
    <section class="slide slide-2" data-slide="2">
      <div class="nebula nebula-2"></div>
      {starfield_svg(seed=2022, count=155, width=SLIDE_W, height=SLIDE_H)}

      <div class="slide-inner s-role-inner">
        <header class="slide-header">
          <div class="header-top-row">
            <div class="top-badge badge-violet">
              <span class="badge-dot dot-violet"></span>
              [02/05] · ROLE 01
            </div>
            <span class="meta-kicker">CREATIVE &amp; GROWTH</span>
          </div>
          <h2 class="slide-h2">Marketing <span class="accent-violet">Team</span></h2>
          <p class="slide-lead">
            Help shape how students discover astronomy, competitions, and daily problems across our channels.
          </p>
        </header>

        <!-- Main Elevated Dark-Glass Card -->
        <div class="glass-card role-card role-card-violet">
          <div class="card-kicker kicker-violet">WHAT WE'RE LOOKING FOR</div>
          <ul class="role-bullets">
            <li class="role-bullet">
              <span class="b-index b-idx-violet">01</span>
              <p class="b-text">
                Experienced with <strong>Canva</strong> and <strong>video creation tools</strong>
              </p>
            </li>
            <li class="role-bullet">
              <span class="b-index b-idx-violet">02</span>
              <p class="b-text">
                Helping grow &amp; promote our community on <strong>Instagram, YouTube, TikTok</strong>, and beyond
              </p>
            </li>
            <li class="role-bullet">
              <span class="b-index b-idx-violet">03</span>
              <p class="b-text">
                Turning real astronomy, competitions, and daily problems into <strong>posts people actually want to watch</strong>
              </p>
            </li>
          </ul>
          <div class="chip-row">
            <span class="soft-chip chip-violet">Canva</span>
            <span class="soft-chip chip-cyan">Short-Form Video</span>
            <span class="soft-chip">Instagram</span>
            <span class="soft-chip">YouTube</span>
            <span class="soft-chip">TikTok</span>
          </div>
        </div>

        <!-- Minimalist Studio SVG Accent -->
        <div class="visual-box">
          {marketing_studio_svg()}
        </div>
      </div>

      {_slide_footer(2, logo_uri)}
    </section>
    """


def build_slide_3(logo_uri: str) -> str:
    return f"""
    <section class="slide slide-3" data-slide="3">
      <div class="nebula nebula-3"></div>
      {starfield_svg(seed=3033, count=165, width=SLIDE_W, height=SLIDE_H)}

      <div class="slide-inner s-role-inner">
        <header class="slide-header">
          <div class="header-top-row">
            <div class="top-badge badge-gold">
              <span class="badge-dot dot-gold"></span>
              [03/05] · ROLE 02
            </div>
            <span class="meta-kicker">NIGHT SKY &amp; IOAA</span>
          </div>
          <h2 class="slide-h2">Observational <span class="accent-gold">Team</span></h2>
          <p class="slide-lead">
            Bring real stargazing, star charts, and astrophotography directly to everyone on supernovaguide.com.
          </p>
        </header>

        <!-- Main Elevated Dark-Glass Card -->
        <div class="glass-card role-card role-card-gold">
          <div class="card-kicker kicker-gold">WHAT WE'RE LOOKING FOR</div>
          <ul class="role-bullets">
            <li class="role-bullet">
              <span class="b-index b-idx-gold">01</span>
              <p class="b-text">
                Experienced in <strong>astrophotography</strong> and the <strong>observational part of IOAA</strong>
              </p>
            </li>
            <li class="role-bullet">
              <span class="b-index b-idx-gold">02</span>
              <p class="b-text">
                Help launch <strong class="mono-inline">MOTD — Map of the Day</strong>
              </p>
            </li>
            <li class="role-bullet">
              <span class="b-index b-idx-gold">03</span>
              <p class="b-text">
                Build &amp; manage a <strong>new night-sky section</strong> on <span class="url-inline">supernovaguide.com</span> for everyone who loves watching the sky at night
              </p>
            </li>
          </ul>
          <div class="chip-row">
            <span class="soft-chip chip-gold">Astrophotography</span>
            <span class="soft-chip chip-cyan">IOAA Observational</span>
            <span class="soft-chip">MOTD</span>
            <span class="soft-chip">Night-Sky Hub</span>
          </div>
        </div>

        <!-- Minimalist Observatory Reticle & Equatorial Star Chart SVG Accent -->
        <div class="visual-box">
          {observational_reticle_svg()}
        </div>
      </div>

      {_slide_footer(3, logo_uri)}
    </section>
    """


def build_slide_4(logo_uri: str) -> str:
    return f"""
    <section class="slide slide-4" data-slide="4">
      <div class="nebula nebula-4"></div>
      {starfield_svg(seed=4044, count=155, width=SLIDE_W, height=SLIDE_H)}

      <div class="slide-inner s4-inner">
        <header class="slide-header s4-header">
          <div class="header-top-row">
            <div class="top-badge badge-cyan">
              <span class="badge-dot dot-cyan"></span>
              [04/05] · HOW SELECTION WORKS
            </div>
            <span class="meta-kicker">DEC 2026 — JAN 2027</span>
          </div>
          <h2 class="slide-h2">Two Simple <span class="accent-cyan">Phases.</span></h2>
          <p class="slide-lead">
            Straightforward, respectful of your time, and open to astronomy students worldwide.
          </p>
        </header>

        <!-- Vertical Two-Step Flow: Rail connects Node 01 -> Bridge -> Node 02 cleanly -->
        <div class="timeline-flow">
          <!-- Phase 1 -->
          <div class="phase-row">
            <div class="node-col">
              <div class="phase-node node-cyan">01</div>
              <div class="rail-seg rail-seg-1"></div>
            </div>
            <div class="glass-card phase-card phase-card-cyan">
              <div class="phase-top">
                <span class="phase-kicker pk-cyan">PHASE 1 · WRITTEN APPLICATION</span>
                <span class="phase-date-pill pd-cyan">20 – 31 December</span>
              </div>
              <h3 class="phase-title">Application Form</h3>
              <p class="phase-desc">
                Tell us who you are, why you want to join, and share previous work or experience related to your chosen role.
              </p>
              <div class="phase-meta">
                <span>Role-specific questions</span>
                <span class="pm-sep">·</span>
                <span>Portfolio or work links</span>
                <span class="pm-sep">·</span>
                <span>Editable until Dec 31</span>
              </div>
            </div>
          </div>

          <!-- Midpoint Transition Note -->
          <div class="timeline-bridge">
            <div class="bridge-rail-col">
              <div class="bridge-line"></div>
              <span class="bridge-dot"></span>
              <div class="bridge-line"></div>
            </div>
            <span class="bridge-text">Shortlisted applicants invited to a quick chat</span>
          </div>

          <!-- Phase 2 (rail terminates cleanly at the top edge of Node 02) -->
          <div class="phase-row">
            <div class="node-col">
              <div class="rail-seg-top"></div>
              <div class="phase-node node-gold">02</div>
            </div>
            <div class="glass-card phase-card phase-card-gold">
              <div class="phase-top">
                <span class="phase-kicker pk-gold">PHASE 2 · SHORTLISTED APPLICANTS</span>
                <span class="phase-date-pill pd-gold">5 – 9 January</span>
              </div>
              <h3 class="phase-title">10-Minute Interview</h3>
              <p class="phase-desc">
                Offered to the most serious applications — a short, relaxed 10-minute chat to check team chemistry and get to know you better.
              </p>
              <div class="phase-meta">
                <span>Discord or Google Meet</span>
                <span class="pm-sep">·</span>
                <span>Flexible time zones</span>
                <span class="pm-sep">·</span>
                <span>No formal exam</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Quiet Timeline Summary Strip -->
        <div class="s4-note-bar">
          <span class="note-star">✦</span>
          <span>You can apply for <strong>Marketing</strong>, <strong>Observational</strong>, or <strong>both roles</strong> in the same form.</span>
        </div>
      </div>

      {_slide_footer(4, logo_uri)}
    </section>
    """


def build_slide_5(logo_uri: str) -> str:
    return f"""
    <section class="slide slide-5" data-slide="5">
      <div class="nebula nebula-5"></div>
      {starfield_svg(seed=5055, count=170, width=SLIDE_W, height=SLIDE_H)}

      <div class="slide-inner s5-inner">
        <header class="slide-header s5-header">
          <div class="header-top-row">
            <div class="top-badge badge-cyan">
              <span class="badge-dot dot-cyan"></span>
              [05/05] · GET INVOLVED
            </div>
            <span class="meta-kicker">LINKS IN BIO</span>
          </div>
          <h2 class="slide-h2 s5-h2">Ready to <span class="accent-cyan">Apply?</span></h2>
          <p class="slide-lead">
            Whether you'd like to join the team or drop an idea for our community, both links are live now.
          </p>
        </header>

        <!-- Split Focus Cards -->
        <div class="s5-cards">
          <!-- Primary Card: Team Application Form (#35E6FF border) -->
          <div class="glass-card cta-card cta-primary">
            <div class="cta-top-row">
              <span class="cta-tag tag-cyan">OPEN 20 – 31 DEC</span>
              <span class="cta-subtag">2 NEW TEAM MEMBERS</span>
            </div>
            <h3 class="cta-title">Team Application Form</h3>
            <p class="cta-desc">
              Apply for the <strong>Marketing Team</strong>, <strong>Observational Team</strong>, or both. Shortlisted 10-minute interviews run <strong>5 – 9 January</strong>.
            </p>
            <div class="cta-link-bar">
              <div class="cta-link-left">
                <span class="cta-link-label">LINK IN BIO</span>
                <span class="cta-link-url">supernovaguide.com</span>
              </div>
              <span class="cta-arrow">→</span>
            </div>
          </div>

          <!-- Secondary Card: Anonymous Suggestions Form (#2BE38A border) -->
          <div class="glass-card cta-card cta-secondary">
            <div class="cta-top-row">
              <span class="cta-tag tag-green">100% ANONYMOUS · NO LOGIN</span>
              <span class="cta-subtag tag-muted">COMMUNITY BOX</span>
            </div>
            <h3 class="cta-title cta-title-secondary">Not applying right now?</h3>
            <p class="cta-desc">
              We also opened an <strong>Anonymous Suggestions Form</strong> so anyone can submit ideas for our site and astronomy outreach.
            </p>
            <div class="cta-topics">
              <span>Website tools</span>
              <span class="pm-sep">·</span>
              <span>MOTD &amp; Night Sky</span>
              <span class="pm-sep">·</span>
              <span>POTD / POTW</span>
              <span class="pm-sep">·</span>
              <span>Competitions</span>
            </div>
          </div>
        </div>

        <!-- Quiet Closing Line balanced cleanly above footer -->
        <div class="s5-closing-wrap">
          <div class="s5-closing-pill">
            <span class="closing-star">✦</span>
            <span class="closing-text">Clear skies :) <span class="f-sep">·</span> <span class="closing-handle">@supernovaguide</span></span>
            <span class="closing-star">✦</span>
          </div>
        </div>
      </div>

      {_slide_footer(5, logo_uri)}
    </section>
    """


def build_carousel_html(logo_uri: str) -> str:
    slides_html = "\n".join(
        [
            build_slide_1(logo_uri),
            build_slide_2(logo_uri),
            build_slide_3(logo_uri),
            build_slide_4(logo_uri),
            build_slide_5(logo_uri),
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
      background: #0A0A0C;
      color: #EDEDED;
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
      background: radial-gradient(circle at 50% 14%, #0D111E 0%, #0A0A0C 62%, #07080B 100%);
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
        radial-gradient(ellipse 640px 440px at 82% 16%, rgba(53, 230, 255, 0.13) 0%, transparent 72%),
        radial-gradient(ellipse 620px 460px at 18% 68%, rgba(179, 156, 208, 0.12) 0%, transparent 72%),
        radial-gradient(ellipse 520px 320px at 70% 82%, rgba(53, 230, 255, 0.08) 0%, transparent 70%);
    }}
    .nebula-2 {{
      background:
        radial-gradient(ellipse 680px 420px at 78% 16%, rgba(179, 156, 208, 0.14) 0%, transparent 72%),
        radial-gradient(ellipse 600px 400px at 20% 82%, rgba(53, 230, 255, 0.10) 0%, transparent 72%);
    }}
    .nebula-3 {{
      background:
        radial-gradient(ellipse 680px 420px at 78% 16%, rgba(255, 207, 92, 0.12) 0%, transparent 72%),
        radial-gradient(ellipse 600px 420px at 20% 80%, rgba(53, 230, 255, 0.10) 0%, transparent 72%);
    }}
    .nebula-4 {{
      background:
        radial-gradient(ellipse 640px 420px at 20% 18%, rgba(53, 230, 255, 0.12) 0%, transparent 72%),
        radial-gradient(ellipse 600px 420px at 82% 76%, rgba(179, 156, 208, 0.11) 0%, transparent 72%);
    }}
    .nebula-5 {{
      background:
        radial-gradient(ellipse 660px 420px at 78% 20%, rgba(53, 230, 255, 0.12) 0%, transparent 72%),
        radial-gradient(ellipse 640px 420px at 22% 78%, rgba(43, 227, 138, 0.09) 0%, transparent 72%);
    }}

    .slide-inner {{
      position: relative;
      z-index: 3;
      width: 100%;
      height: 100%;
      padding: 56px 64px 104px;
      display: flex;
      flex-direction: column;
    }}

    /* --- TOP BADGES & HEADERS --- */
    .top-badge {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-family: 'Space Mono', monospace;
      font-size: 14.5px;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      padding: 9px 18px;
      border-radius: 999px;
      background: rgba(21, 22, 26, 0.88);
    }}
    .badge-cyan {{
      border: 1px solid rgba(53, 230, 255, 0.34);
      color: #6CEEFF;
    }}
    .badge-violet {{
      border: 1px solid rgba(179, 156, 208, 0.40);
      color: #D2C1EB;
    }}
    .badge-gold {{
      border: 1px solid rgba(255, 207, 92, 0.38);
      color: #FFD97D;
    }}

    .badge-dot {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      flex-shrink: 0;
    }}
    .dot-cyan {{ background: #35E6FF; box-shadow: 0 0 10px rgba(53, 230, 255, 0.8); }}
    .dot-violet {{ background: #B39CD0; box-shadow: 0 0 10px rgba(179, 156, 208, 0.8); }}
    .dot-gold {{ background: #FFCF5C; box-shadow: 0 0 10px rgba(255, 207, 92, 0.8); }}

    .header-top-row {{
      width: 100%;
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 24px;
    }}
    .meta-kicker {{
      font-family: 'Space Mono', monospace;
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: #8A94A6;
    }}

    .slide-header {{
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      margin-bottom: 28px;
    }}
    .slide-h2 {{
      font-family: 'Bricolage Grotesque', -apple-system, sans-serif;
      font-size: 68px;
      font-weight: 800;
      line-height: 1.05;
      letter-spacing: -0.02em;
      word-spacing: 0.04em;
      color: #FFFFFF;
      margin-bottom: 14px;
    }}
    .slide-lead {{
      font-size: 21.5px;
      font-weight: 400;
      line-height: 1.48;
      color: #A8B3C7;
      max-width: 840px;
    }}

    .accent-cyan {{ color: #35E6FF; }}
    .accent-violet {{ color: #B39CD0; }}
    .accent-gold {{ color: #FFCF5C; }}
    .accent-green {{ color: #2BE38A; }}

    .accent-grad-hero {{
      background: linear-gradient(96deg, #35E6FF 0%, #B39CD0 58%, #FFC1CC 100%);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      color: #35E6FF;
    }}

    /* --- GLASS CARDS --- */
    .glass-card {{
      background: rgba(21, 22, 26, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.10);
      border-radius: 22px;
      box-shadow: 0 18px 44px rgba(0, 0, 0, 0.44);
    }}

    /* --- SLIDE 1 COVER --- */
    .s1-inner {{
      padding: 56px 64px 46px;
    }}
    .s1-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 42px;
    }}
    .s1-logo-ring {{
      width: 114px;
      height: 114px;
      border-radius: 50%;
      padding: 5px;
      background: rgba(21, 22, 26, 0.92);
      border: 1.5px solid rgba(53, 230, 255, 0.30);
      box-shadow: 0 0 28px rgba(53, 230, 255, 0.14);
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .s1-logo {{
      width: 100%;
      height: 100%;
      border-radius: 50%;
      object-fit: cover;
      display: block;
    }}

    .s1-hero {{
      margin-bottom: 34px;
    }}
    .s1-headline {{
      font-family: 'Bricolage Grotesque', -apple-system, sans-serif;
      font-size: 86px;
      font-weight: 800;
      line-height: 1.03;
      letter-spacing: -0.022em;
      word-spacing: 0.04em;
      color: #FFFFFF;
      margin-bottom: 22px;
    }}
    .s1-subline {{
      font-size: 25.5px;
      font-weight: 400;
      line-height: 1.44;
      color: #B4BFD4;
      max-width: 720px;
    }}
    .s1-subline strong {{
      color: #FFFFFF;
      font-weight: 600;
    }}

    .s1-roles-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 16px;
      margin-bottom: 22px;
    }}
    .role-preview-pill {{
      display: inline-flex;
      align-items: center;
      gap: 11px;
      padding: 16px 26px;
      border-radius: 16px;
      background: rgba(21, 22, 26, 0.92);
      font-size: 21.5px;
      font-weight: 600;
      color: #FFFFFF;
    }}
    .pill-violet {{
      border: 1.5px solid rgba(179, 156, 208, 0.45);
    }}
    .pill-gold {{
      border: 1.5px solid rgba(255, 207, 92, 0.45);
    }}
    .rp-dot {{
      width: 10px;
      height: 10px;
      border-radius: 50%;
    }}
    .rp-dot-violet {{ background: #B39CD0; }}
    .rp-dot-gold {{ background: #FFCF5C; }}
    .rp-code {{
      font-family: 'Space Mono', monospace;
      font-size: 16px;
      font-weight: 700;
    }}
    .pill-violet .rp-code {{ color: #B39CD0; }}
    .pill-gold .rp-code {{ color: #FFCF5C; }}

    .s1-date-wrap {{
      margin-bottom: 8px;
    }}
    .date-pill {{
      display: inline-flex;
      align-items: center;
      gap: 12px;
      padding: 14px 24px;
      border-radius: 999px;
      background: rgba(53, 230, 255, 0.09);
      border: 1.5px solid rgba(53, 230, 255, 0.36);
      font-family: 'Space Mono', monospace;
      font-size: 17.5px;
    }}
    .date-dot {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #35E6FF;
    }}
    .date-label {{
      color: #A8B8CE;
      font-weight: 400;
    }}
    .date-val {{
      color: #FFFFFF;
      font-weight: 700;
    }}

    .s1-motif-wrap {{
      margin-top: auto;
      margin-bottom: 10px;
      display: flex;
      justify-content: center;
    }}
    .s1-motif-svg {{
      display: block;
      width: 100%;
      height: auto;
    }}

    .s1-bottom-bar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-top: 1px solid rgba(255, 255, 255, 0.09);
      padding-top: 20px;
    }}
    .s1-handle {{
      font-family: 'Space Mono', monospace;
      font-size: 15px;
      color: #8A94A6;
    }}
    .s1-swipe-cue {{
      font-family: 'Space Mono', monospace;
      font-size: 16px;
      font-weight: 700;
      color: #35E6FF;
      letter-spacing: 0.02em;
    }}

    /* --- SLIDES 2 & 3 ROLE DETAIL --- */
    .s-role-inner {{
      justify-content: flex-start;
    }}
    .role-card {{
      padding: 38px 40px 34px;
      margin-bottom: 28px;
      position: relative;
    }}
    .role-card-violet {{
      border-color: rgba(179, 156, 208, 0.28);
      border-top: 3px solid #B39CD0;
    }}
    .role-card-gold {{
      border-color: rgba(255, 207, 92, 0.28);
      border-top: 3px solid #FFCF5C;
    }}

    .card-kicker {{
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.12em;
      margin-bottom: 26px;
    }}
    .kicker-violet {{ color: #B39CD0; }}
    .kicker-gold {{ color: #FFCF5C; }}

    .role-bullets {{
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 26px;
      margin-bottom: 30px;
    }}
    .role-bullet {{
      display: flex;
      align-items: flex-start;
      gap: 18px;
    }}
    .b-index {{
      font-family: 'Space Mono', monospace;
      font-size: 14.5px;
      font-weight: 700;
      width: 40px;
      height: 40px;
      border-radius: 11px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      margin-top: 2px;
    }}
    .b-idx-violet {{
      background: rgba(179, 156, 208, 0.14);
      border: 1px solid rgba(179, 156, 208, 0.36);
      color: #DFD2F2;
    }}
    .b-idx-gold {{
      background: rgba(255, 207, 92, 0.13);
      border: 1px solid rgba(255, 207, 92, 0.36);
      color: #FFE08A;
    }}

    .b-text {{
      font-size: 24px;
      font-weight: 400;
      line-height: 1.48;
      color: #D8E0EE;
    }}
    .b-text strong {{
      color: #FFFFFF;
      font-weight: 600;
    }}
    .mono-inline {{
      font-family: 'Space Mono', monospace;
      font-size: 21.5px;
      color: #FFCF5C !important;
      font-weight: 700 !important;
    }}
    .url-inline {{
      font-family: 'Space Mono', monospace;
      font-size: 21px;
      color: #35E6FF;
      font-weight: 700;
    }}

    .chip-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 11px;
      padding-top: 24px;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
    }}
    .soft-chip {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      font-weight: 700;
      color: #9BA7BE;
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.10);
      padding: 8px 15px;
      border-radius: 999px;
    }}
    .chip-violet {{
      color: #DFD2F2;
      background: rgba(179, 156, 208, 0.12);
      border-color: rgba(179, 156, 208, 0.32);
    }}
    .chip-gold {{
      color: #FFE08A;
      background: rgba(255, 207, 92, 0.11);
      border-color: rgba(255, 207, 92, 0.32);
    }}
    .chip-cyan {{
      color: #79F0FF;
      background: rgba(53, 230, 255, 0.10);
      border-color: rgba(53, 230, 255, 0.30);
    }}

    .visual-box {{
      margin-top: auto;
      width: 100%;
    }}
    .s2-visual-svg, .s3-visual-svg {{
      display: block;
      width: 100%;
      height: auto;
    }}

    /* --- SLIDE 4 TIMELINE --- */
    .s4-header {{
      margin-bottom: 34px;
    }}
    .timeline-flow {{
      display: flex;
      flex-direction: column;
      gap: 0;
      margin-bottom: 24px;
    }}
    .phase-row {{
      display: flex;
      align-items: stretch;
      gap: 26px;
    }}
    .node-col {{
      width: 64px;
      display: flex;
      flex-direction: column;
      align-items: center;
      flex-shrink: 0;
    }}
    .phase-node {{
      width: 64px;
      height: 64px;
      border-radius: 50%;
      font-family: 'Space Mono', monospace;
      font-size: 20px;
      font-weight: 700;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      background: #0D111E;
    }}
    .node-cyan {{
      margin-top: 26px;
      border: 2px solid #35E6FF;
      color: #35E6FF;
      box-shadow: 0 0 20px rgba(53, 230, 255, 0.22);
    }}
    .node-gold {{
      border: 2px solid #FFCF5C;
      color: #FFCF5C;
      box-shadow: 0 0 20px rgba(255, 207, 92, 0.20);
    }}
    .rail-seg-1 {{
      flex: 1;
      width: 2px;
      background: linear-gradient(180deg, #35E6FF 0%, rgba(53, 230, 255, 0.65) 100%);
    }}
    .rail-seg-top {{
      height: 26px;
      width: 2px;
      background: linear-gradient(180deg, rgba(53, 230, 255, 0.55) 0%, #FFCF5C 100%);
    }}

    .phase-card {{
      flex: 1;
      padding: 36px 36px 32px;
    }}
    .phase-card-cyan {{
      border-color: rgba(53, 230, 255, 0.30);
    }}
    .phase-card-gold {{
      border-color: rgba(255, 207, 92, 0.28);
    }}

    .phase-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 16px;
    }}
    .phase-kicker {{
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.1em;
    }}
    .pk-cyan {{ color: #35E6FF; }}
    .pk-gold {{ color: #FFCF5C; }}

    .phase-date-pill {{
      font-family: 'Space Mono', monospace;
      font-size: 15.5px;
      font-weight: 700;
      padding: 8px 18px;
      border-radius: 999px;
      white-space: nowrap;
    }}
    .pd-cyan {{
      background: rgba(53, 230, 255, 0.12);
      border: 1px solid rgba(53, 230, 255, 0.42);
      color: #82F1FF;
    }}
    .pd-gold {{
      background: rgba(255, 207, 92, 0.13);
      border: 1px solid rgba(255, 207, 92, 0.42);
      color: #FFE192;
    }}

    .phase-title {{
      font-family: 'Bricolage Grotesque', -apple-system, sans-serif;
      font-size: 40px;
      font-weight: 700;
      color: #FFFFFF;
      letter-spacing: -0.018em;
      word-spacing: 0.04em;
      margin-bottom: 14px;
    }}
    .phase-desc {{
      font-size: 22px;
      line-height: 1.5;
      color: #C8D2E3;
      margin-bottom: 24px;
    }}
    .phase-meta {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 10px;
      padding-top: 18px;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      color: #8A94A6;
    }}
    .pm-sep {{
      color: rgba(255, 255, 255, 0.25);
    }}

    .timeline-bridge {{
      display: flex;
      align-items: center;
      gap: 26px;
    }}
    .bridge-rail-col {{
      width: 64px;
      height: 76px;
      display: flex;
      flex-direction: column;
      align-items: center;
      flex-shrink: 0;
    }}
    .bridge-line {{
      flex: 1;
      width: 2px;
      background: rgba(53, 230, 255, 0.62);
    }}
    .bridge-dot {{
      width: 14px;
      height: 14px;
      border-radius: 50%;
      background: #0D111E;
      border: 2px solid #35E6FF;
      flex-shrink: 0;
    }}
    .bridge-text {{
      font-family: 'Space Mono', monospace;
      font-size: 14.5px;
      color: #79EFFF;
      background: rgba(53, 230, 255, 0.08);
      border: 1px solid rgba(53, 230, 255, 0.24);
      padding: 9px 18px;
      border-radius: 999px;
    }}

    .s4-note-bar {{
      margin-top: auto;
      display: flex;
      align-items: center;
      gap: 14px;
      padding: 20px 26px;
      border-radius: 16px;
      background: rgba(21, 22, 26, 0.84);
      border: 1px solid rgba(255, 255, 255, 0.09);
      font-size: 19px;
      color: #B4BFD4;
    }}
    .s4-note-bar strong {{
      color: #FFFFFF;
      font-weight: 600;
    }}
    .note-star {{
      color: #35E6FF;
      font-size: 18px;
      flex-shrink: 0;
    }}

    /* --- SLIDE 5 APPLY + ANONYMOUS SUGGESTIONS --- */
    .s5-header {{
      margin-bottom: 32px;
    }}
    .s5-h2 {{
      font-size: 74px;
    }}
    .s5-cards {{
      display: flex;
      flex-direction: column;
      gap: 28px;
    }}
    .cta-card {{
      padding: 38px 40px 36px;
    }}
    .cta-primary {{
      border: 1.8px solid rgba(53, 230, 255, 0.56);
      background: linear-gradient(155deg, rgba(22, 28, 40, 0.94) 0%, rgba(18, 20, 26, 0.92) 100%);
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.50), 0 0 36px rgba(53, 230, 255, 0.08);
    }}
    .cta-secondary {{
      border: 1.6px solid rgba(43, 227, 138, 0.48);
      background: linear-gradient(155deg, rgba(18, 28, 26, 0.90) 0%, rgba(18, 20, 25, 0.90) 100%);
    }}

    .cta-top-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 18px;
    }}
    .cta-tag {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.08em;
      padding: 7px 15px;
      border-radius: 999px;
    }}
    .tag-cyan {{
      background: rgba(53, 230, 255, 0.14);
      border: 1px solid rgba(53, 230, 255, 0.44);
      color: #6CEEFF;
    }}
    .tag-green {{
      background: rgba(43, 227, 138, 0.13);
      border: 1px solid rgba(43, 227, 138, 0.42);
      color: #5CF2AA;
    }}
    .cta-subtag {{
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.10em;
      color: #8A94A6;
    }}

    .cta-title {{
      font-family: 'Bricolage Grotesque', -apple-system, sans-serif;
      font-size: 44px;
      font-weight: 800;
      color: #FFFFFF;
      letter-spacing: -0.018em;
      word-spacing: 0.04em;
      margin-bottom: 14px;
    }}
    .cta-title-secondary {{
      font-size: 38px;
    }}
    .cta-desc {{
      font-size: 22px;
      line-height: 1.5;
      color: #C7D1E2;
      margin-bottom: 26px;
    }}
    .cta-desc strong {{
      color: #FFFFFF;
      font-weight: 600;
    }}

    .cta-link-bar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 20px 26px;
      border-radius: 16px;
      background: rgba(10, 12, 18, 0.88);
      border: 1px solid rgba(53, 230, 255, 0.36);
    }}
    .cta-link-left {{
      display: flex;
      align-items: center;
      gap: 16px;
    }}
    .cta-link-label {{
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.1em;
      color: #8A94A6;
      padding: 6px 12px;
      border-radius: 8px;
      background: rgba(255, 255, 255, 0.05);
    }}
    .cta-link-url {{
      font-family: 'Space Mono', monospace;
      font-size: 25px;
      font-weight: 700;
      color: #35E6FF;
    }}
    .cta-arrow {{
      font-family: 'Space Mono', monospace;
      font-size: 26px;
      font-weight: 700;
      color: #35E6FF;
    }}

    .cta-topics {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 11px;
      padding-top: 20px;
      border-top: 1px solid rgba(43, 227, 138, 0.18);
      font-family: 'Space Mono', monospace;
      font-size: 14.5px;
      color: #9EEAC4;
    }}

    .s5-closing-wrap {{
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .s5-closing-pill {{
      display: inline-flex;
      align-items: center;
      gap: 16px;
      padding: 14px 28px;
      border-radius: 999px;
      background: rgba(21, 22, 26, 0.78);
      border: 1px solid rgba(255, 255, 255, 0.09);
    }}
    .closing-star {{
      color: #FFCF5C;
      font-size: 16px;
    }}
    .closing-text {{
      font-family: 'Space Mono', monospace;
      font-size: 18px;
      font-weight: 700;
      color: #D8E0EE;
    }}
    .closing-handle {{
      color: #35E6FF;
    }}

    /* --- INTERIOR SLIDE FOOTER --- */
    .slide-footer {{
      position: absolute;
      left: 64px;
      right: 64px;
      bottom: 32px;
      height: 50px;
      z-index: 5;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-top: 1px solid rgba(255, 255, 255, 0.09);
      padding-top: 14px;
    }}
    .footer-brand {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}
    .footer-logo {{
      width: 32px;
      height: 32px;
      border-radius: 50%;
      object-fit: cover;
      border: 1px solid rgba(255, 255, 255, 0.16);
    }}
    .footer-brand-text {{
      font-family: 'Space Mono', monospace;
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 0.09em;
      color: #8A94A6;
    }}
    .f-sep {{
      color: rgba(255, 255, 255, 0.25);
      margin: 0 5px;
    }}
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
      width: 7px;
      height: 7px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.20);
    }}
    .pdot.active {{
      width: 22px;
      background: #35E6FF;
    }}
    .slide-counter {{
      font-family: 'Space Mono', monospace;
      font-size: 13.5px;
      font-weight: 700;
      color: #B4BFD4;
    }}

    /* --- CANVA-EDITABLE VECTOR PDF PRINT CLEANUP --- */
    @media print {{
      .accent-grad-hero {{
        background: none !important;
        -webkit-background-clip: border-box !important;
        background-clip: border-box !important;
        -webkit-text-fill-color: currentColor !important;
        color: #35E6FF !important;
      }}
    }}
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>Supernova Guide — Team Recruitment (Instagram Carousel)</title>
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link href="{GOOGLE_FONTS_LINK}" rel="stylesheet"/>
  <style>{css}</style>
</head>
<body>
{slides_html}
</body>
</html>
"""


# =============================================================================
# MATCHING 9:16 INSTAGRAM STORY (1080x1920px)
# =============================================================================
def build_story_html(logo_uri: str) -> str:
    css = f"""
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}
    html, body {{
      margin: 0;
      padding: 0;
      background: #0A0A0C;
      color: #EDEDED;
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      -webkit-font-smoothing: antialiased;
      text-rendering: geometricPrecision;
    }}
    .story {{
      position: relative;
      width: {STORY_W}px;
      height: {STORY_H}px;
      overflow: hidden;
      background: radial-gradient(circle at 50% 18%, #0D111E 0%, #0A0A0C 60%, #07080B 100%);
    }}
    .bg-stars {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: 1;
      pointer-events: none;
    }}
    .story-nebula {{
      position: absolute;
      inset: 0;
      z-index: 0;
      pointer-events: none;
      background:
        radial-gradient(ellipse 720px 500px at 80% 16%, rgba(53, 230, 255, 0.14) 0%, transparent 72%),
        radial-gradient(ellipse 680px 460px at 18% 42%, rgba(179, 156, 208, 0.12) 0%, transparent 72%),
        radial-gradient(ellipse 640px 380px at 50% 88%, rgba(53, 230, 255, 0.08) 0%, transparent 72%);
    }}
    .story-horizon-wrap {{
      position: absolute;
      left: 0;
      right: 0;
      bottom: 0;
      z-index: 2;
      pointer-events: none;
    }}
    .story-horizon-svg {{
      display: block;
      width: 100%;
      height: auto;
    }}

    .story-inner {{
      position: relative;
      z-index: 3;
      width: 100%;
      height: 100%;
      padding: 192px 72px 175px;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
    }}

    .st-brand-pill {{
      display: inline-flex;
      align-items: center;
      gap: 14px;
      padding: 10px 24px 10px 12px;
      border-radius: 999px;
      background: rgba(21, 22, 26, 0.90);
      border: 1px solid rgba(53, 230, 255, 0.30);
      margin-bottom: 34px;
    }}
    .st-logo {{
      width: 44px;
      height: 44px;
      border-radius: 50%;
      object-fit: cover;
    }}
    .st-brand-name {{
      font-family: 'Space Mono', monospace;
      font-size: 16px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: #FFFFFF;
    }}

    .st-kicker {{
      font-family: 'Space Mono', monospace;
      font-size: 15px;
      font-weight: 700;
      letter-spacing: 0.14em;
      color: #35E6FF;
      text-transform: uppercase;
      margin-bottom: 18px;
    }}

    .st-headline {{
      font-family: 'Bricolage Grotesque', -apple-system, sans-serif;
      font-size: 80px;
      font-weight: 800;
      line-height: 1.04;
      letter-spacing: -0.022em;
      word-spacing: 0.04em;
      color: #FFFFFF;
      margin-bottom: 22px;
    }}
    .st-grad {{
      background: linear-gradient(96deg, #35E6FF 0%, #B39CD0 58%, #FFC1CC 100%);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      color: #35E6FF;
    }}
    .st-sub {{
      font-size: 25px;
      line-height: 1.46;
      color: #B4BFD4;
      max-width: 740px;
      margin-bottom: 44px;
    }}

    .st-roles {{
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 20px;
      margin-bottom: 36px;
      text-align: left;
    }}
    .st-role-card {{
      position: relative;
      overflow: hidden;
      background: rgba(21, 22, 26, 0.90);
      border-radius: 20px;
      padding: 26px 32px 26px 36px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }}
    .st-role-card::before {{
      content: '';
      position: absolute;
      left: 0;
      top: 0;
      bottom: 0;
      width: 5px;
    }}
    .st-role-violet {{
      border: 1.5px solid rgba(179, 156, 208, 0.40);
    }}
    .st-role-violet::before {{
      background: #B39CD0;
    }}
    .st-role-gold {{
      border: 1.5px solid rgba(255, 207, 92, 0.40);
    }}
    .st-role-gold::before {{
      background: #FFCF5C;
    }}
    .st-role-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .st-role-title {{
      font-family: 'Bricolage Grotesque', -apple-system, sans-serif;
      font-size: 33px;
      font-weight: 700;
      color: #FFFFFF;
    }}
    .st-role-num {{
      font-family: 'Space Mono', monospace;
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.1em;
    }}
    .num-violet {{ color: #B39CD0; }}
    .num-gold {{ color: #FFCF5C; }}
    .st-role-desc {{
      font-size: 20.5px;
      line-height: 1.44;
      color: #B9C4D8;
    }}

    .st-dates-pill {{
      display: inline-flex;
      align-items: center;
      gap: 14px;
      padding: 15px 30px;
      border-radius: 999px;
      background: rgba(53, 230, 255, 0.09);
      border: 1.5px solid rgba(53, 230, 255, 0.36);
      font-family: 'Space Mono', monospace;
      font-size: 18.5px;
      font-weight: 700;
      color: #FFFFFF;
      margin-bottom: 28px;
    }}
    .st-date-sep {{
      color: #35E6FF;
    }}

    /* Intentional open dark-cosmos space in lower-middle third for native IG Link Sticker */
    .st-sticker-space {{
      flex: 1;
      width: 100%;
      min-height: 300px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: flex-start;
      padding-top: 44px;
    }}
    .st-sticker-cue {{
      font-family: 'Space Mono', monospace;
      font-size: 14.5px;
      font-weight: 700;
      letter-spacing: 0.14em;
      color: rgba(138, 148, 166, 0.85);
      text-transform: uppercase;
    }}

    .st-footer {{
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 12px;
    }}
    .st-anon-note {{
      font-size: 18.5px;
      color: #9EEAC4;
      background: rgba(43, 227, 138, 0.08);
      border: 1px solid rgba(43, 227, 138, 0.30);
      padding: 10px 22px;
      border-radius: 999px;
    }}
    .st-handle {{
      font-family: 'Space Mono', monospace;
      font-size: 17px;
      font-weight: 700;
      color: #8A94A6;
      letter-spacing: 0.04em;
      margin-top: 6px;
    }}
    .st-handle span {{
      color: #35E6FF;
    }}
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>Supernova Guide — Team Recruitment Story (9:16)</title>
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link href="{GOOGLE_FONTS_LINK}" rel="stylesheet"/>
  <style>{css}</style>
</head>
<body>
  <section class="story">
    <div class="story-nebula"></div>
    {starfield_svg(seed=9016, count=210, width=STORY_W, height=STORY_H)}
    <div class="story-horizon-wrap">
      {story_bottom_cosmos_svg()}
    </div>

    <div class="story-inner">
      <div class="st-brand-pill">
        <img src="{logo_uri}" alt="Supernova Guide" class="st-logo"/>
        <span class="st-brand-name">SUPERNOVA GUIDE</span>
      </div>

      <div class="st-kicker">WE'RE EXPANDING THE TEAM · 2 OPEN ROLES</div>

      <h1 class="st-headline">
        Join the<br/><span class="st-grad">Supernova Guide</span> Team
      </h1>

      <p class="st-sub">
        Help us build our student-led astronomy &amp; Olympiad community.
      </p>

      <div class="st-roles">
        <div class="st-role-card st-role-violet">
          <div class="st-role-head">
            <span class="st-role-title">Marketing Team</span>
            <span class="st-role-num num-violet">ROLE 01</span>
          </div>
          <p class="st-role-desc">
            Canva, video creation &amp; growing Instagram, YouTube, and TikTok
          </p>
        </div>

        <div class="st-role-card st-role-gold">
          <div class="st-role-head">
            <span class="st-role-title">Observational Team</span>
            <span class="st-role-num num-gold">ROLE 02</span>
          </div>
          <p class="st-role-desc">
            Astrophotography, IOAA observational, MOTD &amp; new night-sky section
          </p>
        </div>
      </div>

      <div class="st-dates-pill">
        <span>Apply Dec 20–31</span>
        <span class="st-date-sep">·</span>
        <span>Interviews Jan 5–9</span>
      </div>

      <!-- Clean intentional open space for placing Instagram's native Link Sticker ("APPLY HERE") -->
      <div class="st-sticker-space">
        <div class="st-sticker-cue">↓ TAP LINK STICKER BELOW ↓</div>
      </div>

      <div class="st-footer">
        <div class="st-anon-note">Anonymous Suggestions Box also open in bio</div>
        <div class="st-handle">Clear skies :) · <span>@supernovaguide</span> · supernovaguide.com</div>
      </div>
    </div>
  </section>
</body>
</html>
"""


def render_all(out_dir: Path, save_html: bool = False) -> None:
    logo_uri = load_supernova_logo_data_uri()
    carousel_html = build_carousel_html(logo_uri)
    story_html = build_story_html(logo_uri)

    out_dir.mkdir(parents=True, exist_ok=True)

    if save_html:
        (out_dir / "carousel_preview.html").write_text(carousel_html, encoding="utf-8")
        (out_dir / "story_preview.html").write_text(story_html, encoding="utf-8")

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".html", encoding="utf-8", delete=False
    ) as tmp_c:
        tmp_c.write(carousel_html)
        tmp_carousel_path = Path(tmp_c.name)

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".html", encoding="utf-8", delete=False
    ) as tmp_s:
        tmp_s.write(story_html)
        tmp_story_path = Path(tmp_s.name)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()

            # -----------------------------------------------------------------
            # 1. Carousel Slides (5× 2x Retina PNG @ 2160x2700px) + Vector PDF
            # -----------------------------------------------------------------
            ctx = browser.new_context(
                viewport={"width": SLIDE_W, "height": SLIDE_H},
                device_scale_factor=2,
            )
            page = ctx.new_page()
            page.goto(tmp_carousel_path.as_uri(), wait_until="networkidle")
            page.evaluate("() => document.fonts.ready")
            page.wait_for_timeout(450)

            loaded_fonts = page.evaluate(
                "() => [...document.fonts].filter(f => f.status === 'loaded').map(f => `${f.family}:${f.weight}`)"
            )
            print(
                f"Loaded carousel fonts ({len(loaded_fonts)} faces): "
                f"{', '.join(sorted(set(loaded_fonts)))}"
            )

            slide_els = page.locator("section.slide")
            count = slide_els.count()
            assert count == 5, f"Expected 5 slides, found {count}"
            for i in range(count):
                png_path = out_dir / f"slide_{i + 1:02d}.png"
                slide_els.nth(i).screenshot(path=str(png_path), type="png")
                with Image.open(png_path) as im:
                    w, h = im.size
                assert (w, h) == (SLIDE_W * 2, SLIDE_H * 2), (
                    f"Slide {i + 1} unexpected size {w}x{h}"
                )
                print(f"  Rendered {png_path.relative_to(REPO_ROOT)} ({w}x{h}px)")

            pdf_path = out_dir / "Supernova_Team_Recruitment_Carousel.pdf"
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

            # -----------------------------------------------------------------
            # 2. Matching 9:16 Instagram Story (1080x1920px)
            # -----------------------------------------------------------------
            story_ctx = browser.new_context(
                viewport={"width": STORY_W, "height": STORY_H},
                device_scale_factor=1,
            )
            story_page = story_ctx.new_page()
            story_page.goto(tmp_story_path.as_uri(), wait_until="networkidle")
            story_page.evaluate("() => document.fonts.ready")
            story_page.wait_for_timeout(450)

            story_path = out_dir / "story_announcement.png"
            story_page.locator("section.story").screenshot(path=str(story_path), type="png")
            with Image.open(story_path) as im:
                sw, sh = im.size
            assert (sw, sh) == (STORY_W, STORY_H), f"Story unexpected size {sw}x{sh}"
            print(f"  Rendered {story_path.relative_to(REPO_ROOT)} ({sw}x{sh}px)")

            story_ctx.close()
            browser.close()
    finally:
        tmp_carousel_path.unlink(missing_ok=True)
        tmp_story_path.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render Supernova Guide Team Recruitment 5-Slide Carousel, Vector PDF & Story"
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=DEFAULT_OUT_DIR,
        help="Output directory for PNGs and Canva-editable PDF",
    )
    parser.add_argument(
        "--save-html",
        action="store_true",
        help="Save generated HTML previews alongside exports",
    )
    args = parser.parse_args()
    render_all(args.out_dir, save_html=args.save_html)


if __name__ == "__main__":
    main()
