"""Build the 21-slide 16:9 (1920x1080px) HTML deck for Lecture 2
(Tabara Marin Dacian Bica 2027 - Juniori J2), export to vector PDF via Chrome headless,
and render 21 PNG preview slides via PyMuPDF for visual QA.
"""
import os
import subprocess
import sys
from pathlib import Path

BASE = Path(r"D:\supernova.github.io\tabara_bica_2027\deck2")
ASSETS = BASE / "assets"
PREVIEWS = BASE / "previews"
PREVIEWS.mkdir(parents=True, exist_ok=True)
LOGO_PATH = Path(r"D:\supernova.github.io\assets\img\supernova_logo.png")

HTML_OUT = BASE / "deck2.html"
PDF_OUT = BASE / "Tabara_Bica_2027_J2_02_Sistemul_Soare_Pamant_Luna.pdf"


def uri(path: Path) -> str:
    return path.resolve().as_uri()


def slide_header(tag: str, title: str, accent: str = "var(--cyan)", badge_right: str = "") -> str:
    right_html = f'<div class="hdr-badge" style="border-color:{accent}; color:{accent};">{badge_right}</div>' if badge_right else ""
    return f"""
    <div class="slide-hdr">
      <div>
        <div class="slide-tag" style="color:{accent};">{tag}</div>
        <h1 class="slide-title">{title}</h1>
      </div>
      {right_html}
    </div>
    """


def slide_footer(num: int, source_note: str = "") -> str:
    left = source_note if source_note else "Tabăra „Marin Dacian Bica” 2027 · Juniori J2 · Lecția 02"
    return f"""
    <div class="slide-ftr">
      <span>{left}</span>
      <span class="ftr-num">{num:02d} / 21</span>
    </div>
    """


def build_html() -> str:
    img_ang = uri(ASSETS / "d2_angular_size.png")
    img_sid = uri(ASSETS / "d2_sidereal_vs_synodic.png")
    img_clk = uri(ASSETS / "d2_moon_phases_clock.png")
    img_nod = uri(ASSETS / "d2_orbital_tilt_nodes.png")
    img_sol = uri(ASSETS / "d2_solar_eclipse_types.png")
    img_lun = uri(ASSETS / "d2_lunar_eclipse.png")
    img_tr4 = uri(ASSETS / "d2_app4_transit.png")
    img_qr = uri(ASSETS / "d2_qr_supernova.png")
    img_logo = uri(LOGO_PATH)

    # Custom inline SVG for Slide 3 (Synchronous Rotation - crisp vector, zero overlap!)
    svg_sync = """
    <svg viewBox="0 0 640 650" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <!-- Orbit circle -->
      <circle cx="320" cy="288" r="188" fill="none" stroke="#334155" stroke-width="3" stroke-dasharray="10 8"/>
      <!-- CCW orbit arrows -->
      <path d="M 450 152 A 188 188 0 0 0 420 128" fill="none" stroke="#35E6FF" stroke-width="3.5"/>
      <polygon points="412,122 431,124 422,139" fill="#35E6FF"/>
      <path d="M 190 424 A 188 188 0 0 0 220 448" fill="none" stroke="#35E6FF" stroke-width="3.5"/>
      <polygon points="228,454 209,452 218,437" fill="#35E6FF"/>

      <!-- Earth center -->
      <circle cx="320" cy="288" r="52" fill="#1D4ED8" stroke="#38BDF8" stroke-width="3.5"/>
      <text x="320" y="295" text-anchor="middle" fill="#FFFFFF" font-family="Inter, sans-serif" font-size="20" font-weight="700">Pământ</text>

      <!-- 4 Moon positions: always pointing red marker arrow TOWARD Earth! -->
      <!-- 1. Right (Ziua 0) -->
      <g transform="translate(508, 288)">
        <circle cx="0" cy="0" r="30" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="2.5"/>
        <line x1="0" y1="0" x2="-44" y2="0" stroke="#FF6B6B" stroke-width="5" stroke-linecap="round"/>
        <polygon points="-56,0 -40,-9 -40,9" fill="#FF6B6B"/>
        <circle cx="0" cy="0" r="5" fill="#0D1117"/>
        <text x="0" y="52" text-anchor="middle" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="16" font-weight="700">Ziua 0</text>
        <text x="0" y="72" text-anchor="middle" fill="#94A3B8" font-family="Inter, sans-serif" font-size="15">0°</text>
      </g>

      <!-- 2. Top (Ziua 6,8) -->
      <g transform="translate(320, 100)">
        <circle cx="0" cy="0" r="30" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="2.5"/>
        <line x1="0" y1="0" x2="0" y2="44" stroke="#FF6B6B" stroke-width="5" stroke-linecap="round"/>
        <polygon points="0,56 -9,40 9,40" fill="#FF6B6B"/>
        <circle cx="0" cy="0" r="5" fill="#0D1117"/>
        <text x="0" y="-44" text-anchor="middle" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="16" font-weight="700">Ziua 6,8 (+90°)</text>
      </g>

      <!-- 3. Left (Ziua 13,7) -->
      <g transform="translate(132, 288)">
        <circle cx="0" cy="0" r="30" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="2.5"/>
        <line x1="0" y1="0" x2="44" y2="0" stroke="#FF6B6B" stroke-width="5" stroke-linecap="round"/>
        <polygon points="56,0 40,-9 40,9" fill="#FF6B6B"/>
        <circle cx="0" cy="0" r="5" fill="#0D1117"/>
        <text x="0" y="52" text-anchor="middle" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="16" font-weight="700">Ziua 13,7</text>
        <text x="0" y="72" text-anchor="middle" fill="#94A3B8" font-family="Inter, sans-serif" font-size="15">+180°</text>
      </g>

      <!-- 4. Bottom (Ziua 20,5) -->
      <g transform="translate(320, 476)">
        <circle cx="0" cy="0" r="30" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="2.5"/>
        <line x1="0" y1="0" x2="0" y2="-44" stroke="#FF6B6B" stroke-width="5" stroke-linecap="round"/>
        <polygon points="0,-56 -9,-40 9,-40" fill="#FF6B6B"/>
        <circle cx="0" cy="0" r="5" fill="#0D1117"/>
        <text x="0" y="56" text-anchor="middle" fill="#FFCF5C" font-family="Space Mono, monospace" font-size="16" font-weight="700">Ziua 20,5 (+270°)</text>
      </g>

      <!-- Legend caption well below bottom label -->
      <rect x="46" y="586" width="548" height="44" rx="12" fill="#161B22" stroke="#2A3444" stroke-width="1.5"/>
      <line x1="72" y1="608" x2="106" y2="608" stroke="#FF6B6B" stroke-width="4.5" stroke-linecap="round"/>
      <polygon points="116,608 103,602 103,614" fill="#FF6B6B"/>
      <text x="130" y="614" fill="#CBD5E1" font-family="Inter, sans-serif" font-size="16" font-weight="600">Același crater (săgeata roșie) se rotește cu 360° pe orbită!</text>
    </svg>
    """

    # Custom inline SVG for Slide 14 (Unlabeled similar triangles geometry cue for App #3)
    svg_app3_hint = """
    <svg viewBox="0 0 600 420" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <!-- Centerline -->
      <line x1="40" y1="210" x2="560" y2="210" stroke="#475569" stroke-width="2" stroke-dasharray="6 6"/>
      <!-- Sun circle left -->
      <circle cx="95" cy="210" r="88" fill="#F59E0B" fill-opacity="0.22" stroke="#FFCF5C" stroke-width="3"/>
      <line x1="95" y1="210" x2="95" y2="122" stroke="#FFCF5C" stroke-width="3"/>
      <text x="84" y="172" text-anchor="end" fill="#FFCF5C" font-family="Inter, sans-serif" font-size="22" font-weight="700">R<tspan dy="5" font-size="15">S</tspan></text>
      <text x="95" y="330" text-anchor="middle" fill="#FFCF5C" font-family="Inter, sans-serif" font-size="20" font-weight="700">Soare</text>

      <!-- Tangent rays to apex at Earth center (x=520, y=210) -->
      <line x1="95" y1="122" x2="520" y2="210" stroke="#35E6FF" stroke-width="2.5"/>
      <line x1="95" y1="298" x2="520" y2="210" stroke="#35E6FF" stroke-width="2.5"/>
      <!-- Shaded similar triangles -->
      <polygon points="95,210 95,122 520,210" fill="#35E6FF" fill-opacity="0.07"/>
      <polygon points="405,210 405,186 520,210" fill="#B39CD0" fill-opacity="0.25"/>

      <!-- Moon at x=405, r=24 -->
      <circle cx="405" cy="210" r="24" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="2.5"/>
      <line x1="405" y1="210" x2="405" y2="186" stroke="#B39CD0" stroke-width="3"/>
      <text x="392" y="170" text-anchor="end" fill="#B39CD0" font-family="Space Mono, monospace" font-size="21" font-weight="700">R<tspan dy="5" font-size="14">L</tspan></text>
      <text x="405" y="266" text-anchor="middle" fill="#FFFFFF" font-family="Inter, sans-serif" font-size="18" font-weight="600">Lună</text>

      <!-- Earth center apex at x=520 -->
      <circle cx="520" cy="210" r="10" fill="#38BDF8" stroke="#FFFFFF" stroke-width="2.5"/>
      <text x="520" y="252" text-anchor="middle" fill="#38BDF8" font-family="Inter, sans-serif" font-size="18" font-weight="700">Pământ</text>

      <!-- Distance brackets -->
      <line x1="405" y1="305" x2="520" y2="305" stroke="#B39CD0" stroke-width="3"/>
      <text x="462" y="336" text-anchor="middle" fill="#B39CD0" font-family="Space Mono, monospace" font-size="22" font-weight="700">x<tspan dy="5" font-size="15">max</tspan><tspan dy="-5"> = ?</tspan></text>

      <line x1="95" y1="375" x2="520" y2="375" stroke="#35E6FF" stroke-width="2.5"/>
      <text x="307" y="405" text-anchor="middle" fill="#35E6FF" font-family="Space Mono, monospace" font-size="21" font-weight="700">1 UA</text>
    </svg>
    """

    # Cover decorative orbital SVG (subtle right-side geometry, crisp vectors)
    svg_cover = """
    <svg viewBox="0 0 640 760" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <!-- Subtle orbital rings -->
      <circle cx="370" cy="360" r="290" fill="none" stroke="#1E293B" stroke-width="2"/>
      <circle cx="370" cy="360" r="215" fill="none" stroke="#35E6FF" stroke-opacity="0.22" stroke-width="2" stroke-dasharray="8 8"/>
      <circle cx="370" cy="360" r="130" fill="none" stroke="#FFCF5C" stroke-opacity="0.28" stroke-width="2"/>

      <!-- Stylized Total Eclipse corona at focal point -->
      <circle cx="370" cy="360" r="112" fill="#35E6FF" fill-opacity="0.06"/>
      <circle cx="370" cy="360" r="94" fill="#FFCF5C" fill-opacity="0.14"/>
      <circle cx="370" cy="360" r="82" fill="#FFCF5C" fill-opacity="0.32"/>
      <circle cx="370" cy="360" r="74" fill="#0D1117" stroke="#FFCF5C" stroke-width="3.5"/>

      <!-- Diamond ring flare -->
      <circle cx="434" cy="322" r="18" fill="#FFF2B2" fill-opacity="0.45"/>
      <circle cx="434" cy="322" r="8" fill="#FFFFFF"/>

      <!-- Earth & Moon accents on outer rings -->
      <circle cx="155" cy="360" r="22" fill="#1D4ED8" stroke="#38BDF8" stroke-width="3"/>
      <circle cx="522" cy="512" r="14" fill="#CBD5E1" stroke="#FFFFFF" stroke-width="2"/>
      <circle cx="240" cy="128" r="10" fill="#FF6B6B" stroke="#FFCF5C" stroke-width="2"/>

      <!-- Subtle coordinate ticks -->
      <line x1="370" y1="45" x2="370" y2="95" stroke="#2A3444" stroke-width="2"/>
      <line x1="370" y1="625" x2="370" y2="675" stroke="#2A3444" stroke-width="2"/>
      <line x1="55" y1="360" x2="105" y2="360" stroke="#2A3444" stroke-width="2"/>
      <text x="370" y="715" text-anchor="middle" fill="#64748B" font-family="Inter, sans-serif" font-size="16" font-weight="600" letter-spacing="3">θS ≈ θL ≈ 0,5° · 5,14° · SAROS</text>
    </svg>
    """

    slides = []

    # =========================================================================
    # SLIDE 1 — COVER
    # =========================================================================
    slides.append(f"""
    <section class="slide slide-cover">
      <div class="cover-grid">
        <div class="cover-left">
          <div class="cover-kicker">TABĂRA NAȚIONALĂ „MARIN DACIAN BICA” · VATRA DORNEI 2027</div>
          <div class="cover-pill-row">
            <span class="pill pill-cyan">JUNIORI J2 · GRUPELE A, B, C</span>
            <span class="pill pill-gold">LECȚIA 02</span>
          </div>
          <h1 class="cover-title">Soarele, Pământul<br>și Luna</h1>
          <div class="cover-sub">Fazele Lunii · Eclipse de Soare și de Lună · Teorie &amp; Probleme</div>
          <div class="cover-rule"></div>
          <div class="cover-meta">
            <div>
              <div class="meta-label">MENTOR</div>
              <div class="meta-val">Matei Butnaru <span class="meta-dim">· olimpic internațional</span></div>
            </div>
            <div>
              <div class="meta-label">FORMAT</div>
              <div class="meta-val">65–70 min <span class="meta-dim">· teorie + 4 aplicații + Kahoot</span></div>
            </div>
          </div>
        </div>
        <div class="cover-right">
          {svg_cover}
        </div>
      </div>
      <div class="cover-brand">
        <img src="{img_logo}" alt="Supernova Guide"/>
        <span>supernovaguide.com</span>
      </div>
    </section>
    """)

    # =========================================================================
    # SLIDE 2 — MAREA COINCIDENȚĂ COSMICĂ
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("02 // GEOMETRIE &amp; SCARĂ", "Marea coincidență cosmică", "var(--cyan)", "~5 min")}
      <div class="split-62-38">
        <div class="diagram-card">
          <img src="{img_ang}" alt="Diametru unghiular Soare și Lună"/>
        </div>
        <div class="stack-col">
          <div class="formula-card border-cyan">
            <div class="card-kicker text-cyan">DIAMETRU UNGHIULAR (UNGHIURI MICI)</div>
            <div class="big-eq" style="font-size:34px; white-space:nowrap;">&theta; &approx; D / d &nbsp;&rarr;&nbsp; 0,5&deg; (30')</div>
            <div class="eq-sub">În grade: &theta;&deg; &approx; 57,3&deg; &middot; D / d</div>
          </div>
          <div class="info-card border-gold">
            <div class="card-kicker text-gold">COINCIDENȚA 400&times;</div>
            <p class="card-body">Soarele: <strong>~400&times; mai mare</strong> și <strong>~400&times; mai departe</strong> decât Luna &rarr; același disc pe cer.</p>
          </div>
          <div class="mini-pair">
            <div class="mini-box border-mint">
              <div class="mini-lbl text-mint">PERIGEU (APROAPE)</div>
              <div class="mini-val">363.300 km</div>
              <div class="mini-sub">&theta;<sub>L</sub> &approx; 32,9' &gt; &theta;<sub>S</sub></div>
            </div>
            <div class="mini-box border-crimson">
              <div class="mini-lbl text-crimson">APOGEU (DEPARTE)</div>
              <div class="mini-val">405.500 km</div>
              <div class="mini-sub">&theta;<sub>L</sub> &approx; 29,5' &lt; &theta;<sub>S</sub></div>
            </div>
          </div>
        </div>
      </div>
      {slide_footer(2)}
    </section>
    """)

    # =========================================================================
    # SLIDE 3 — MIȘCĂRILE LUNII & ROTAȚIA SINCRONĂ
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("03 // DINAMICĂ LUNARĂ", "Mișcările Lunii &amp; Rotația sincronă", "var(--cyan)", "~4 min")}
      <div class="split-48-52">
        <div class="diagram-card" style="padding:18px;">
          {svg_sync}
        </div>
        <div class="stack-col">
          <div class="callout-card bg-crimson-tint border-crimson">
            <div class="card-kicker text-crimson">MIT DEMONTAT</div>
            <div class="callout-title">„Luna nu se rotește” — FALS!</div>
            <p class="card-body">Vedem mereu aceeași față tocmai pentru că <strong>se rotește o dată la fiecare orbită</strong>.</p>
          </div>
          <div class="formula-card border-cyan">
            <div class="card-kicker text-cyan">ROTAȚIE SINCRONĂ</div>
            <div class="big-eq">T<sub>rot</sub> = T<sub>rev</sub> = 27,32 zile</div>
          </div>
          <div class="info-card border-gold">
            <div class="card-kicker text-gold">LIBRAȚIA LUNARĂ</div>
            <p class="card-body">Orbita eliptică + axa înclinată &rarr; vedem <strong>~59%</strong> din suprafață, nu doar 50%.</p>
          </div>
        </div>
      </div>
      {slide_footer(3)}
    </section>
    """)

    # =========================================================================
    # SLIDE 4 — LUNA SIDERALĂ VS LUNA SINODICĂ
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("04 // PERIOADE ORBITALE", "Luna siderală vs. Luna sinodică", "var(--gold)", "~5 min")}
      <div class="split-60-40">
        <div class="diagram-card">
          <img src="{img_sid}" alt="Luna siderală versus Luna sinodică"/>
        </div>
        <div class="stack-col">
          <div class="mini-pair">
            <div class="mini-box border-cyan">
              <div class="mini-lbl text-cyan">LUNĂ SIDERALĂ</div>
              <div class="mini-val">27,32 zile</div>
              <div class="mini-sub">360&deg; față de stele</div>
            </div>
            <div class="mini-box border-gold">
              <div class="mini-lbl text-gold">LUNĂ SINODICĂ</div>
              <div class="mini-val">29,53 zile</div>
              <div class="mini-sub">Lună Nouă &rarr; Lună Nouă</div>
            </div>
          </div>
          <div class="formula-card border-cyan">
            <div class="card-kicker text-cyan">RELAȚIA SINODICĂ (SENS DIRECT)</div>
            <div class="big-eq" style="font-size:34px;">1 / T<sub>sin</sub> = 1 / T<sub>sid</sub> &minus; 1 / T<sub>P</sub></div>
            <div class="eq-sub">1 / 29,53 &approx; 1 / 27,32 &minus; 1 / 365,25</div>
          </div>
          <div class="info-card border-gold">
            <div class="card-kicker text-gold">DE CE +2,21 ZILE ÎN PLUS?</div>
            <p class="card-body">Pământul avansează cu <strong>~27&deg;</strong> pe orbită &rarr; Luna mai parcurge acest arc până la alinierea cu Soarele.</p>
          </div>
        </div>
      </div>
      {slide_footer(4)}
    </section>
    """)

    # =========================================================================
    # SLIDE 5 — APLICAȚIA #1 (NO SPOILERS!)
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("05 // APLICAȚIA #1 · PERIOADĂ SINODICĂ", "Ciclul lunar pe o exoplanetă", "var(--violet)", "USAAAO 2024 · T1")}
      <div class="problem-wrap">
        <div class="problem-box border-violet">
          <div class="card-kicker text-violet">ENUNȚ · 3 MINUTE DE GÂNDIRE</div>
          <p class="problem-text">
            Considerați un sistem stea–planetă–lună. Perioada de rotație a planetei în jurul propriei axe este de <strong>2 zile</strong>.
            Perioada de revoluție a lunii în jurul planetei este de <strong>42 de zile</strong>, iar perioada de revoluție a planetei în jurul stelei este de <strong>420 de zile</strong>.
          </p>
          <p class="problem-text" style="margin-top:20px; color:#FFFFFF; font-weight:600;">
            Care este durata unui ciclu complet al fazelor lunii (luna sinodică), văzut de pe planetă?
            <span style="color:var(--sec); font-weight:400;">(Toate mișcările au același sens.)</span>
          </p>
        </div>
        <div class="choices-row-5">
          <div class="choice-pill"><span class="ch-lbl">(a)</span> 42,1 zile</div>
          <div class="choice-pill"><span class="ch-lbl">(b)</span> 44,3 zile</div>
          <div class="choice-pill"><span class="ch-lbl">(c)</span> 46,7 zile</div>
          <div class="choice-pill"><span class="ch-lbl">(d)</span> 50,5 zile</div>
          <div class="choice-pill"><span class="ch-lbl">(e)</span> 53,1 zile</div>
        </div>
      </div>
      {slide_footer(5, "Sursă: Supernova Guide · USAAAO 2024 Q16 · T1 (1,3 / 10)")}
    </section>
    """)

    # =========================================================================
    # SLIDE 6 — REZOLVARE #1
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("06 // REZOLVARE #1", "Ciclul lunar pe o exoplanetă — Soluție", "var(--mint)", "USAAAO 2024 · T1")}
      <div class="sol-grid">
        <div class="sol-steps">
          <div class="step-row">
            <div class="step-num">1</div>
            <div class="step-txt"><strong>Eliminăm capcana:</strong> perioada de rotație a planetei (<code>2 zile</code>) <strong>nu</strong> contează — fazele depind doar de poziția relativă stea–planetă–lună.</div>
          </div>
          <div class="step-row">
            <div class="step-num">2</div>
            <div class="step-txt"><strong>Aplicăm relația sinodică</strong> cu <code>T<sub>sid</sub> = 42 zile</code> și <code>T<sub>p</sub> = 420 zile</code> (același sens):<br>
              <span class="eq-inline">1 / T<sub>sin</sub> = 1 / 42 &minus; 1 / 420 = 10 / 420 &minus; 1 / 420 = 9 / 420</span>
            </div>
          </div>
          <div class="step-row">
            <div class="step-num">3</div>
            <div class="step-txt"><strong>Calculăm rezultatul:</strong><br>
              <span class="eq-inline">T<sub>sin</sub> = 420 / 9 = 46,67 zile &approx; 46,7 zile</span>
            </div>
          </div>
        </div>
        <div class="sol-right">
          <div class="ans-card">
            <div class="card-kicker text-mint">RĂSPUNS CORECT</div>
            <div class="ans-big">(c) 46,7 zile</div>
            <div class="ans-note">420 / 9 = 46,(6) zile</div>
          </div>
          <div class="takeaway-card">
            <div class="card-kicker text-gold">CE REȚINEM</div>
            <p class="card-body">La olimpiadă apar des date „în plus”. Rotația planetei în jurul axei nu schimbă fazele lunii; verifică mereu dacă sensul e direct (<code>&minus;</code>) sau retrograd (<code>+</code>).</p>
          </div>
        </div>
      </div>
      {slide_footer(6, "Sursă: Supernova Guide · USAAAO 2024 Q16 · T1")}
    </section>
    """)

    # =========================================================================
    # SLIDE 7 — FAZELE LUNII: GEOMETRIA REALĂ
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("07 // FAZELE LUNII", "Fazele Lunii: Geometria reală", "var(--cyan)", "~5 min")}
      <div class="split-58-42">
        <div class="diagram-card">
          <img src="{img_clk}" alt="Diagrama fazelor Lunii și a ceasului solar"/>
        </div>
        <div class="stack-col">
          <div class="info-card border-cyan">
            <div class="card-kicker text-cyan">REGULA DE AUR</div>
            <p class="card-body"><strong>Jumătate din Lună</strong> e mereu luminată; noi vedem o fracțiune diferită din acea jumătate.</p>
          </div>
          <div class="info-card border-gold">
            <div class="card-kicker text-gold">CELE 8 FAZE</div>
            <p class="card-body"><strong>4 principale:</strong> Nouă, Primul Pătrar, Plină, Ultimul Pătrar.<br><strong>4 intermediare:</strong> Seceră &amp; Giboasă.</p>
          </div>
          <div class="callout-card bg-crimson-tint border-crimson">
            <div class="card-kicker text-crimson">MIT DEMONTAT</div>
            <div class="callout-title" style="font-size:26px;">Fazele NU sunt umbra Pământului!</div>
            <p class="card-body" style="font-size:21px;">Umbra Pământului produce doar <strong>eclipse de Lună</strong> — nu fazele lunare.</p>
          </div>
        </div>
      </div>
      {slide_footer(7)}
    </section>
    """)

    # =========================================================================
    # SLIDE 8 — TRUCUL CEASULUI
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("08 // CITIREA DIRECTĂ A ORELOR", "Trucul ceasului: Răsărit, Culminație &amp; Apus", "var(--gold)", "~7 min")}
      <div class="split-46-54">
        <div class="diagram-card">
          <img src="{img_clk}" alt="Ceasul fazelor Lunii"/>
        </div>
        <div class="stack-col" style="gap:18px;">
          <table class="clock-table">
            <thead>
              <tr>
                <th>Fază (elongație)</th>
                <th>Răsare</th>
                <th>Culminează</th>
                <th>Apune</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong class="text-gold">Lună Nouă</strong> <span class="td-dim">(0&deg;)</span></td>
                <td>~06:00</td>
                <td class="td-hl text-gold">12:00</td>
                <td>~18:00</td>
              </tr>
              <tr>
                <td><strong class="text-cyan">Primul Pătrar</strong> <span class="td-dim">(+90&deg; E)</span></td>
                <td>~12:00</td>
                <td class="td-hl text-cyan">18:00</td>
                <td>~00:00</td>
              </tr>
              <tr>
                <td><strong class="text-violet">Lună Plină</strong> <span class="td-dim">(180&deg;)</span></td>
                <td>~18:00</td>
                <td class="td-hl text-violet">00:00</td>
                <td>~06:00</td>
              </tr>
              <tr>
                <td><strong class="text-mint">Ultimul Pătrar</strong> <span class="td-dim">(&minus;90&deg; V)</span></td>
                <td>~00:00</td>
                <td class="td-hl text-mint">06:00</td>
                <td>~12:00</td>
              </tr>
            </tbody>
          </table>

          <div class="mini-pair">
            <div class="info-card border-gold" style="padding:20px 24px;">
              <div class="card-kicker text-gold">EMISFERA NORDICĂ · „LUNA MINTE”</div>
              <p class="card-body" style="font-size:21px;"><strong>D</strong> (dreapta) = <strong>Crește</strong><br><strong>C</strong> (stânga) = <strong>Descrește</strong></p>
            </div>
            <div class="info-card border-cyan" style="padding:20px 24px;">
              <div class="card-kicker text-cyan">ÎNTÂRZIERE ZILNICĂ</div>
              <p class="card-body" style="font-size:21px;">Răsare cu <strong>~50 min</strong> mai târziu în fiecare zi (~12,2&deg;/zi spre Est).</p>
            </div>
          </div>
        </div>
      </div>
      {slide_footer(8)}
    </section>
    """)

    # =========================================================================
    # SLIDE 9 — APLICAȚIA #2 (NO SPOILERS!)
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("09 // APLICAȚIA #2 · CEASUL FAZELOR", "Găsește faza Lunii după ora culminației", "var(--violet)", "USAAAO NAO 2014 · T1")}
      <div class="problem-wrap">
        <div class="problem-box border-violet">
          <div class="card-kicker text-violet">ENUNȚ · PROVOCARE RAPIDĂ (2 MINUTE)</div>
          <p class="problem-text" style="font-size:32px; line-height:1.5;">
            Luna se află la <strong>culminația superioară</strong> (punctul cel mai înalt pe cer, exact pe meridian, spre Sud)
            la ora <strong class="text-cyan">20:00</strong>, timp solar mediu.
          </p>
          <p class="problem-text" style="margin-top:20px; color:#FFFFFF; font-weight:600; font-size:30px;">
            Estimați faza în care se află Luna în acea seară:
          </p>
        </div>
        <div class="choices-grid-2x2">
          <div class="choice-card"><span class="ch-lbl">(A)</span> Giboasă descrescătoare</div>
          <div class="choice-card"><span class="ch-lbl">(B)</span> Seceră descrescătoare</div>
          <div class="choice-card"><span class="ch-lbl">(C)</span> Giboasă crescătoare</div>
          <div class="choice-card"><span class="ch-lbl">(D)</span> Seceră crescătoare</div>
        </div>
      </div>
      {slide_footer(9, "Sursă: Supernova Guide · USAAAO NAO 2014 P3 · T1")}
    </section>
    """)

    # =========================================================================
    # SLIDE 10 — REZOLVARE #2
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("10 // REZOLVARE #2", "Găsește faza Lunii după ora culminației — Soluție", "var(--mint)", "USAAAO NAO 2014 · T1")}
      <!-- Crisp linear timeline strip -->
      <div class="timeline-bar">
        <div class="tl-node"><div class="tl-time text-gold">12:00</div><div class="tl-lbl">Lună Nouă (0&deg;)</div></div>
        <div class="tl-line"></div>
        <div class="tl-node"><div class="tl-time text-cyan">18:00</div><div class="tl-lbl">Primul Pătrar (90&deg;)</div></div>
        <div class="tl-line tl-active"></div>
        <div class="tl-node tl-star"><div class="tl-time text-mint">20:00 ★</div><div class="tl-lbl">Aici suntem! (+120&deg;)</div></div>
        <div class="tl-line tl-active"></div>
        <div class="tl-node"><div class="tl-time text-violet">00:00</div><div class="tl-lbl">Lună Plină (180&deg;)</div></div>
      </div>
      <div class="sol-grid" style="margin-top:26px;">
        <div class="sol-steps">
          <div class="step-row">
            <div class="step-num">1</div>
            <div class="step-txt">Soarele culminează la <code>12:00</code>. Luna culminează la <code>20:00</code>, adică cu <strong>8 ore mai târziu</strong>.</div>
          </div>
          <div class="step-row">
            <div class="step-num">2</div>
            <div class="step-txt">Elongația față de Soare: <code>8 h &times; 15&deg;/h = +120&deg;</code> spre Est.</div>
          </div>
          <div class="step-row">
            <div class="step-num">3</div>
            <div class="step-txt">Între Primul Pătrar (<code>18:00</code> / <code>90&deg;</code>) și Lună Plină (<code>00:00</code> / <code>180&deg;</code>) &rarr; Luna este în creștere, cu &gt;50% din disc luminat.</div>
          </div>
        </div>
        <div class="sol-right">
          <div class="ans-card">
            <div class="card-kicker text-mint">RĂSPUNS CORECT</div>
            <div class="ans-big" style="font-size:36px;">(C) Giboasă crescătoare</div>
            <div class="ans-note">Waxing Gibbous · ~75% luminată</div>
          </div>
          <div class="takeaway-card">
            <div class="card-kicker text-gold">CE REȚINEM</div>
            <p class="card-body">Nu toci tabele: ancorează 4 ore de culminație (<code>12, 18, 00, 06</code>) și interpolezi instant orice oră!</p>
          </div>
        </div>
      </div>
      {slide_footer(10, "Sursă: Supernova Guide · USAAAO NAO 2014 P3 · T1")}
    </section>
    """)

    # =========================================================================
    # SLIDE 11 — DE CE NU AVEM ECLIPSE ÎN FIECARE LUNĂ?
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("11 // GEOMETRIA ECLIPSELOR", "De ce NU avem eclipse în fiecare lună?", "var(--gold)", "~5 min")}
      <div class="split-62-38">
        <div class="diagram-card">
          <img src="{img_nod}" alt="Înclinarea orbitei Lunii și linia nodurilor"/>
        </div>
        <div class="stack-col">
          <div class="stat-hero border-crimson">
            <div class="stat-num text-crimson">5,14&deg;</div>
            <div class="stat-desc">Înclinarea orbitei Lunii față de ecliptică (&approx;10 diametre lunare).</div>
          </div>
          <div class="info-card border-cyan">
            <div class="card-kicker text-cyan">LINIA NODURILOR</div>
            <p class="card-body">Intersecția celor două plane: <strong>nod ascendent</strong> + <strong>nod descendent</strong>.</p>
          </div>
          <div class="info-card border-mint">
            <div class="card-kicker text-mint">~2 SEZOANE DE ECLIPSE / AN</div>
            <p class="card-body">Eclipse apar <strong>doar</strong> când linia nodurilor indică spre Soare.</p>
          </div>
        </div>
      </div>
      {slide_footer(11)}
    </section>
    """)

    # =========================================================================
    # SLIDE 12 — ECLIPSELE DE SOARE
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("12 // ECLIPSE DE SOARE", "Umbră, Penumbră &amp; cele 4 tipuri", "var(--cyan)", "DOAR LA LUNĂ NOUĂ")}
      <div class="split-60-40">
        <div class="diagram-card">
          <img src="{img_sol}" alt="Tipuri de eclipse de Soare: Totală și Inelară"/>
        </div>
        <div class="stack-col" style="gap:15px;">
          <div class="type-row border-l-cyan">
            <div class="type-title text-cyan">Totală <span class="type-tag">Perigeu · Umbră</span></div>
            <div class="type-desc">Bandă <strong>100–250 km</strong>, max <strong>~7,5 min</strong>. Vizibilă coroana solară.</div>
          </div>
          <div class="type-row border-l-gold">
            <div class="type-title text-gold">Inelară <span class="type-tag">Apogeu · Antiumbră</span></div>
            <div class="type-desc">&theta;<sub>L</sub> &lt; &theta;<sub>S</sub> &rarr; vârful umbrei nu atinge Pământul („inel de foc”).</div>
          </div>
          <div class="type-row border-l-sec">
            <div class="type-title text-white">Parțială <span class="type-tag">Penumbră</span></div>
            <div class="type-desc">Acoperire parțială, zonă largă de vizibilitate.</div>
          </div>
          <div class="type-row border-l-violet">
            <div class="type-title text-violet">Hibridă <span class="type-tag">Rară</span></div>
            <div class="type-desc">Inelară la capete, totală la mijloc — <strong>curbura Pământului</strong>.</div>
          </div>
        </div>
      </div>
      {slide_footer(12)}
    </section>
    """)

    # =========================================================================
    # SLIDE 13 — ECLIPSELE DE LUNĂ
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("13 // ECLIPSE DE LUNĂ", "Eclipsele de Lună: De ce e Luna roșie?", "var(--crimson)", "DOAR LA LUNĂ PLINĂ")}
      <div class="split-62-38">
        <div class="diagram-card">
          <img src="{img_lun}" alt="Eclipsa de Lună și refracția roșie prin atmosferă"/>
        </div>
        <div class="stack-col">
          <div class="info-card border-cyan">
            <div class="card-kicker text-cyan">3 TIPURI &amp; DURATĂ</div>
            <p class="card-body"><strong>Totală, parțială, penumbră.</strong> Umbra are <strong>~2,6&times; D<sub>L</sub></strong> &rarr; durează ore întregi.</p>
          </div>
          <div class="info-card border-mint">
            <div class="card-kicker text-mint">VIZIBILITATE</div>
            <p class="card-body">Simultan de pe <strong>întreaga emisferă nocturnă</strong> a Pământului.</p>
          </div>
          <div class="callout-card bg-crimson-tint border-crimson">
            <div class="card-kicker text-crimson">DE CE E ROȘIE?</div>
            <p class="card-body"><strong>Dispersia Rayleigh</strong> împrăștie albastrul; atmosfera refractă roșul — <em>toate apusurile Pământului proiectate pe Lună</em>.</p>
          </div>
        </div>
      </div>
      {slide_footer(13)}
    </section>
    """)

    # =========================================================================
    # SLIDE 14 — APLICAȚIA #3 (NO SPOILERS!)
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("14 // APLICAȚIA #3 · CONUL DE UMBRĂ", "Cât de departe poate fi Luna pentru o eclipsă totală?", "var(--violet)", "USAAAO NAO 2024 · T1")}
      <div class="split-56-44">
        <div class="stack-col">
          <div class="problem-box border-violet" style="padding:30px 34px;">
            <div class="card-kicker text-violet">ENUNȚ · GEOMETRIE PRIN ASEMĂNARE</div>
            <p class="problem-text" style="font-size:25px;">
              Presupunem orbita Pământului circulară (<code>1 UA</code>). Folosind <strong>asemănarea triunghiurilor</strong> pentru conul de umbră al Lunii:
            </p>
            <p class="problem-text" style="margin-top:16px; color:#FFFFFF; font-weight:600; font-size:25px;">
              Calculați distanța maximă <code>x<sub>max</sub></code> (de la centrul Pământului) la care mai poate avea loc o eclipsă totală de Soare, apoi comparați cu perigeul (<code>363.300 km</code>) și apogeul (<code>405.500 km</code>).
            </p>
          </div>
          <div class="const-strip">
            <div><span>1 UA</span> = 1,496 &times; 10<sup>8</sup> km</div>
            <div><span>R<sub>S</sub></span> = 696.000 km</div>
            <div><span>R<sub>L</sub></span> = 1.737 km</div>
          </div>
        </div>
        <div class="diagram-card" style="padding:20px;">
          {svg_app3_hint}
        </div>
      </div>
      {slide_footer(14, "Sursă: Supernova Guide · USAAAO NAO 2024 P4(a) · T1")}
    </section>
    """)

    # =========================================================================
    # SLIDE 15 — REZOLVARE #3
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("15 // REZOLVARE #3", "Conul de umbră al Lunii — Soluție", "var(--mint)", "USAAAO NAO 2024 · T1")}
      <div class="sol-grid">
        <div class="sol-steps">
          <div class="step-row">
            <div class="step-num">1</div>
            <div class="step-txt"><strong>Triunghiuri dreptunghice asemenea</strong> (vârful umbrei atinge centrul Pământului):<br>
              <span class="eq-inline">x<sub>max</sub> / R<sub>L</sub> = 1 UA / R<sub>S</sub></span>
            </div>
          </div>
          <div class="step-row">
            <div class="step-num">2</div>
            <div class="step-txt"><strong>Înlocuim numeric:</strong><br>
              <span class="eq-inline">x<sub>max</sub> = 1,496 &times; 10<sup>8</sup> &middot; (1.737 / 696.000) &approx; 373.400 km</span><br>
              <span style="color:var(--muted); font-size:20px;">(Până la suprafața Pământului, adunăm R<sub>P</sub> = 6.371 km &rarr; <strong>~379.700 km</strong>.)</span>
            </div>
          </div>
          <div class="step-row">
            <div class="step-num">3</div>
            <div class="step-txt"><strong>Comparație cu orbita Lunii:</strong><br>
              <span class="text-mint"><strong>363.300 km</strong> (perigeu)</span> &lt; <strong>373.400 km</strong> &lt; <span class="text-crimson"><strong>405.500 km</strong> (apogeu)</span>
            </div>
          </div>
        </div>
        <div class="sol-right">
          <div class="ans-card">
            <div class="card-kicker text-mint">REZULTAT</div>
            <div class="ans-big" style="font-size:40px;">x<sub>max</sub> &approx; 373.400 km</div>
            <div class="ans-note">Perigeu &rarr; Totală · Apogeu &rarr; Inelară</div>
          </div>
          <div class="takeaway-card">
            <div class="card-kicker text-gold">CE REȚINEM</div>
            <p class="card-body">O singură proporție de clasa a VII-a dovedește de ce avem ambele tipuri de eclipse — și că pe măsură ce Luna se depărtează (~3,8 cm/an), eclipsele totale vor dispărea peste ~600 mil. ani!</p>
          </div>
        </div>
      </div>
      {slide_footer(15, "Sursă: Supernova Guide · USAAAO NAO 2024 P4(a) · T1")}
    </section>
    """)

    # =========================================================================
    # SLIDE 16 — CICLUL SAROS & ECLIPSELE CARE URMEAZĂ
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("16 // PERIODICITATE &amp; CALENDAR", "Ciclul Saros &amp; Eclipsele care urmează", "var(--gold)", "~3 min")}
      <div class="saros-layout">
        <div class="saros-hero border-gold">
          <div>
            <div class="card-kicker text-gold">CICLUL SAROS · REPETAREA APROAPE IDENTICĂ A ECLIPSELOR</div>
            <div class="saros-big">18 ani, 11 zile și 8 ore</div>
          </div>
          <div class="saros-pills">
            <div class="sp-item"><span class="text-cyan">223</span> luni sinodice</div>
            <div class="sp-item"><span class="text-gold">242</span> luni nodale</div>
            <div class="sp-item"><span class="text-mint">239</span> luni anomalistice</div>
          </div>
        </div>

        <div class="saros-bottom">
          <div class="info-card border-cyan" style="padding:30px 34px;">
            <div class="card-kicker text-cyan">DEPLASARE SPRE VEST</div>
            <div class="saros-sub-title">Secretul celor <strong>8 ore</strong></div>
            <p class="card-body" style="margin-top:12px;">
              <code>8 h &times; 15&deg;/h = 120&deg;</code> rotație Est &rarr; banda se mută cu <strong>~120&deg; Vest</strong>. Revine în aceeași zonă după <strong>3 Saros (~54 ani)</strong>.
            </p>
          </div>
          <div class="info-card border-mint" style="padding:30px 34px;">
            <div class="card-kicker text-mint">ECLIPSE VIZIBILE DIN EUROPA</div>
            <div class="saros-sub-title text-mint">2 august 2027 — Totală de Soare</div>
            <p class="card-body" style="margin-top:12px;">
              Sudul Spaniei &amp; Egipt (<strong>6m 22s</strong> la Luxor). Din <strong>România</strong>: eclipsă parțială adâncă (~50%).
            </p>
          </div>
        </div>
      </div>
      {slide_footer(16)}
    </section>
    """)

    # =========================================================================
    # SLIDE 17 — APLICAȚIA #4 (NO SPOILERS!)
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("17 // APLICAȚIA #4 · SINTEZĂ", "Mini-eclipsă fotografiată din spațiu", "var(--violet)", "USAAAO 2017 · T1")}
      <div class="split-58-42">
        <div class="stack-col" style="gap:20px;">
          <div class="problem-box border-violet" style="padding:28px 32px;">
            <div class="card-kicker text-violet">ENUNȚ · SINTEZĂ DIAMETRU UNGHIULAR &amp; TRANZIT</div>
            <p class="problem-text" style="font-size:25px;">
              Un satelit din Sistemul Solar fotografiază Luna trecând prin fața Soarelui. În imaginea obținută, diametrul aparent al Soarelui (<code>&theta;<sub>S</sub> = 32'</code>) este de exact <strong>3 ori mai mare</strong> decât cel al Lunii.
            </p>
            <p class="problem-text" style="margin-top:16px; color:#FFFFFF; font-weight:600; font-size:25px;">
              Știind diametrul Lunii <code>D<sub>L</sub> &approx; 3.475 km</code>, estimați distanța dintre satelit și Lună:
            </p>
          </div>
          <div class="choices-grid-2x3">
            <div class="choice-pill"><span class="ch-lbl">(a)</span> 5,56 &times; 10<sup>5</sup> km</div>
            <div class="choice-pill"><span class="ch-lbl">(b)</span> 1,12 &times; 10<sup>6</sup> km</div>
            <div class="choice-pill"><span class="ch-lbl">(c)</span> 2,24 &times; 10<sup>6</sup> km</div>
            <div class="choice-pill"><span class="ch-lbl">(d)</span> 1,12 &times; 10<sup>7</sup> km</div>
            <div class="choice-pill"><span class="ch-lbl">(e)</span> 2,24 &times; 10<sup>7</sup> km</div>
          </div>
        </div>
        <div class="diagram-card" style="padding:18px;">
          <img src="{img_tr4}" alt="Tranzit lunar pe discul solar raport 3:1"/>
        </div>
      </div>
      {slide_footer(17, "Sursă: Supernova Guide · USAAAO 2017 Q14 · T1 (1,9 / 10)")}
    </section>
    """)

    # =========================================================================
    # SLIDE 18 — REZOLVARE #4
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("18 // REZOLVARE #4", "Mini-eclipsă din spațiu — Două căi spre răspuns", "var(--mint)", "USAAAO 2017 · T1")}
      <div class="sol-grid">
        <div class="sol-steps">
          <div class="step-row">
            <div class="step-num">1</div>
            <div class="step-txt"><strong>Unghiul aparent al Lunii din imagine:</strong><br>
              <span class="eq-inline">&theta;<sub>L</sub> = 32' / 3 = 10,67' = 10,67 / 3.438 rad &approx; 3,103 &times; 10<sup>&minus;3</sup> rad</span>
            </div>
          </div>
          <div class="step-row">
            <div class="step-num">2</div>
            <div class="step-txt"><strong>Formula diametrului unghiular:</strong><br>
              <span class="eq-inline">d = D<sub>L</sub> / &theta;<sub>L</sub> = 3.475 / (3,103 &times; 10<sup>&minus;3</sup>) &approx; 1,12 &times; 10<sup>6</sup> km</span>
            </div>
          </div>
          <div class="step-row border-gold" style="background:rgba(255,207,92,0.06);">
            <div class="step-num" style="background:var(--gold); color:#0D1117; font-size:18px;">M2</div>
            <div class="step-txt"><strong>Truc de olimpiadă (5 secunde!):</strong> Din Aplicația #3, la <code>373.400 km</code> Luna are exact <code>32'</code>. Ca să pară de <code>3&times;</code> mai mică &rarr; <code>d = 3 &times; 373.400 km = 1,12 &times; 10<sup>6</sup> km</code>!</div>
          </div>
        </div>
        <div class="sol-right">
          <div class="ans-card">
            <div class="card-kicker text-mint">RĂSPUNS CORECT</div>
            <div class="ans-big" style="font-size:38px;">(b) 1,12 &times; 10<sup>6</sup> km</div>
            <div class="ans-note">~3 &times; distanța Pământ–Lună</div>
          </div>
          <div class="takeaway-card">
            <div class="card-kicker text-gold">CE REȚINEM</div>
            <p class="card-body">Diametrul unghiular scade invers proporțional cu distanța (&theta; = D / d). Verifică întotdeauna calculele în radiani cu o scalare rapidă!</p>
          </div>
        </div>
      </div>
      {slide_footer(18, "Sursă: Supernova Guide · USAAAO 2017 Q14 · T1")}
    </section>
    """)

    # =========================================================================
    # SLIDE 19 — CHEAT SHEET DE BUZUNAR
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("19 // CHEAT SHEET DE BUZUNAR", "5 lucruri care NU au voie să se confunde la teză", "var(--gold)", "~2 min")}
      <div class="cheat-list">
        <div class="cheat-row border-l-cyan">
          <div class="cheat-idx text-cyan">01</div>
          <div class="cheat-main"><strong>Lună Nouă</strong> &rarr; Eclipsă de <strong>Soare</strong> &nbsp;&nbsp;|&nbsp;&nbsp; <strong>Lună Plină</strong> &rarr; Eclipsă de <strong>Lună</strong></div>
          <div class="cheat-note">Niciodată invers!</div>
        </div>
        <div class="cheat-row border-l-gold">
          <div class="cheat-idx text-gold">02</div>
          <div class="cheat-main"><strong>27,32 zile</strong> (siderală, față de stele) &nbsp;vs.&nbsp; <strong>29,53 zile</strong> (sinodică, între faze identice)</div>
          <div class="cheat-note">1/T<sub>sin</sub> = 1/T<sub>sid</sub> &minus; 1/T<sub>P</sub></div>
        </div>
        <div class="cheat-row border-l-crimson">
          <div class="cheat-idx text-crimson">03</div>
          <div class="cheat-main">Orbita Lunii e înclinată cu <strong>5,14&deg;</strong> &rarr; eclipse apar doar când <strong>linia nodurilor</strong> indică spre Soare</div>
          <div class="cheat-note">~2 sezoane / an</div>
        </div>
        <div class="cheat-row border-l-violet">
          <div class="cheat-idx text-violet">04</div>
          <div class="cheat-main"><strong>Ceasul culminațiilor:</strong> Nouă <code>12:00</code> · P1 <code>18:00</code> · Plină <code>00:00</code> · U1 <code>06:00</code></div>
          <div class="cheat-note">D = crește · C = descrește</div>
        </div>
        <div class="cheat-row border-l-mint">
          <div class="cheat-idx text-mint">05</div>
          <div class="cheat-main"><strong>Coincidența 400&times;</strong> (&theta; &approx; 0,5&deg;): <strong>Perigeu</strong> (&theta;<sub>L</sub> &gt; &theta;<sub>S</sub>) &rarr; Totală &nbsp;|&nbsp; <strong>Apogeu</strong> (&theta;<sub>L</sub> &lt; &theta;<sub>S</sub>) &rarr; Inelară</div>
          <div class="cheat-note">Saros: 18a 11z 8h</div>
        </div>
      </div>
      {slide_footer(19)}
    </section>
    """)

    # =========================================================================
    # SLIDE 20 — KAHOOT BREAK!
    # =========================================================================
    slides.append(f"""
    <section class="slide slide-kahoot">
      <div class="kahoot-ring">
        <div class="slide-tag text-gold" style="font-size:22px; letter-spacing:5px;">20 // QUIZ INTERACTIV</div>
        <h1 class="kahoot-title">Pregătiți telefoanele</h1>
        <div class="kahoot-sub">KAHOOT TIME</div>
        <div class="kahoot-pills">
          <span class="pill pill-cyan">10 ÎNTREBĂRI FULGER</span>
          <span class="pill pill-gold">20–30 SECUNDE / ÎNTREBARE</span>
          <span class="pill pill-mint">FAZE · CEAS · ECLIPSE · CAPCANE</span>
        </div>
      </div>
      {slide_footer(20)}
    </section>
    """)

    # =========================================================================
    # SLIDE 21 — SUPERNOVA GUIDE (Identic vizual cu Slide 20 din Deck 1)
    # =========================================================================
    slides.append(f"""
    <section class="slide">
      {slide_header("21 // ANTRENAMENT CONTINUU", "Continuă pregătirea pe Supernova Guide", "var(--mint)", "GRATUIT · OPEN-SOURCE")}
      <div class="sn-grid">
        <div class="sn-left">
          <div class="sn-brand-row">
            <img src="{img_logo}" alt="Supernova Guide Logo" class="sn-logo"/>
            <div>
              <div class="sn-name">Supernova Guide</div>
              <div class="sn-url">supernovaguide.com</div>
            </div>
          </div>
          <div class="sn-features">
            <div class="sn-feat border-l-cyan">
              <div class="sn-ft-title text-cyan">Planetariu 3D Interactiv</div>
              <div class="sn-ft-desc">Recunoaștere constelații, hărți oarbe și antrenament direct pentru proba observațională.</div>
            </div>
            <div class="sn-feat border-l-violet">
              <div class="sn-ft-title text-violet">Arhivă completă cu rezolvări</div>
              <div class="sn-ft-desc">Sute de probleme USAAAO, NAO &amp; module tematice (T1–T12) cu soluții pas cu pas.</div>
            </div>
            <div class="sn-feat border-l-gold">
              <div class="sn-ft-title text-gold">POTD &amp; Concursuri</div>
              <div class="sn-ft-desc">Problema zilei, simulări cronometrate și pregătire structurată pentru ONA &amp; IOAA.</div>
            </div>
          </div>
        </div>
        <div class="sn-right">
          <div class="qr-card">
            <img src="{img_qr}" alt="QR Code supernovaguide.com"/>
            <div class="qr-caption">SCANEAZĂ PENTRU ACCES DIRECT</div>
            <div class="qr-url">supernovaguide.com</div>
          </div>
        </div>
      </div>
      {slide_footer(21, "Tabăra „Marin Dacian Bica” 2027 · Juniori J2 · Matei Butnaru")}
    </section>
    """)

    html = f"""<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="UTF-8"/>
<title>Tabara Bica 2027 - J2 - 02 Sistemul Soare-Pamant-Luna, Faze si Eclipse</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700;800&family=Inter:wght@400;500;600;700&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet"/>
<style>
  :root {{
    --bg: #0D1117;
    --card: #161B22;
    --border: #2A3444;
    --white: #FFFFFF;
    --sec: #CBD5E1;
    --muted: #8B98A9;
    --cyan: #35E6FF;
    --gold: #FFCF5C;
    --violet: #B39CD0;
    --mint: #2BE38A;
    --crimson: #FF6B6B;
    --font-head: 'Bricolage Grotesque', 'Segoe UI', sans-serif;
    --font-body: 'Inter', 'Segoe UI', sans-serif;
    --font-mono: 'Space Mono', 'Consolas', monospace;
  }}

  @page {{
    size: 1920px 1080px;
    margin: 0;
  }}

  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }}

  html, body {{
    width: 1920px;
    background: var(--bg);
    color: var(--white);
    font-family: var(--font-body);
  }}

  .slide {{
    width: 1920px;
    height: 1080px;
    background: var(--bg);
    position: relative;
    overflow: hidden;
    padding: 58px 76px 76px 76px;
    display: flex;
    flex-direction: column;
    page-break-after: always;
    break-after: page;
  }}
  .slide:last-child {{
    page-break-after: auto;
    break-after: auto;
  }}

  /* Header & Footer */
  .slide-hdr {{
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    padding-bottom: 20px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 32px;
    flex-shrink: 0;
  }}
  .slide-tag {{
    font-family: var(--font-mono);
    font-size: 18px;
    font-weight: 700;
    letter-spacing: 2.2px;
    text-transform: uppercase;
    margin-bottom: 8px;
  }}
  .slide-title {{
    font-family: var(--font-head);
    font-size: 46px;
    font-weight: 800;
    color: var(--white);
    line-height: 1.1;
    letter-spacing: -0.5px;
  }}
  .hdr-badge {{
    font-family: var(--font-mono);
    font-size: 17px;
    font-weight: 700;
    padding: 8px 18px;
    border-radius: 999px;
    border: 1.5px solid;
    background: var(--card);
    letter-spacing: 1px;
    white-space: nowrap;
  }}

  .slide-ftr {{
    position: absolute;
    left: 76px;
    right: 76px;
    bottom: 26px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-family: var(--font-mono);
    font-size: 15px;
    color: var(--muted);
    border-top: 1px solid #1E2736;
    padding-top: 12px;
  }}
  .ftr-num {{
    font-weight: 700;
    color: var(--sec);
  }}

  /* Color Utilities */
  .text-cyan {{ color: var(--cyan); }}
  .text-gold {{ color: var(--gold); }}
  .text-violet {{ color: var(--violet); }}
  .text-mint {{ color: var(--mint); }}
  .text-crimson {{ color: var(--crimson); }}
  .text-white {{ color: var(--white); }}

  .border-cyan {{ border-color: var(--cyan) !important; }}
  .border-gold {{ border-color: var(--gold) !important; }}
  .border-violet {{ border-color: var(--violet) !important; }}
  .border-mint {{ border-color: var(--mint) !important; }}
  .border-crimson {{ border-color: var(--crimson) !important; }}

  .border-l-cyan {{ border-left: 5px solid var(--cyan) !important; }}
  .border-l-gold {{ border-left: 5px solid var(--gold) !important; }}
  .border-l-violet {{ border-left: 5px solid var(--violet) !important; }}
  .border-l-mint {{ border-left: 5px solid var(--mint) !important; }}
  .border-l-crimson {{ border-left: 5px solid var(--crimson) !important; }}
  .border-l-sec {{ border-left: 5px solid var(--sec) !important; }}

  .bg-crimson-tint {{ background: #1C1318 !important; }}

  /* Cover */
  .slide-cover {{
    padding: 76px 84px;
    justify-content: center;
  }}
  .cover-grid {{
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    gap: 48px;
    align-items: center;
    height: 100%;
  }}
  .cover-kicker {{
    font-family: var(--font-mono);
    font-size: 19px;
    font-weight: 700;
    color: var(--gold);
    letter-spacing: 2.2px;
    margin-bottom: 22px;
  }}
  .cover-pill-row {{
    display: flex;
    gap: 14px;
    margin-bottom: 30px;
  }}
  .pill {{
    font-family: var(--font-mono);
    font-size: 16px;
    font-weight: 700;
    padding: 8px 18px;
    border-radius: 999px;
    border: 1.5px solid;
    letter-spacing: 1px;
  }}
  .pill-cyan {{ color: var(--cyan); border-color: var(--cyan); background: #0E232B; }}
  .pill-gold {{ color: var(--gold); border-color: var(--gold); background: #262011; }}
  .pill-mint {{ color: var(--mint); border-color: var(--mint); background: #0F261D; }}
  .cover-title {{
    font-family: var(--font-head);
    font-size: 84px;
    font-weight: 800;
    line-height: 1.04;
    letter-spacing: -1.5px;
    color: var(--white);
    margin-bottom: 24px;
  }}
  .cover-sub {{
    font-size: 30px;
    font-weight: 500;
    color: var(--cyan);
    line-height: 1.35;
    margin-bottom: 42px;
  }}
  .cover-rule {{
    width: 140px;
    height: 4px;
    background: var(--gold);
    border-radius: 4px;
    margin-bottom: 38px;
  }}
  .cover-meta {{
    display: flex;
    gap: 64px;
  }}
  .meta-label {{
    font-family: var(--font-mono);
    font-size: 14px;
    color: var(--muted);
    letter-spacing: 2px;
    margin-bottom: 6px;
  }}
  .meta-val {{
    font-size: 24px;
    font-weight: 700;
    color: var(--white);
  }}
  .meta-dim {{
    font-weight: 400;
    color: var(--sec);
    font-size: 21px;
  }}
  .cover-right {{
    height: 760px;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .cover-brand {{
    position: absolute;
    right: 76px;
    bottom: 42px;
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 10px 20px;
    border-radius: 999px;
    background: var(--card);
    border: 1px solid var(--border);
    font-family: var(--font-mono);
    font-size: 17px;
    color: var(--sec);
  }}
  .cover-brand img {{
    width: 38px;
    height: 38px;
    border-radius: 50%;
    object-fit: cover;
  }}

  /* Split Grids */
  .split-62-38 {{ display: grid; grid-template-columns: 62% 1fr; gap: 36px; flex: 1; min-height: 0; align-items: stretch; }}
  .split-60-40 {{ display: grid; grid-template-columns: 60% 1fr; gap: 36px; flex: 1; min-height: 0; align-items: stretch; }}
  .split-58-42 {{ display: grid; grid-template-columns: 58% 1fr; gap: 36px; flex: 1; min-height: 0; align-items: stretch; }}
  .split-56-44 {{ display: grid; grid-template-columns: 56% 1fr; gap: 36px; flex: 1; min-height: 0; align-items: stretch; }}
  .split-48-52 {{ display: grid; grid-template-columns: 48% 1fr; gap: 36px; flex: 1; min-height: 0; align-items: stretch; }}
  .split-46-54 {{ display: grid; grid-template-columns: 46% 1fr; gap: 34px; flex: 1; min-height: 0; align-items: stretch; }}

  .diagram-card {{
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
  }}
  .diagram-card img {{
    max-width: 100%;
    max-height: 100%;
    object-fit: contain;
    display: block;
  }}

  .stack-col {{
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 22px;
  }}

  /* Cards */
  .info-card, .formula-card, .callout-card {{
    background: var(--card);
    border: 1.5px solid var(--border);
    border-radius: 16px;
    padding: 24px 28px;
  }}
  .card-kicker {{
    font-family: var(--font-mono);
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 1.6px;
    margin-bottom: 10px;
  }}
  .card-body {{
    font-size: 23px;
    line-height: 1.45;
    color: var(--sec);
  }}
  .card-body strong {{ color: var(--white); }}
  .callout-title {{
    font-family: var(--font-head);
    font-size: 28px;
    font-weight: 800;
    color: var(--white);
    margin-bottom: 10px;
    line-height: 1.2;
  }}

  .big-eq {{
    font-family: var(--font-body);
    font-variant-numeric: tabular-nums;
    font-size: 38px;
    font-weight: 700;
    color: var(--white);
    line-height: 1.25;
  }}
  .eq-sub {{
    font-family: var(--font-body);
    font-variant-numeric: tabular-nums;
    font-size: 20px;
    font-weight: 500;
    color: var(--sec);
    margin-top: 8px;
  }}

  .mini-pair {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 18px;
  }}
  .mini-box {{
    background: var(--card);
    border: 1.5px solid var(--border);
    border-radius: 16px;
    padding: 20px 22px;
  }}
  .mini-lbl {{
    font-family: var(--font-mono);
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 1.2px;
    margin-bottom: 8px;
  }}
  .mini-val {{
    font-family: var(--font-head);
    font-size: 34px;
    font-weight: 800;
    color: var(--white);
    margin-bottom: 4px;
  }}
  .mini-sub {{
    font-family: var(--font-body);
    font-variant-numeric: tabular-nums;
    font-size: 18px;
    font-weight: 600;
    color: var(--sec);
  }}

  /* Clock Table (Slide 8) */
  .clock-table {{
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    background: var(--card);
    border: 1.5px solid var(--border);
    border-radius: 16px;
    overflow: hidden;
  }}
  .clock-table th {{
    font-family: var(--font-mono);
    font-size: 16px;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--muted);
    background: #11161F;
    padding: 18px 20px;
    text-align: left;
    border-bottom: 1.5px solid var(--border);
  }}
  .clock-table td {{
    font-size: 22px;
    padding: 20px 20px;
    color: var(--sec);
    border-bottom: 1px solid #222B39;
    font-family: var(--font-mono);
  }}
  .clock-table td:first-child {{
    font-family: var(--font-body);
    font-size: 23px;
  }}
  .clock-table tr:last-child td {{ border-bottom: none; }}
  .td-hl {{ font-weight: 700; font-size: 24px !important; }}
  .td-dim {{ color: var(--muted); font-size: 18px; font-weight: 400; }}

  /* Problem Slides */
  .problem-wrap {{
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 34px;
  }}
  .problem-box {{
    background: var(--card);
    border: 2px solid var(--violet);
    border-radius: 20px;
    padding: 40px 46px;
  }}
  .problem-text {{
    font-size: 28px;
    line-height: 1.52;
    color: var(--sec);
  }}
  .problem-text strong {{ color: var(--white); }}
  code {{
    font-family: var(--font-body);
    font-variant-numeric: tabular-nums;
    font-weight: 700;
    color: var(--cyan);
    background: #0D1821;
    padding: 2px 9px;
    border-radius: 6px;
    font-size: 0.94em;
    white-space: nowrap;
  }}

  .choices-row-5 {{
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 18px;
  }}
  .choices-grid-2x2 {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 22px;
  }}
  .choices-grid-2x3 {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
  }}
  .choice-pill, .choice-card {{
    background: var(--card);
    border: 1.5px solid var(--border);
    border-radius: 14px;
    padding: 22px 22px;
    font-family: var(--font-mono);
    font-size: 22px;
    font-weight: 700;
    color: var(--white);
    text-align: center;
  }}
  .choice-card {{
    font-family: var(--font-body);
    font-size: 26px;
    text-align: left;
    padding: 26px 32px;
  }}
  .ch-lbl {{
    color: var(--violet);
    font-family: var(--font-mono);
    margin-right: 10px;
  }}

  .const-strip {{
    display: flex;
    justify-content: space-between;
    background: #11161F;
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 18px 26px;
    font-family: var(--font-body);
    font-variant-numeric: tabular-nums;
    font-weight: 600;
    font-size: 21px;
    color: var(--sec);
  }}
  .const-strip span {{ color: var(--cyan); font-weight: 700; }}

  /* Solution Slides */
  .sol-grid {{
    display: grid;
    grid-template-columns: 1.38fr 0.82fr;
    gap: 34px;
    flex: 1;
    align-items: center;
  }}
  .sol-steps {{
    display: flex;
    flex-direction: column;
    gap: 22px;
  }}
  .step-row {{
    display: flex;
    gap: 22px;
    align-items: flex-start;
    background: var(--card);
    border: 1.5px solid var(--border);
    border-radius: 16px;
    padding: 24px 28px;
  }}
  .step-num {{
    width: 44px;
    height: 44px;
    border-radius: 12px;
    background: var(--cyan);
    color: #0D1117;
    font-family: var(--font-mono);
    font-size: 22px;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }}
  .step-txt {{
    font-size: 24px;
    line-height: 1.48;
    color: var(--sec);
  }}
  .step-txt strong {{ color: var(--white); }}
  .eq-inline {{
    display: inline-block;
    margin-top: 8px;
    font-family: var(--font-body);
    font-variant-numeric: tabular-nums;
    font-size: 25px;
    font-weight: 700;
    color: var(--cyan);
  }}

  .sol-right {{
    display: flex;
    flex-direction: column;
    gap: 24px;
  }}
  .ans-card {{
    background: #0F231C;
    border: 2px solid var(--mint);
    border-radius: 18px;
    padding: 30px 32px;
  }}
  .ans-big {{
    font-family: var(--font-head);
    font-size: 46px;
    font-weight: 800;
    color: var(--mint);
    margin: 6px 0 8px 0;
    line-height: 1.15;
  }}
  .ans-note {{
    font-family: var(--font-body);
    font-variant-numeric: tabular-nums;
    font-weight: 500;
    font-size: 20px;
    color: var(--sec);
  }}
  .takeaway-card {{
    background: #1D1A12;
    border: 1.5px solid var(--gold);
    border-radius: 18px;
    padding: 26px 30px;
  }}

  /* Timeline Bar (Slide 10) */
  .timeline-bar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: var(--card);
    border: 1.5px solid var(--border);
    border-radius: 16px;
    padding: 20px 36px;
  }}
  .tl-node {{ text-align: center; }}
  .tl-time {{ font-family: var(--font-mono); font-size: 26px; font-weight: 700; }}
  .tl-lbl {{ font-size: 18px; color: var(--sec); margin-top: 4px; }}
  .tl-star {{
    background: #0F261D;
    border: 1.5px solid var(--mint);
    border-radius: 12px;
    padding: 10px 22px;
  }}
  .tl-line {{ flex: 1; height: 3px; background: var(--border); margin: 0 22px; }}
  .tl-active {{ background: var(--mint); }}

  /* Stat Hero & Type Rows (Slides 11, 12) */
  .stat-hero {{
    background: #1C1318;
    border: 1.5px solid var(--crimson);
    border-radius: 16px;
    padding: 24px 28px;
    display: flex;
    align-items: center;
    gap: 24px;
  }}
  .stat-num {{
    font-family: var(--font-head);
    font-size: 64px;
    font-weight: 800;
    line-height: 1;
    flex-shrink: 0;
  }}
  .stat-desc {{
    font-size: 22px;
    line-height: 1.38;
    color: var(--sec);
  }}
  .type-row {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 18px 24px;
  }}
  .type-title {{
    font-family: var(--font-head);
    font-size: 27px;
    font-weight: 800;
    margin-bottom: 6px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .type-tag {{
    font-family: var(--font-mono);
    font-size: 15px;
    color: var(--muted);
    font-weight: 700;
  }}
  .type-desc {{
    font-size: 21px;
    line-height: 1.38;
    color: var(--sec);
  }}
  .type-desc strong {{ color: var(--white); }}

  /* Saros Layout (Slide 16) */
  .saros-layout {{
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 30px;
  }}
  .saros-hero {{
    background: #1A1811;
    border: 2px solid var(--gold);
    border-radius: 20px;
    padding: 36px 44px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .saros-big {{
    font-family: var(--font-head);
    font-size: 64px;
    font-weight: 800;
    color: var(--white);
    margin-top: 6px;
  }}
  .saros-pills {{
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}
  .sp-item {{
    font-family: var(--font-mono);
    font-size: 21px;
    color: var(--sec);
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 22px;
  }}
  .sp-item span {{ font-weight: 700; font-size: 24px; margin-right: 6px; }}
  .saros-bottom {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 30px;
  }}
  .saros-sub-title {{
    font-family: var(--font-head);
    font-size: 32px;
    font-weight: 800;
    color: var(--white);
  }}

  /* Cheat Sheet (Slide 19) */
  .cheat-list {{
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 20px;
  }}
  .cheat-row {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 24px 32px;
    display: grid;
    grid-template-columns: 76px 1fr 310px;
    align-items: center;
    gap: 20px;
  }}
  .cheat-idx {{
    font-family: var(--font-mono);
    font-size: 34px;
    font-weight: 700;
  }}
  .cheat-main {{
    font-size: 26px;
    color: var(--sec);
    line-height: 1.35;
  }}
  .cheat-main strong {{ color: var(--white); }}
  .cheat-note {{
    font-family: var(--font-body);
    font-variant-numeric: tabular-nums;
    font-weight: 600;
    font-size: 19px;
    color: var(--muted);
    text-align: right;
  }}

  /* Kahoot Slide (Slide 20) */
  .slide-kahoot {{
    justify-content: center;
    align-items: center;
  }}
  .kahoot-ring {{
    width: 1420px;
    border: 2px solid var(--gold);
    border-radius: 28px;
    background: var(--card);
    padding: 96px 80px;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 26px;
  }}
  .kahoot-title {{
    font-family: var(--font-head);
    font-size: 86px;
    font-weight: 800;
    color: var(--white);
    letter-spacing: -1.5px;
  }}
  .kahoot-sub {{
    font-family: var(--font-mono);
    font-size: 46px;
    font-weight: 700;
    color: var(--cyan);
    letter-spacing: 8px;
  }}
  .kahoot-pills {{
    display: flex;
    gap: 18px;
    margin-top: 22px;
  }}

  /* Supernova Slide (Slide 21) */
  .sn-grid {{
    flex: 1;
    display: grid;
    grid-template-columns: 1.25fr 0.75fr;
    gap: 54px;
    align-items: center;
  }}
  .sn-brand-row {{
    display: flex;
    align-items: center;
    gap: 26px;
    margin-bottom: 34px;
  }}
  .sn-logo {{
    width: 108px;
    height: 108px;
    border-radius: 50%;
    object-fit: cover;
    border: 2px solid var(--mint);
  }}
  .sn-name {{
    font-family: var(--font-head);
    font-size: 54px;
    font-weight: 800;
    color: var(--white);
    line-height: 1.05;
  }}
  .sn-url {{
    font-family: var(--font-mono);
    font-size: 28px;
    font-weight: 700;
    color: var(--mint);
    margin-top: 6px;
  }}
  .sn-features {{
    display: flex;
    flex-direction: column;
    gap: 20px;
  }}
  .sn-feat {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 20px 26px;
  }}
  .sn-ft-title {{
    font-family: var(--font-head);
    font-size: 26px;
    font-weight: 800;
    margin-bottom: 4px;
  }}
  .sn-ft-desc {{
    font-size: 21px;
    color: var(--sec);
    line-height: 1.38;
  }}
  .sn-right {{
    display: flex;
    justify-content: center;
    align-items: center;
  }}
  .qr-card {{
    background: var(--card);
    border: 2px solid var(--mint);
    border-radius: 24px;
    padding: 36px;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 18px;
  }}
  .qr-card img {{
    width: 340px;
    height: 340px;
    border-radius: 16px;
    background: #FFFFFF;
    padding: 12px;
  }}
  .qr-caption {{
    font-family: var(--font-mono);
    font-size: 16px;
    font-weight: 700;
    color: var(--sec);
    letter-spacing: 1.8px;
  }}
  .qr-url {{
    font-family: var(--font-mono);
    font-size: 24px;
    font-weight: 700;
    color: var(--mint);
  }}
</style>
</head>
<body>
{''.join(slides)}
</body>
</html>
"""
    return html


def export_pdf_and_previews():
    HTML_OUT.write_text(build_html(), encoding="utf-8")
    print(f"Wrote HTML: {HTML_OUT}")

    import tempfile, shutil
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    tmp_profile = tempfile.mkdtemp(prefix="chrome_pdf_")
    try:
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--disable-extensions",
            "--disable-background-networking",
            f"--user-data-dir={tmp_profile}",
            "--no-pdf-header-footer",
            "--virtual-time-budget=4000",
            f"--print-to-pdf={PDF_OUT}",
            HTML_OUT.resolve().as_uri(),
        ]
        res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=45)
        if res.returncode != 0 or not PDF_OUT.exists():
            print("Chrome failed with exit code:", res.returncode)
            sys.exit(1)
    finally:
        shutil.rmtree(tmp_profile, ignore_errors=True)
    print(f"Exported PDF: {PDF_OUT} ({PDF_OUT.stat().st_size // 1024} KB)")

    import pymupdf
    doc = pymupdf.open(str(PDF_OUT))
    print(f"PDF page count: {len(doc)}")
    # Check page dimensions and selectable text on page 1 & 2
    p0 = doc[0]
    print(f"Page 1 size (pt): {p0.rect.width:.1f} x {p0.rect.height:.1f} (aspect={p0.rect.width/p0.rect.height:.4f})")
    print(f"Page 2 selectable text chars: {len(doc[1].get_text('text'))}")

    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(dpi=110)
        out_png = PREVIEWS / f"slide_{i:02d}.png"
        pix.save(str(out_png))
    doc.close()
    print(f"Rendered {len(list(PREVIEWS.glob('slide_*.png')))} preview PNGs in {PREVIEWS}")


if __name__ == "__main__":
    export_pdf_and_previews()
