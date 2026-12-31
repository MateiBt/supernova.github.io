#!/usr/bin/env python3
"""
Builds tabara_bica_2027/deck2/deck2.html — Authentic Dark-Space 16:9 Astronomy Lecture Deck
(42 progressive-reveal slides) for Tabăra Națională „Marin Dacian Bica” 2027 (Juniori J2).

Shares exact visual DNA with Deck 1:
  - Pure black (#000000) & deep night-sky space (#050814 / #070C1E)
  - Clean modern sans-serif (Montserrat Bold titles + Inter Regular/Medium prose)
  - Real vector KaTeX equations (white & warm solar gold #FFD166)
  - Bespoke 100% Romanian inline SVGs + verified unwatermarked NASA/ESO astrophotography
  - ZERO eyebrow tags, ZERO numbered badges, ZERO slide counters, ZERO bordered UI cards.
"""

from pathlib import Path
from svgs import (
    svg_daily_delay,
    svg_lunar_ellipse,
    svg_orbital_tilt,
    svg_line_of_nodes,
    svg_synodic_month,
    svg_angular_coincidence,
    svg_half_lit_moon,
    svg_moon_phases_diagram,
    svg_clock_method,
    svg_dc_mnemonic,
    svg_app2_clock,
    svg_synchronous_rotation,
    svg_libration_long,
    svg_libration_lat,
    svg_eclipse_seasons,
    svg_solar_eclipse_geometry,
    svg_app3_umbra_triangles,
    svg_lunar_eclipse_geometry,
    svg_lunar_eclipse_types,
    svg_saros_shift,
    svg_app4_earth_umbra,
)

OUT_HTML = Path(__file__).parent / "deck2.html"


def svg_libration_moon_overlay() -> str:
    """Slide 24: Subtle Romanian directional arrows overlaid around the NASA LRO Full Moon."""
    return '''<svg class="libration-overlay" viewBox="0 0 680 680" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Direcțiile de librație în longitudine și latitudine">
  <defs>
    <marker id="arrG24" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FFD166"/>
    </marker>
    <marker id="arrS24" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#5CB8FF"/>
    </marker>
  </defs>
  <!-- Horizontal (Longitude ±7,9°) curved arrow above/below center -->
  <path d="M 105,340 L 42,340" stroke="#FFD166" stroke-width="3.2" marker-end="url(#arrG24)"/>
  <path d="M 575,340 L 638,340" stroke="#FFD166" stroke-width="3.2" marker-end="url(#arrG24)"/>
  <text x="646" y="316" text-anchor="end" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#FFD166" stroke="#000000" stroke-width="4" paint-order="stroke">Est–Vest</text>
  <text x="646" y="378" text-anchor="end" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="#FFD166" stroke="#000000" stroke-width="4" paint-order="stroke">±7,9°</text>

  <!-- Vertical (Latitude ±6,7°) arrows top/bottom -->
  <path d="M 340,104 L 340,42" stroke="#5CB8FF" stroke-width="3.2" marker-end="url(#arrS24)"/>
  <path d="M 340,576 L 340,638" stroke="#5CB8FF" stroke-width="3.2" marker-end="url(#arrS24)"/>
  <text x="360" y="64" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#5CB8FF" stroke="#000000" stroke-width="4" paint-order="stroke">Nord–Sud (±6,7°)</text>
</svg>'''


def solar_trio_strip(active: str) -> str:
    """
    Slides 28, 29, 30: Anchored horizontal strip of real NASA/Wikimedia solar eclipse photos
    on pure #000000 black, highlighting 'partial', 'annular', or 'total'.
    """
    items = [
        ("partial", "photos/solar_partial.jpg", "Eclipsă parțială", "Observatorul în penumbră"),
        ("annular", "photos/solar_annular.jpg", "Eclipsă inelară",  "Lună spre apogeu · antiumbră"),
        ("total",   "photos/solar_total.jpg",   "Eclipsă totală",   "Lună spre perigeu · umbră totală"),
    ]
    cols = []
    for key, src, title, sub in items:
        is_on = (key == active)
        cls = "trio-item trio-active" if is_on else "trio-item trio-dim"
        tcol = "gold" if is_on else "muted"
        cols.append(f'''
      <figure class="{cls}">
        <img src="{src}" alt="{title}"/>
        <div class="trio-label {tcol}">{title}</div>
        <div class="trio-sub">{sub}</div>
      </figure>''')
    return f'<div class="solar-trio">{"".join(cols)}</div>'


def build_html() -> str:
    slides = []

    # ------------------------------------------------------------------
    # 01. COVER — Real ESO La Silla Total Solar Eclipse 2019 (exact Deck 1 DNA)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide slide-cover" id="slide-01">
    <img class="cover-bg" src="photos/cover_la_silla_baked.jpg" alt="Eclipsă totală de Soare deasupra Observatorului La Silla — ESO"/>
    <div class="cover-body">
      <div class="cover-context">ASTRONOMIE &middot; TABĂRA NAȚIONALĂ „MARIN DACIAN BICA” (JUNIORI J2)</div>
      <h1 class="cover-h1">Sistemul Soare–Pământ–Lună.<br/>Faze și Eclipse</h1>
      <p class="cover-topics">Mișcarea Lunii față de Pământ &middot; Configurațiile și fazele Lunii &middot; Rotația proprie și librațiile &middot; Eclipse de Soare și de Lună</p>
      <div class="cover-author">MATEI BUTNARU</div>
    </div>
    <div class="credit-corner">Foto: P. Horálek / ESO (Observatorul La Silla, 2 iulie 2019)</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 02. MIȘCAREA APARENTĂ A LUNII (Progressive 1/2)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-02">
    <h2 class="h2">Mișcarea aparentă a Lunii pe bolta cerească</h2>
    <div class="split-text-photo-wide">
      <div class="prose">
        <p>Observațiile făcute din același loc de pe Pământ, în nopți consecutive, arată că Luna nu rămâne fixă printre stele: ea se deplasează rapid pe bolta cerească în <strong>sens direct</strong> (de la <strong class="sky">Vest spre Est</strong>).</p>
        <p>Într-o singură zi, Luna parcurge printre stelele fixe aproximativ <strong class="gold">$13{,}2^\\circ$</strong> — adică mai mult de $25$ de diametre lunare, sau puțin peste un diametru propriu în fiecare oră!</p>
        <p>Traiectoria sa aparentă rămâne întotdeauna aproape de ecliptică, traversând exclusiv <strong>constelațiile zodiacale</strong>.</p>
      </div>
      <figure class="photo-col-blend">
        <img class="photo-fade-edges" src="photos/eso_moonset_baked.jpg" alt="Apusul Lunii Pline deasupra munților Atacama — ESO"/>
        <figcaption>Apusul Lunii Pline văzut de la Observatorul Paranal (Atacama) &middot; Foto: G. Hüdepohl / ESO</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 03. ÎNTÂRZIEREA ZILNICĂ A RĂSĂRITULUI LUNII (Progressive 2/2)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-03">
    <h2 class="h2">De ce răsare Luna cu ~50 de minute mai târziu în fiecare zi?</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_daily_delay()}
      </div>
      <div class="prose">
        <p>În fiecare noapte observăm că atât <strong>punctele de răsărit și de apus</strong> ale Lunii, cât și ora la care apare deasupra orizontului se schimbă treptat.</p>
        <p>În timp ce Pământul face o rotație completă față de Soare <span class="nw">($24\\,\\text{{h}}$),</span> Luna avansează pe orbită spre Est cu aproximativ <strong class="gold">$12{{,}}2^\\circ$</strong> față de direcția Soarelui.</p>
        <p>Cum Pământul se rotește cu $15^\\circ/\\text{{oră}}$ ($1^\\circ$ în $4$ minute), el are nevoie de încă aproximativ <strong class="gold">50 de minute</strong> pentru a „prinde din urmă” Luna la orizont:</p>
        <div class="eq-hero-left">$$\\Delta t_{{\\text{{zilnic}}}} \\approx \\frac{{24\\,\\text{{h}}}}{{29{{,}}53\\,\\text{{zile}}}} \\approx 49\\,\\text{{min}} \\approx 50\\,\\text{{min/zi}}$$</div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 04. MIȘCAREA REALĂ A LUNII (Progressive 1/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-04">
    <h2 class="h2">Mișcarea reală a Lunii în spațiu</h2>
    <div class="split-text-vis">
      <div class="prose">
        <p>Descrierea exactă a mișcării Lunii este una dintre cele mai dificile probleme ale mecanicii cerești: asupra ei acționează simultan gravitația Pământului și a Soarelui (<em>problema celor trei corpuri</em>), la care se adaugă influențele celorlalte planete (<em>perturbații</em>).</p>
        <p>Într-o <strong>primă aproximație</strong>, considerăm însă că mișcarea Lunii față de Pământ este guvernată de atracția gravitațională a Pământului.</p>
        <p>În acord cu Legea I a lui Kepler, orbita Lunii este o <strong class="sky">elipsă</strong>, având Pământul situat într-unul dintre focare ($F_1$), cu punctele extreme numite <strong class="gold">perigeu</strong> și <strong class="sky">apogeu</strong>.</p>
      </div>
      <div class="vis-box">
        {svg_lunar_ellipse()}
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 05. ÎNCLINAREA ORBITEI LUNII (5,145°) (Progressive 2/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-05">
    <h2 class="h2">Înclinarea orbitei Lunii față de ecliptică</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_orbital_tilt()}
      </div>
      <div class="prose">
        <p>Planul în care Luna orbitează Pământul <strong>nu coincide</strong> cu planul eclipticii (planul orbitei Pământului în jurul Soarelui).</p>
        <p>Cele două plane formează un unghi mediu de <strong class="gold">$i = 5{{,}}145^\\circ$</strong> (valoare care oscilează ușor în timp, între $5{{,}}0^\\circ$ și $5{{,}}3^\\circ$, din cauza perturbațiilor solare).</p>
        <p>Deși $5^\\circ$ pare un unghi mic, el este de aproape <strong>zece ori mai mare</strong> decât diametrul aparent al Soarelui sau al Lunii ($0{{,}}5^\\circ$) — de aceea, în majoritatea lunilor, Luna trece pe deasupra sau pe dedesubtul liniei Soare–Pământ fără să producă eclipse.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 06. LINIA NODURILOR LUNARE (Progressive 3/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-06">
    <h2 class="h2">Linia nodurilor lunare</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_line_of_nodes()}
      </div>
      <div class="prose">
        <p>Intersecția planului orbitei Lunii cu planul eclipticii este o dreaptă care trece prin Pământ și se numește <strong>linia nodurilor lunare</strong>.</p>
        <p>Ea unește cele două puncte în care orbita Lunii străbate ecliptica:</p>
        <p><strong class="gold">Nodul ascendent ($\\Omega$):</strong> punctul în care Luna trece din emisfera sudică spre emisfera nordică a eclipticii.</p>
        <p><strong>Nodul descendent ($\\mho$):</strong> punctul în care Luna coboară din nord spre sud.</p>
        <p class="muted">Doar atunci când o Lună Nouă sau o Lună Plină are loc aproape de unul dintre aceste două noduri pot apărea eclipsele!</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 07. CARACTERISTICILE ORBITEI LUNII — DIMENSIUNE & EXCENTRICITATE (Progressive 1/3)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-07">
    <h2 class="h2">Caracteristicile orbitei Lunii în jurul Pământului</h2>
    <div class="split-text-photo">
      <div class="prose">
        <div class="param-block">
          <div class="param-label sky">Semiaxa mare</div>
          <div class="param-val">$$a = 384\\,399\\,\\text{km}$$</div>
          <p class="param-desc">Distanța medie Pământ–Lună (aproximativ $60$ de raze terestre; lumina o parcurge în $1{,}28\\,\\text{s}$).</p>
        </div>
        <div class="param-block">
          <div class="param-label gold">Excentricitatea</div>
          <div class="param-val">$$e = 0{,}0549$$</div>
          <p class="param-desc">Distanța reală variază lunar cu peste $42\\,000\\,\\text{km}$ între perigeu și apogeu:</p>
          <div class="eq-white-left eq-sub">$$r_p = a(1 - e) \\approx 363\\,300\\,\\text{km}, \\qquad r_a = a(1 + e) \\approx 405\\,500\\,\\text{km}$$</div>
        </div>
      </div>
      <figure class="photo-col-center">
        <img class="photo-space-globe" src="photos/lro_full_moon.jpg" alt="Luna Plină fotografiată de sonda NASA LRO"/>
        <figcaption>Fața vizibilă a Lunii &middot; Mozaic NASA / GSFC / Lunar Reconnaissance Orbiter (LRO)</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 08. CARACTERISTICILE ORBITEI LUNII — PERIOADA SIDERALĂ & SINODICĂ (Progressive 2/3)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-08">
    <h2 class="h2">Caracteristicile orbitei Lunii: Cele două perioade</h2>
    <div class="split-text-photo">
      <div class="prose">
        <p class="muted param-recap">$a = 384\\,399\\,\\text{km}$ &nbsp;&middot;&nbsp; $e = 0{,}0549$ &nbsp;&middot;&nbsp; $r_p \\approx 363\\,300\\,\\text{km}$ &nbsp;&middot;&nbsp; $r_a \\approx 405\\,500\\,\\text{km}$</p>
        <div class="param-block">
          <div class="param-label sky">Perioada siderală (luna siderală)</div>
          <div class="param-val">$$T_{\\text{sid}} = 27{,}32\\,\\text{zile}$$</div>
          <p class="param-desc">Timpul real în care Luna efectuează o rotație completă ($360^\\circ$) în jurul Pământului, raportat la stelele fixe.</p>
        </div>
        <div class="param-block">
          <div class="param-label gold">Perioada sinodică (lunație)</div>
          <div class="param-val">$$T_{\\text{sin}} = 29{,}53\\,\\text{zile}$$</div>
          <p class="param-desc">Intervalul dintre două faze identice consecutive (de exemplu, de la o Lună Plină la următoarea).</p>
        </div>
      </div>
      <figure class="photo-col-center">
        <img class="photo-space-globe" src="photos/lro_full_moon.jpg" alt="Luna Plină fotografiată de sonda NASA LRO"/>
        <figcaption>Fața vizibilă a Lunii &middot; Mozaic NASA / GSFC / Lunar Reconnaissance Orbiter (LRO)</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 09. DE CE 29,53 ZILE ȘI NU 27,32 ZILE? (Progressive 3/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-09">
    <h2 class="h2">De ce durează luna sinodică 29,53 zile, nu 27,32 zile?</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_synodic_month()}
      </div>
      <div class="prose">
        <p>După <strong class="sky">$27{{,}}32$ zile</strong>, Luna a revenit exact în aceeași direcție față de stelele îndepărtate — dar în acest timp Pământul nu a stat pe loc, ci a avansat cu <strong>$\\approx 27^\\circ$</strong> pe orbita sa în jurul Soarelui.</p>
        <p>Pentru a reveni exact pe linia Soare–Pământ (din nou <em>Lună Nouă</em>), Luna trebuie să mai parcurgă încă $\\approx 27^\\circ$ pe orbită, ceea ce adaugă <strong class="gold">$2{{,}}21$ zile</strong>.</p>
        <p>Aplicând relația vitezelor unghiulare (identică cu cea din lecția despre planete):</p>
        <div class="eq-hero-left">$$\\frac{{1}}{{T_{{\\text{{sin}}}}}} = \\frac{{1}}{{T_{{\\text{{sid}}}}}} - \\frac{{1}}{{T_\\oplus}} = \\frac{{1}}{{27{{,}}32}} - \\frac{{1}}{{365{{,}}26}} \\implies T_{{\\text{{sin}}}} \\approx 29{{,}}53\\,\\text{{zile}}$$</div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 10. MAREA COINCIDENȚĂ A DIAMETRELOR UNGHIULARE
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-10">
    <h2 class="h2">Marea coincidență cosmică: diametrele unghiulare</h2>
    <div class="top-vis-mid">
      {svg_angular_coincidence()}
    </div>
    <div class="bottom-formula-split">
      <div class="prose-compact">
        <p>Soarele are diametrul fizic de aproximativ <strong class="gold">$400\\times$</strong> mai mare decât Luna — dar se află și de aproximativ <strong class="gold">$400\\times$</strong> mai departe de Pământ. Din triunghiurile asemenea, ambele subîntind aproape exact același unghi pe cer ($\\approx 0{{,}}5^\\circ$).</p>
        <p class="muted" style="margin-top: 14px;">La perigeu Luna pare ușor mai mare decât Soarele ($32{{,}}9'$ față de $32'$), iar la apogeu ușor mai mică ($29{{,}}5'$) — tocmai aceasta face posibile atât eclipsele totale, cât și cele inelare!</p>
      </div>
      <div class="eq-stack-right">
        <div class="eq-gold-inline">$$\\theta_{{\\text{{L}}}} \\approx \\frac{{D_{{\\text{{L}}}}}}{{a}} \\approx 0{{,}}52^\\circ \\; (31')$$</div>
        <div class="eq-white-inline">$$\\theta_\\odot \\approx \\frac{{D_\\odot}}{{D_\\oplus}} \\approx 0{{,}}53^\\circ \\; (32')$$</div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 11. APLICAȚIA 1 — STATEMENT (NO SPOILERS!)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-11">
    <h2 class="h2">Aplicația 1 — Ciclul fazelor unei luni pe o exoplanetă</h2>
    <div class="problem-center-wrap">
      <p class="lead-p">Consideră un sistem format dintr-o stea, o planetă și satelitul ei natural (o lună). Perioada de rotație a planetei în jurul propriei axe este de <strong>$2$ zile</strong>. Perioada de revoluție a satelitului în jurul planetei este <strong>$42$ de zile</strong>, iar perioada de revoluție a planetei în jurul stelei este <strong>$420$ de zile</strong>.</p>
      <p class="question-highlight">Presupunând că toate mișcările de rotație și de revoluție au loc în același sens (direct), care este durata unui ciclu complet al fazelor lunii văzut de pe planetă?</p>
      <ul class="choices-clean choices-horiz-5">
        <li>(a) &nbsp;$42{,}1\\,\\text{zile}$</li>
        <li>(b) &nbsp;$44{,}3\\,\\text{zile}$</li>
        <li>(c) &nbsp;$46{,}7\\,\\text{zile}$</li>
        <li>(d) &nbsp;$50{,}5\\,\\text{zile}$</li>
        <li>(e) &nbsp;$53{,}1\\,\\text{zile}$</li>
      </ul>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide &middot; USAAAO 2024, Q16</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 12. APLICAȚIA 1 — REZOLVARE
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-12">
    <h2 class="h2">Rezolvare — Aplicația 1</h2>
    <div class="sol-flow">
      <p>Durata ciclului complet al fazelor lunii (intervalul dintre două faze identice, de exemplu două Luni Pline) este <strong>perioada sinodică</strong> $T_{\\text{sin}}$ a satelitului. Cum revoluția lunii ($T_{\\text{sid}} = 42\\,\\text{zile}$) și a planetei ($T_p = 420\\,\\text{zile}$) au același sens:</p>
      <div class="eq-white-center">$$\\frac{1}{T_{\\text{sin}}} = \\frac{1}{T_{\\text{sid}}} - \\frac{1}{T_p} = \\frac{1}{42} - \\frac{1}{420} = \\frac{10 - 1}{420} = \\frac{9}{420}\\,\\text{zile}^{-1}$$</div>
      <div class="eq-gold-center">$$T_{\\text{sin}} = \\frac{420}{9} = 46{,}67\\,\\text{zile} \\approx \\mathbf{46{,}7\\,\\text{zile}} \\quad\\longrightarrow\\quad \\text{varianta (c)}$$</div>
      <div class="sol-notes">
        <p><strong>De ce nu a intrat în calcul perioada de rotație a planetei ($2\\,\\text{zile}$)?</strong> Rotația planetei în jurul propriei axe determină durata zilei și a nopții, dar <em>nu modifică</em> geometria relativă dintre stea, planetă și satelit — deci nu influențează ritmul fazelor lunii.</p>
        <p class="muted">Verificare intuitivă: planeta parcurge exact $1/10$ din orbita sa ($36^\\circ$) cât timp satelitul face o rotație siderală, deci luna sinodică trebuie să fie cu puțin peste $10\\%$ mai lungă decât $42$ de zile ($42 \\times 1{,}11 \\approx 46{,}7$).</p>
      </div>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide &middot; USAAAO 2024, Q16</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 13. CUM IAU NAȘTERE FAZELE LUNII? (Deep-space transition)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-deep" id="slide-13">
    <h2 class="h2">Cum iau naștere fazele Lunii?</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_half_lit_moon()}
      </div>
      <div class="prose">
        <p>Luna nu emite lumină proprie; ea strălucește doar reflectând lumina primită de la Soare.</p>
        <p>În absolut orice moment, Soarele iluminează exact <strong class="gold">jumătate</strong> din suprafața Lunii — emisfera orientată spre Soare — în timp ce cealaltă jumătate este în întuneric (noapte lunară).</p>
        <p>Pe măsură ce Luna se deplasează în jurul Pământului, noi privim această emisferă iluminată sub <strong class="sky">unghiuri diferite</strong>. Așa apar fazele Lunii — <strong>niciodată</strong> din cauza umbrei Pământului!</p>
        <p class="muted">Umbra Pământului intervine exclusiv în momentele rare ale eclipselor de Lună.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 14. CONFIGURAȚII ȘI FAZE — CONJUNCȚIA / LUNĂ NOUĂ (Progressive 1/4)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-14">
    <h2 class="h2">Configurațiile și fazele Lunii: Conjuncția</h2>
    <div class="phases-vis">
      {svg_moon_phases_diagram(stage=1)}
    </div>
    <div class="phases-text">
      <p><strong class="gold">Conjuncția ($0^\\circ$) — Lună Nouă:</strong> Luna se află între Soare și Pământ (pe aceeași direcție cu Soarele). Emisfera iluminată este îndreptată în întregime spre Soare, iar spre noi rămâne fața întunecată — Luna nu este vizibilă pe cer.</p>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 15. CONFIGURAȚII ȘI FAZE — OPOZIȚIA / LUNĂ PLINĂ (Progressive 2/4)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-15">
    <h2 class="h2">Configurațiile și fazele Lunii: Opoziția</h2>
    <div class="phases-vis">
      {svg_moon_phases_diagram(stage=2)}
    </div>
    <div class="phases-text">
      <p><strong class="gold">Opoziția ($180^\\circ$) — Lună Plină:</strong> Pământul se află între Soare și Lună. De pe Pământ privim direct întreaga emisferă iluminată de Soare; Luna răsare la apusul Soarelui și rămâne vizibilă pe cer <strong>toată noaptea</strong>.</p>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 16. CONFIGURAȚII ȘI FAZE — PĂTRARELE (Progressive 3/4)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-16">
    <h2 class="h2">Configurațiile și fazele Lunii: Pătrarele</h2>
    <div class="phases-vis">
      {svg_moon_phases_diagram(stage=3)}
    </div>
    <div class="phases-text">
      <p><strong class="sky">Pătrarele ($90^\\circ$ și $270^\\circ$):</strong> direcțiile de la Pământ spre Soare și spre Lună formează un unghi drept; vedem iluminată exact jumătate din discul lunar. La <strong>Primul Pătrar</strong> ($90^\\circ$) Luna este vizibilă seara, iar la <strong>Ultimul Pătrar</strong> ($270^\\circ$) în a doua jumătate a nopții și dimineața.</p>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 17. CONFIGURAȚII ȘI FAZE — OCTANȚII ȘI CICLUL COMPLET (Progressive 4/4)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-17">
    <h2 class="h2">Configurațiile și fazele Lunii: Octanții și ciclul complet</h2>
    <div class="phases-vis">
      {svg_moon_phases_diagram(stage=4)}
    </div>
    <div class="phases-text">
      <p><strong class="gold">Octanții ($45^\\circ, 135^\\circ, 225^\\circ, 315^\\circ$):</strong> pozițiile intermediare dau fazele de <strong>seceră</strong> (mai puțin de jumătate luminat) și <strong>giboasă</strong> (mai mult de jumătate luminat), crescătoare spre Lună Plină și descrescătoare spre Lună Nouă.</p>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 18. METODA CEASULUI — CUM AFLI RAPID ORELE LUNII (Progressive 1/2)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-18">
    <h2 class="h2">Metoda ceasului: răsărit, culminație și apus</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_clock_method()}
      </div>
      <div class="prose">
        <p>Nu trebuie să memorezi mecanic orele de vizibilitate — le poți citi în 5 secunde transformând Pământul într-un <strong>ceas de 24 de ore</strong>:</p>
        <p>Punctul de pe Pământ îndreptat spre Soare indică mereu <strong class="gold">12:00</strong> (amiaza). Rotind în sens direct (trigonometric): <strong class="sky">18:00</strong> (apus), <strong>00:00</strong> (miezul nopții), <strong>06:00</strong> (răsărit).</p>
        <p><strong>Regula de aur:</strong> o fază a Lunii <strong>culminează</strong> (trece la Sud, cel mai sus pe cer) exact la ora din dreptul ei, <strong>răsare</strong> cu ~6 ore mai devreme și <strong>apune</strong> cu ~6 ore mai târziu!</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 19. TABELUL ORELOR + REGULA "LUNA MINTE" (Progressive 2/2)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-19">
    <h2 class="h2">Orele fazelor principale și regula „Luna minte”</h2>
    <div class="split-table-mnem">
      <div class="table-col">
        <table class="clean-table">
          <thead>
            <tr>
              <th>Faza Lunii</th>
              <th>Elongație</th>
              <th>Răsare</th>
              <th>Culminează</th>
              <th>Apune</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong class="gold">Lună Nouă</strong></td>
              <td>$0^\\circ$</td>
              <td>06:00</td>
              <td><strong>12:00</strong></td>
              <td>18:00</td>
            </tr>
            <tr>
              <td><strong class="sky">Primul Pătrar</strong></td>
              <td>$90^\\circ$ E</td>
              <td>12:00</td>
              <td><strong>18:00</strong></td>
              <td>00:00</td>
            </tr>
            <tr>
              <td><strong>Lună Plină</strong></td>
              <td>$180^\\circ$</td>
              <td>18:00</td>
              <td><strong>00:00</strong></td>
              <td>06:00</td>
            </tr>
            <tr>
              <td><strong class="muted">Ultimul Pătrar</strong></td>
              <td>$270^\\circ$ ($90^\\circ$ V)</td>
              <td>00:00</td>
              <td><strong>06:00</strong></td>
              <td>12:00</td>
            </tr>
          </tbody>
        </table>
        <p class="table-note">Orele sunt ore locale solare aproximative (fără ora de vară); fiecare $+15^\\circ$ spre Est adaugă exact $+1$ oră.</p>
      </div>
      <div class="mnem-col">
        <h3 class="h3-sky" style="margin-bottom: 14px;">Trucul vizual în emisfera nordică</h3>
        <div class="mnem-vis">
          {svg_dc_mnemonic()}
        </div>
        <p class="mnem-desc"><strong>„Luna minte!”</strong> Când discul luminos are forma literei <strong class="sky">D</strong>, Luna <em>crește</em> (nu descrește); când are forma literei <strong class="gold">C</strong>, Luna <em>descrește</em> (nu crește).</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 20. APLICAȚIA 2 — STATEMENT (NO SPOILERS!)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-20">
    <h2 class="h2">Aplicația 2 — Faza Lunii din ora culminației superioare</h2>
    <div class="problem-center-wrap">
      <p class="lead-p">Într-o seară senină, observi că Luna trece la <strong>culminația superioară</strong> (traversează meridianul local, atingând înălțimea maximă deasupra orizontului sudic) exact la ora locală solară <strong>20:00</strong> (8 seara).</p>
      <p class="question-highlight">În ce fază se află Luna în acea seară?</p>
      <ul class="choices-clean choices-2x2">
        <li>(a) &nbsp;Giboasă descrescătoare</li>
        <li>(b) &nbsp;Seceră descrescătoare</li>
        <li>(c) &nbsp;Giboasă crescătoare</li>
        <li>(d) &nbsp;Seceră crescătoare</li>
      </ul>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide &middot; USAAAO NAO 2014, Q3</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 21. APLICAȚIA 2 — REZOLVARE
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-21">
    <h2 class="h2">Rezolvare — Aplicația 2</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_app2_clock()}
      </div>
      <div class="prose">
        <p>Folosim <strong>metoda ceasului</strong>: Soarele culminează la ora locală solară <strong>12:00</strong>.</p>
        <p>Luna culminează la ora <strong class="gold">20:00</strong> — adică cu <strong>8 ore după Soare</strong>, ceea ce corespunde unei elongații de $8 \\times 15^\\circ = 120^\\circ$ spre Est față de Soare.</p>
        <p>Comparăm cu orele de culminație ale fazelor principale:</p>
        <div class="eq-white-left eq-sub">$$\\underbrace{{18:00}}_{{\\text{{Primul Pătrar }} (90^\\circ)}} \\; < \\; \\mathbf{{20:00}} \\; < \\; \\underbrace{{00:00}}_{{\\text{{Lună Plină }} (180^\\circ)}}$$</div>
        <p>Aflată între Primul Pătrar și Lună Plină, Luna este în faza de <strong class="gold">giboasă crescătoare</strong> &rarr; <strong>varianta (c)</strong>.</p>
      </div>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide &middot; USAAAO NAO 2014, Q3</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 22. ROTAȚIA PROPRIE A LUNII — ACEEAȘI FAȚĂ (Progressive 1/4)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-22">
    <h2 class="h2">Rotația proprie a Lunii: De ce vedem aceeași față?</h2>
    <div class="split-text-photo">
      <div class="prose">
        <p>Observațiile astronomice arată că mările lunare și craterele nu își schimbă poziția față de centrul discului lunar: satelitul nostru îi prezintă Pământului permanent <strong>aceeași emisferă</strong> (<em>fața vizibilă</em>).</p>
        <p><strong class="gold">Atenție la o confuzie foarte frecventă:</strong> acest lucru <strong>nu</strong> înseamnă că Luna nu se rotește în jurul axei sale!</p>
        <p>Dimpotrivă, dacă Luna <em>nu</em> s-ar roti deloc față de stele, pe parcursul unei luni am vedea succesiv toate părțile ei — inclusiv fața îndepărtată.</p>
      </div>
      <figure class="photo-col-center">
        <img class="photo-space-globe" src="photos/lro_full_moon.jpg" alt="Fața vizibilă a Lunii — NASA LRO"/>
        <figcaption>Aceleași formațiuni (Marea Liniștii, craterul Tycho) rămân orientate spre Pământ &middot; NASA / LRO</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 23. ROTAȚIA SINCRONĂ (Progressive 2/4)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-23">
    <h2 class="h2">Rotația sincronă a Lunii</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_synchronous_rotation()}
      </div>
      <div class="prose">
        <p>Ca urmare a interacțiunii gravitaționale (mareice) cu Pământul, mișcarea de rotație proprie a Lunii s-a <strong>sincronizat</strong> exact cu mișcarea sa de revoluție orbitală:</p>
        <div class="eq-hero-left">$$T_{{\\text{{rotație}}}} = T_{{\\text{{revoluție}}}} = 27{{,}}32\\,\\text{{zile}}$$</div>
        <p>În intervalul în care Luna parcurge un sfert de orbită ($90^\\circ$), ea se rotește exact cu $90^\\circ$ în jurul propriei axe — menținând permanent aceeași emisferă îndreptată spre noi.</p>
        <p class="muted">Atenție: „fața nevăzută” a Lunii nu este mereu întunecată! La Lună Nouă, tocmai fața nevăzută de pe Pământ este complet iluminată de Soare.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 24. LIBRAȚIILE LUNII — INTRODUCERE (~59-60% VIZIBIL) (Progressive 3/4)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-24">
    <h2 class="h2">Librațiile Lunii: De ce vedem ~59% din suprafață?</h2>
    <div class="split-text-photo">
      <div class="prose">
        <p>Geometric, într-un singur moment putem observa cel mult <strong>50%</strong> din suprafața unei sfere (o emisferă).</p>
        <p>Totuși, urmărind Luna pe parcursul mai multor luni, astronomii au constatat că putem explora de pe Pământ aproximativ <strong class="gold">59–60%</strong> din suprafața lunară!</p>
        <p>Fenomenul poartă numele de <strong class="sky">librații</strong> (balansuri aparente) ale Lunii: discul lunar pare să se clatine ușor atât de la Est la Vest, cât și de la Nord la Sud, lăsându-ne să „tragem cu ochiul” dincolo de marginile feței vizibile.</p>
      </div>
      <figure class="photo-col-center">
        <div class="libration-stage">
          <img class="photo-space-globe" src="photos/lro_full_moon.jpg" alt="Luna Plină cu direcțiile de librație"/>
          {svg_libration_moon_overlay()}
        </div>
        <figcaption>Balansul aparent în longitudine ($\\pm 7{{,}}9^\\circ$) și latitudine ($\\pm 6{{,}}7^\\circ$) &middot; Imagine de bază: NASA / LRO</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 25. LIBRAȚIA ÎN LONGITUDINE ȘI LIBRAȚIA ÎN LATITUDINE (Progressive 4/4)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-25">
    <h2 class="h2">Librația în longitudine și librația în latitudine</h2>
    <div class="two-col-vis">
      <div class="col-vis-block">
        <h3 class="h3-gold">Librația în longitudine ($\\pm 7{{,}}9^\\circ$)</h3>
        <div class="mini-vis">{svg_libration_long()}</div>
        <p>Luna se rotește în jurul propriei axe cu viteză unghiulară <strong>uniformă</strong>, dar se mișcă pe elipsă cu viteză <strong>neuniformă</strong> (Legea a II-a a lui Kepler: mai repede la perigeu, mai încet la apogeu). Astfel, cele două mișcări se decalează ușor, expunând fâșii suplimentare la Est și la Vest.</p>
      </div>
      <div class="col-vis-block">
        <h3 class="h3-sky">Librația în latitudine ($\\pm 6{{,}}7^\\circ$)</h3>
        <div class="mini-vis">{svg_libration_lat()}</div>
        <p>Axa de rotație a Lunii este înclinată cu <strong class="sky">$6{{,}}68^\\circ$</strong> față de perpendiculara pe planul orbitei și își păstrează orientarea fixă în spațiu. Într-o jumătate de lună vedem ușor peste Polul Nord lunar, iar în cealaltă jumătate peste Polul Sud.</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 26. DE CE NU AVEM ECLIPSE ÎN FIECARE LUNĂ? (Deep-space transition)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-deep" id="slide-26">
    <h2 class="h2">De ce nu avem eclipse în fiecare lună?</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_eclipse_seasons()}
      </div>
      <div class="prose">
        <p>Dacă orbita Lunii ar fi în același plan cu ecliptica, am avea o eclipsă de Soare la fiecare Lună Nouă și o eclipsă de Lună la fiecare Lună Plină.</p>
        <p>Din cauza înclinării de <strong class="sky">$5{{,}}145^\\circ$</strong>, pentru a se produce o eclipsă trebuie îndeplinite <strong>simultan două condiții</strong>:</p>
        <p><strong class="gold">1. Faza potrivită:</strong> <em>Lună Nouă</em> (pentru eclipsă de Soare) sau <em>Lună Plină</em> (pentru eclipsă de Lună).</p>
        <p><strong class="gold">2. Apropierea de un nod:</strong> linia nodurilor trebuie să fie îndreptată spre Soare — ceea ce se întâmplă de aproximativ <strong>2 ori pe an</strong> (<em>sezoane de eclipse</em>, la ~173,3 zile interval).</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 27. OCULTAȚII ȘI GEOMETRIA ECLIPSEI DE SOARE (Progressive 1/4)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-27">
    <h2 class="h2">Ocultații și geometria eclipsei de Soare</h2>
    <div class="top-vis-mid">
      {svg_solar_eclipse_geometry()}
    </div>
    <div class="bottom-prose-2col">
      <p>Când Luna, deplasându-se pe cer, trece prin fața unei stele sau a unei planete și o acoperă temporar, fenomenul se numește <strong>ocultație</strong>. Cronometrarea exactă a ocultațiilor ajută la studiul orbitei și al reliefului marginii Lunii.</p>
      <p><strong>Eclipsa de Soare</strong> este ocultația Soarelui de către Lună (doar la <strong class="gold">Lună Nouă</strong>). Observatorii din <strong>penumbră</strong> văd o eclipsă parțială, iar cei aflați în vârful îngust al <strong>conului de umbră</strong> văd o eclipsă totală.</p>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 28. TIPURI DE ECLIPSE DE SOARE — PARȚIALĂ (Progressive 2/4)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-28">
    <h2 class="h2">Tipuri de eclipse de Soare: Eclipsa parțială</h2>
    {solar_trio_strip("partial")}
    <div class="trio-explain">
      <p><strong class="gold">Eclipsa de Soare parțială</strong> se produce atunci când Luna se interpune între Soare și Pământ, dar acoperă doar o parte din discul solar. Observatorul se află în zona de <strong>penumbră</strong> a Lunii (sau axa conului de umbră trece pe lângă Pământ).</p>
      <p class="muted">Atenție: în timpul oricărei faze parțiale sau inelare, observarea Soarelui se face exclusiv prin filtre solare certificate!</p>
    </div>
    <div class="source-quiet">Imagini: NASA Langley (2024) &middot; Wikimedia Commons (CC BY-SA 3.0) &middot; NASA Glenn / J. Salkin (2024)</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 29. TIPURI DE ECLIPSE DE SOARE — INELARĂ (Progressive 3/4)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-29">
    <h2 class="h2">Tipuri de eclipse de Soare: Eclipsa inelară</h2>
    {solar_trio_strip("annular")}
    <div class="trio-explain">
      <p><strong class="gold">Eclipsa de Soare inelară</strong> apare atunci când Luna se află aproape de <strong>apogeu</strong> ($r_a \\approx 405\\,500\\,\\text{{km}}$), având un diametru aparent mai mic decât al Soarelui ($29{{,}}5'$ față de $32'$).</p>
      <p>Vârful conului de umbră se termină înainte de a ajunge la Pământ; observatorul situat în prelungirea conului (<strong>antiumbră</strong>) vede un inel strălucitor neacoperit — celebru sub numele de <em>„inelul de foc”</em>.</p>
    </div>
    <div class="source-quiet">Imagini: NASA Langley (2024) &middot; Wikimedia Commons (CC BY-SA 3.0) &middot; NASA Glenn / J. Salkin (2024)</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 30. TIPURI DE ECLIPSE DE SOARE — TOTALĂ & HIBRIDĂ (Progressive 4/4)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-30">
    <h2 class="h2">Tipuri de eclipse de Soare: Totală și hibridă</h2>
    {solar_trio_strip("total")}
    <div class="trio-explain">
      <p><strong class="gold">Eclipsa de Soare totală:</strong> Luna (aproape de perigeu) acoperă complet discul solar în banda îngustă a <strong>umbrei totale</strong> (~100–250 km lățime). Totalitatea durează cel mult <strong class="sky">~7,5 minute</strong>, cerul se întunecă și devine vizibilă spectaculoasa <strong>coroană solară</strong>.</p>
      <p><strong>Eclipsa hibridă (foarte rară):</strong> din cauza curburii Pământului, pe același traseu vârful conului de umbră atinge suprafața terestră în zona centrală (eclipsă totală), dar nu și la capetele traseului (eclipsă inelară).</p>
    </div>
    <div class="source-quiet">Imagini: NASA Langley (2024) &middot; Wikimedia Commons (CC BY-SA 3.0) &middot; NASA Glenn / J. Salkin (2024)</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 31. APLICAȚIA 3 — STATEMENT (NO SPOILERS!)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-31">
    <h2 class="h2">Aplicația 3 — Distanța maximă pentru o eclipsă totală de Soare</h2>
    <div class="problem-center-wrap">
      <p class="lead-p">Presupunem că Pământul descrie o orbită circulară de rază $D_\\oplus = 1\\,\\text{UA} = 1{,}496 \\times 10^8\\,\\text{km}$ în jurul Soarelui <span class="nw">($R_\\odot = 696\\,000\\,\\text{km}$),</span> iar orbita Lunii <span class="nw">($R_{\\text{L}} = 1737\\,\\text{km}$)</span> are semiaxa mare $a = 384\\,400\\,\\text{km}$ și excentricitatea $e = 0{,}055$.</p>
      <div class="subparts-list">
        <p class="question-highlight">(a) &nbsp;Calculează distanța maximă $d_{\\max}$ dintre centrul Pământului și centrul Lunii pentru ca o eclipsă de Soare să poată fi totală (vârful conului de umbră să atingă Pământul).</p>
        <p class="question-highlight">(b) &nbsp;Calculează distanțele Lunii la perigeu ($r_p$) și la apogeu ($r_a$) și compară cele trei valori: ce concluzie fizică tragem?</p>
      </div>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide &middot; USAAAO NAO 2024, P4(a)</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 32. APLICAȚIA 3 — REZOLVARE
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-32">
    <h2 class="h2">Rezolvare — Aplicația 3</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_app3_umbra_triangles()}
      </div>
      <div class="prose">
        <p><strong>(a)</strong> Pentru ca vârful conului de umbră să atingă centrul Pământului, diametrele unghiulare trebuie să fie egale — din triunghiurile dreptunghice asemenea:</p>
        <div class="eq-white-left eq-sub">$$\\frac{{d_{{\\max}}}}{{R_{{\\text{{L}}}}}} = \\frac{{D_\\oplus}}{{R_\\odot}} \\implies d_{{\\max}} = D_\\oplus \\cdot \\frac{{R_{{\\text{{L}}}}}}{{R_\\odot}}$$</div>
        <div class="eq-hero-left eq-sub-lg">$$d_{{\\max}} = 1{{,}}496 \\times 10^8 \\cdot \\frac{{1737}}{{696\\,000}} \\approx \\mathbf{{373\\,400\\,\\text{{km}}}}$$</div>
        <p class="muted" style="font-size: 22px;">(Față de suprafața subsolară, cu $R_\\oplus = 6371\\,\\text{{km}}$ mai aproape, limita devine $\\approx 379\\,700\\,\\text{{km}}$.)</p>
        <p><strong>(b)</strong> $r_p = a(1 - e) \\approx \\mathbf{{363\\,300\\,\\text{{km}}}}$ și $r_a = a(1 + e) \\approx \\mathbf{{405\\,500\\,\\text{{km}}}}$. Cum $r_p &lt; d_{{\\max}} &lt; a &lt; r_a$, eclipsele sunt <strong>totale</strong> lângă perigeu și <strong>inelare</strong> lângă apogeu (chiar și la distanța medie $a$, sunt inelare!).</p>
      </div>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide &middot; USAAAO NAO 2024, P4(a)</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 33. ECLIPSA DE LUNĂ — GEOMETRIE (Progressive 1/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-33">
    <h2 class="h2">Geometria eclipsei de Lună</h2>
    <div class="top-vis-mid">
      {svg_lunar_eclipse_geometry()}
    </div>
    <div class="bottom-prose-2col">
      <p>Eclipsa de Lună se produce atunci când Pământul se interpune între Soare și Lună, iar Luna pătrunde în umbra terestră — fenomen posibil <strong class="gold">numai la Lună Plină</strong>, în apropierea unui nod lunar.</p>
      <p>Deoarece umbra Pământului la distanța Lunii este mult mai lată decât discul lunar (diametru ~9 400 km), eclipsa durează <strong class="sky">câteva ore</strong> și este vizibilă simultan de pe întreaga emisferă nocturnă, complet sigur cu ochiul liber.</p>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 34. DE CE ESTE LUNA ROȘIE? (BLOOD MOON) (Progressive 2/3)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-34">
    <h2 class="h2">De ce devine Luna roșie în timpul unei eclipse totale?</h2>
    <div class="split-text-photo">
      <div class="prose">
        <p>Chiar și atunci când Luna este complet scufundată în conul de umbră al Pământului, ea nu dispare de pe cer, ci capătă o nuanță spectaculoasă <strong class="copper">roșu-arămiu</strong> (<em>„Luna sângerie”</em>).</p>
        <p>Explicația stă în <strong>atmosfera Pământului</strong>: razele solare care trec tangențial pe lângă marginea Pământului străbat un strat gros de aer.</p>
        <p>Lumina <strong class="sky">albastră</strong> (lungime de undă scurtă) este împrăștiată puternic în toate direcțiile (<em>dispersie Rayleigh</em>), în timp ce lumina <strong class="copper">roșie</strong> străbate atmosfera și este <strong>refractată</strong> spre interiorul umbrei — proiectând pe Lună lumina tuturor răsăriturilor și apusurilor de pe Pământ!</p>
      </div>
      <figure class="photo-col-center">
        <img class="photo-space-globe" src="photos/lunar_blood_moon.jpg" alt="Eclipsă totală de Lună — Luna sângerie, NASA"/>
        <figcaption>Eclipsă totală de Lună &middot; Foto: NASA / Michael DeMocker (3 martie 2026)</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 35. TIPURI DE ECLIPSE DE LUNĂ (Progressive 3/3)
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-35">
    <h2 class="h2">Tipuri de eclipse de Lună</h2>
    <div class="lunar-seq-wrap">
      <img src="photos/lunar_eclipse_sequence.jpg" alt="Secvență reală a unei eclipse totale de Lună — NASA Glenn 2025"/>
    </div>
    <div class="split-vis-text-compact">
      <div class="vis-box-compact">
        {svg_lunar_eclipse_types()}
      </div>
      <div class="prose-compact-list">
        <p><strong class="copper">Eclipsă totală de Lună:</strong> întregul disc lunar intră în umbra Pământului; Luna rămâne vizibilă în nuanțe roșu-arămiu (totalitate până la ~1 h 40 min).</p>
        <p><strong>Eclipsă parțială de Lună:</strong> doar o parte a discului lunar pătrunde în umbra terestră, restul rămânând luminat direct de Soare.</p>
        <p><strong class="muted">Eclipsă prin penumbră:</strong> Luna traversează doar penumbra Pământului — scăderea luminozității este foarte subtilă, adesea greu de sesizat cu ochiul liber.</p>
      </div>
    </div>
    <div class="source-quiet">Secvență fotografică reală: Eclipsa totală de Lună din 14 martie 2025 &middot; Foto: NASA Glenn Research Center</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 36. CICLUL SAROS & ECLIPSA DIN 2 AUGUST 2027
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide slide-deep" id="slide-36">
    <h2 class="h2">Ciclul Saros și eclipsele care urmează</h2>
    <div class="split-vis-text">
      <div class="vis-box-tall">
        {svg_saros_shift()}
      </div>
      <div class="prose">
        <p><strong class="gold">Ciclul Saros = 18 ani, 11 zile și 8 ore</strong> ($6585{{,}}32$ zile): după exact $223$ de luni sinodice, Soarele, Pământul și Luna revin în aproape exact aceeași poziție față de noduri și față de perigeu — deci eclipsa se repetă cu geometrie aproape identică!</p>
        <p>Din cauza celor <strong class="sky">8 ore în plus</strong> ($1/3$ de zi), Pământul se mai rotește cu $\\approx 120^\\circ$, mutând zona de vizibilitate a eclipsei cu <strong>$120^\\circ$ spre Vest</strong>.</p>
        <p><strong class="gold">Ce urmează să vedem? — 2 august 2027:</strong> o eclipsă totală de Soare spectaculoasă (totalitate de peste 6 minute în sudul Spaniei și Africa de Nord / Egipt), vizibilă din <strong>România ca eclipsă parțială</strong> (cu ~40–50% din discul solar acoperit)!</p>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 37. APLICAȚIA 4 — STATEMENT (NO SPOILERS!)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-37">
    <h2 class="h2">Aplicația 4 — Lățimea umbrei Pământului la eclipsa de Lună</h2>
    <div class="problem-center-wrap">
      <p class="lead-p">În noaptea de <strong>21 ianuarie 2019</strong> a avut loc o eclipsă totală de Lună în timpul unei „Superluni”: Luna se afla aproape de perigeu, la distanța $d_{\\text{L}} = 351\\,837\\,\\text{km}$ de Pământ, iar Pământul se afla la $D_\\oplus = 1{,}4721 \\times 10^8\\,\\text{km}$ de Soare. Se cunosc $R_\\odot = 695\\,700\\,\\text{km}$, $R_\\oplus = 6371\\,\\text{km}$ și $R_{\\text{L}} = 1737\\,\\text{km}$.</p>
      <div class="subparts-list">
        <p class="question-highlight">(a) &nbsp;Calculează raza conului de umbră al Pământului ($r_{\\text{umbră}}$) la distanța Lunii, folosind asemănarea triunghiurilor.</p>
        <p class="question-highlight">(b) &nbsp;De câte ori este mai lată umbra Pământului decât discul Lunii — și de ce durează o eclipsă totală de Lună aproximativ o oră, față de cel mult 7,5 minute la eclipsa totală de Soare?</p>
      </div>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide &middot; USAAAO NAO 2019, P2 (adaptare J2)</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 38. APLICAȚIA 4 — REZOLVARE
    # ------------------------------------------------------------------
    slides.append(f'''
  <section class="slide" id="slide-38">
    <h2 class="h2">Rezolvare — Aplicația 4</h2>
    <div class="split-vis-text">
      <div class="vis-box">
        {svg_app4_earth_umbra()}
      </div>
      <div class="prose">
        <p><strong>(a)</strong> Între Soare și Pământ (pe distanța $D_\\oplus$), raza conului de umbră scade liniar de la $R_\\odot$ la $R_\\oplus$. Din asemănarea triunghiurilor, pe distanța $d_{{\\text{{L}}}}$ din spatele Pământului scade proporțional:</p>
        <div class="eq-white-left eq-sub">$$r_{{\\text{{umbră}}}} = R_\\oplus - \\frac{{R_\\odot - R_\\oplus}}{{D_\\oplus}} \\cdot d_{{\\text{{L}}}}$$</div>
        <div class="eq-hero-left eq-sub-lg">$$r_{{\\text{{umbră}}}} = 6371 - \\frac{{689\\,329}}{{1{{,}}4721 \\times 10^8}} \\cdot 351\\,837 \\approx \\mathbf{{4724\\,\\text{{km}}}}$$</div>
        <p><strong>(b)</strong> Raportul diametrelor este $\\dfrac{{r_{{\\text{{umbră}}}}}}{{R_{{\\text{{L}}}}}} = \\dfrac{{4724}}{{1737}} \\approx \\mathbf{{2{{,}}72}}$ (diametrul umbrei $\\approx 9\\,447\\,\\text{{km}}$).</p>
        <p class="muted" style="font-size: 23px;">Deoarece Luna se mișcă cu doar $\\approx 1\\,\\text{{km/s}}$ printr-o umbră de aproape $3\\times$ mai mare decât ea, o trecere centrală durează până la ~100 de minute (în 2019 totalitatea reală a durat ~62 min).</p>
      </div>
    </div>
    <div class="source-quiet">Sursă: Supernova Guide &middot; USAAAO NAO 2019, P2 (adaptare J2)</div>
  </section>
''')

    # ------------------------------------------------------------------
    # 39. RECAPITULARE ESENȚIALĂ (6 idei cheie pe negru — identic cu Deck 1 Slide 35!)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-39">
    <h2 class="h2">Recapitulare — Ideile esențiale</h2>
    <div class="recap-grid">
      <div class="recap-item">
        <div class="recap-name">Orbita Lunii ($a = 384\\,399\\,\\text{km}$, $e = 0{,}0549$)</div>
        <div class="recap-eq">$$r_p \\approx 363\\,300\\,\\text{km}, \\qquad r_a \\approx 405\\,500\\,\\text{km}$$</div>
      </div>
      <div class="recap-item">
        <div class="recap-name">Luna siderală vs. luna sinodică</div>
        <div class="recap-eq">$$\\frac{1}{T_{\\text{sin}}} = \\frac{1}{T_{\\text{sid}}} - \\frac{1}{T_\\oplus} \\quad (27{,}32\\,\\text{z} \\;\\text{vs.}\\; 29{,}53\\,\\text{z})$$</div>
      </div>
      <div class="recap-item">
        <div class="recap-name">Înclinarea orbitei și linia nodurilor</div>
        <div class="recap-text">$i = 5{,}145^\\circ$ față de ecliptică &middot; eclipse doar când faza de Lună Nouă/Plină are loc lângă un nod (~2 sezoane/an).</div>
      </div>
      <div class="recap-item">
        <div class="recap-name">Metoda ceasului și regula „Luna minte”</div>
        <div class="recap-text">LN <strong>06–12–18</strong> &middot; PP <strong>12–18–00</strong> &middot; LP <strong>18–00–06</strong> &middot; UP <strong>00–06–12</strong><br/><span class="muted">În emisfera nordică: <strong>D</strong> = crește, <strong>C</strong> = descrește (~50 min întârziere/zi).</span></div>
      </div>
      <div class="recap-item">
        <div class="recap-name">Rotația sincronă și librațiile</div>
        <div class="recap-text">$T_{\\text{rot}} = T_{\\text{rev}} = 27{,}32\\,\\text{zile}$ &middot; vedem aceeași față, dar prin librații putem observa ~59–60% din suprafață.</div>
      </div>
      <div class="recap-item">
        <div class="recap-name">Eclipse de Soare, de Lună și ciclul Saros</div>
        <div class="recap-text"><strong>Soare</strong> = Lună Nouă ($\\theta \\approx 0{,}5^\\circ$, max 7,5 min) &middot; <strong>Lună</strong> = Lună Plină (roșie, ~ore) &middot; <strong>Saros</strong> = 18 ani, 11 zile, 8 ore.</div>
      </div>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 40. KAHOOT (Minimalist, identic cu Deck 1 Slide 36!)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide slide-center-hero" id="slide-40">
    <h2 class="hero-clean-title">Test rapid — Kahoot</h2>
    <p class="hero-clean-sub">10 întrebări de consolidare &middot; aproximativ 20 de minute</p>
  </section>
''')

    # ------------------------------------------------------------------
    # 41. SUPERNOVA GUIDE (Modest, sincer, identic cu Deck 1 Slide 37!)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-41">
    <h2 class="h2">Exerciții suplimentare</h2>
    <div class="split-supernova">
      <div class="sn-left">
        <div class="sn-brand">
          <img src="../../assets/img/supernova_logo.png" alt="Logo Supernova Guide"/>
          <span>supernovaguide.com</span>
        </div>
        <p>Pentru exerciții suplimentare după tabără: <strong class="gold">supernovaguide.com</strong> — platformă gratuită de pregătire pentru olimpiadele de astronomie și astrofizică.</p>
        <ul class="sn-list">
          <li>Arhivă de probleme rezolvate (USAAAO / IOAA), inclusiv aplicațiile lucrate astăzi;</li>
          <li>Planetariu 3D interactiv și exerciții de orientare pe bolta cerească;</li>
          <li>Probleme zilnice de antrenament (POTD).</li>
        </ul>
        <div class="qr-clean">
          <span>QR CODE</span>
        </div>
      </div>
      <figure class="sn-right">
        <img src="photos/ui_planetarium.png" alt="Planetariu 3D Supernova Guide"/>
        <figcaption>Planetariu 3D interactiv — supernovaguide.com</figcaption>
      </figure>
    </div>
  </section>
''')

    # ------------------------------------------------------------------
    # 42. SURSE ȘI CREDITE (Classic closing bibliography, identic cu Deck 1!)
    # ------------------------------------------------------------------
    slides.append('''
  <section class="slide" id="slide-42">
    <h2 class="h2">Surse și credite</h2>
    <div class="credits-list">
      <div class="credit-group">
        <h3>Bibliografie, resurse educaționale și probleme</h3>
        <ul>
          <li>Mihail Sandu — <em>Astronomie și Astrofizică</em> (manual de pregătire pentru olimpiade)</li>
          <li>Adrian Șonka — resurse educaționale despre fazele Lunii și observații (<em>astro-urseanu.ro</em>)</li>
          <li>Supernova Guide &amp; arhiva oficială USAAAO / NAO (2014, 2019, 2024) — <em>supernovaguide.com</em></li>
          <li>Wikipedia &amp; ESA (European Space Agency) — date astronomice despre sistemul Soare–Pământ–Lună și ciclul Saros</li>
        </ul>
      </div>
      <div class="credit-group">
        <h3>Imagini astronomice reale</h3>
        <ul>
          <li>European Southern Observatory (ESO) — P. Horálek, Eclipsa totală de Soare la La Silla (2019); G. Hüdepohl, Apusul Lunii la Paranal</li>
          <li>NASA / Goddard Space Flight Center / Lunar Reconnaissance Orbiter (LRO) — Mozaic Lună Plină</li>
          <li>NASA Langley Research Center (2024), NASA Glenn Research Center / J. Salkin (2024, 2025) și NASA / M. DeMocker (2026) — Eclipse de Soare și de Lună</li>
          <li>Wikimedia Commons — Eclipsă inelară de Soare din 15 ianuarie 2010 (CC BY-SA 3.0)</li>
        </ul>
      </div>
    </div>
  </section>
''')

    return f'''<!DOCTYPE html>
<html lang="ro">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=1920, initial-scale=1.0"/>
  <link rel="icon" href="data:,"/>
  <title>Sistemul Soare–Pământ–Lună. Faze și Eclipse — Tabăra Națională „Marin Dacian Bica” 2027 (J2)</title>

  <!-- Static (non-variable) TrueType fonts so Chromium PDF embeds real Montserrat-Bold / Montserrat-ExtraBold / Inter-Bold PostScript names for Canva! -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"/>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>

  <style>
    @font-face {{
      font-family: 'Inter';
      font-style: italic;
      font-weight: 400;
      src: url(https://fonts.gstatic.com/s/inter/v21/UcCM3FwrK3iLTcvneQg7Ca725JhhKnNqk4j1ebLhAm8SrXTc2dthjQ.ttf) format('truetype');
    }}
    @font-face {{
      font-family: 'Inter';
      font-style: normal;
      font-weight: 400;
      src: url(https://fonts.gstatic.com/s/inter/v21/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuLyfMZg.ttf) format('truetype');
    }}
    @font-face {{
      font-family: 'Inter';
      font-style: normal;
      font-weight: 500;
      src: url(https://fonts.gstatic.com/s/inter/v21/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuI6fMZg.ttf) format('truetype');
    }}
    @font-face {{
      font-family: 'Inter';
      font-style: normal;
      font-weight: 600;
      src: url(https://fonts.gstatic.com/s/inter/v21/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuGKYMZg.ttf) format('truetype');
    }}
    @font-face {{
      font-family: 'Inter';
      font-style: normal;
      font-weight: 700;
      src: url(https://fonts.gstatic.com/s/inter/v21/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuFuYMZg.ttf) format('truetype');
    }}
    @font-face {{
      font-family: 'Montserrat';
      font-style: normal;
      font-weight: 600;
      src: url(https://fonts.gstatic.com/s/montserrat/v31/JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCu170w-.ttf) format('truetype');
    }}
    @font-face {{
      font-family: 'Montserrat';
      font-style: normal;
      font-weight: 700;
      src: url(https://fonts.gstatic.com/s/montserrat/v31/JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCuM70w-.ttf) format('truetype');
    }}
    @font-face {{
      font-family: 'Montserrat';
      font-style: normal;
      font-weight: 800;
      src: url(https://fonts.gstatic.com/s/montserrat/v31/JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCvr70w-.ttf) format('truetype');
    }}

    :root {{
      --bg: #000000;
      --deep: #050814;
      --white: #FFFFFF;
      --text: #F1F5F9;
      --muted: #94A3B8;
      --sky: #5CB8FF;
      --gold: #FFD166;
      --copper: #E05A47;
    }}

    @page {{
      size: 1920px 1080px;
      margin: 0;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    html, body {{
      width: 1920px;
      background: #000000;
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      color: var(--text);
      -webkit-font-smoothing: antialiased;
      print-color-adjust: exact;
      -webkit-print-color-adjust: exact;
    }}

    .slide {{
      width: 1920px;
      height: 1080px;
      position: relative;
      overflow: hidden;
      background: var(--bg);
      padding: 72px 100px 68px;
      page-break-after: always;
      break-after: page;
    }}

    .slide-deep {{
      background: radial-gradient(ellipse 90% 80% at 35% 50%, #070C1E 0%, #000000 75%);
    }}

    .slide-cover {{
      padding: 0;
    }}

    .slide-center-hero {{
      background: radial-gradient(ellipse 75% 70% at 50% 50%, #080E22 0%, #000000 72%);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
    }}

    /* Clean Titles */
    .h2 {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 700;
      font-size: 46px;
      line-height: 1.15;
      letter-spacing: -0.015em;
      color: var(--white);
      margin-bottom: 38px;
    }}

    .h3-sky {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 700;
      font-size: 30px;
      color: var(--sky);
      margin-bottom: 18px;
    }}

    .h3-gold {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 700;
      font-size: 30px;
      color: var(--gold);
      margin-bottom: 18px;
    }}

    .gold {{ color: var(--gold); }}
    .sky {{ color: var(--sky); }}
    .copper {{ color: var(--copper); }}
    .muted {{ color: var(--muted); }}

    /* KaTeX polish */
    .katex {{
      font-size: 1.04em;
      white-space: nowrap;
    }}
    .katex-display {{
      margin: 0 !important;
    }}
    .nw {{
      white-space: nowrap;
    }}

    /* ================= COVER SLIDE ================= */
    .cover-bg {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 42%;
    }}

    .cover-scrim {{
      position: absolute;
      inset: 0;
      background:
        linear-gradient(90deg, rgba(0,0,0,0.88) 0%, rgba(0,0,0,0.58) 52%, rgba(0,0,0,0.16) 100%),
        linear-gradient(0deg, rgba(0,0,0,0.90) 0%, rgba(0,0,0,0.28) 52%, rgba(0,0,0,0.10) 100%);
    }}

    .cover-body {{
      position: absolute;
      left: 104px;
      bottom: 112px;
      max-width: 1260px;
      z-index: 2;
    }}

    .cover-context {{
      font-family: 'Montserrat', sans-serif;
      font-size: 18px;
      font-weight: 600;
      letter-spacing: 0.14em;
      color: var(--gold);
      margin-bottom: 26px;
    }}

    .cover-h1 {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 800;
      font-size: 78px;
      line-height: 1.06;
      letter-spacing: -0.02em;
      color: var(--white);
      margin-bottom: 28px;
    }}

    .cover-topics {{
      font-size: 26px;
      line-height: 1.48;
      color: #CBD5E1;
      max-width: 1080px;
      margin-bottom: 48px;
    }}

    .cover-author {{
      font-family: 'Montserrat', sans-serif;
      font-size: 22px;
      font-weight: 600;
      letter-spacing: 0.12em;
      color: var(--white);
    }}

    .credit-corner {{
      position: absolute;
      right: 48px;
      bottom: 32px;
      font-size: 15px;
      color: rgba(241, 245, 249, 0.72);
      z-index: 3;
    }}

    .source-quiet {{
      position: absolute;
      left: 100px;
      bottom: 38px;
      font-size: 17px;
      color: var(--muted);
    }}

    /* ================= PROSE & SPLIT LAYOUTS ================= */
    .prose {{
      display: flex;
      flex-direction: column;
      gap: 26px;
      font-size: 26px;
      line-height: 1.56;
      color: var(--text);
    }}

    .prose strong {{
      font-weight: 600;
      color: var(--white);
    }}
    .prose strong.gold {{ color: var(--gold); }}
    .prose strong.sky {{ color: var(--sky); }}
    .prose strong.copper {{ color: var(--copper); }}

    .split-text-vis {{
      display: grid;
      grid-template-columns: 0.98fr 1.02fr;
      gap: 64px;
      height: 820px;
      align-items: center;
    }}

    .split-vis-text {{
      display: grid;
      grid-template-columns: 1.06fr 0.94fr;
      gap: 64px;
      height: 820px;
      align-items: center;
    }}

    .split-text-photo {{
      display: grid;
      grid-template-columns: 1.08fr 0.88fr;
      gap: 72px;
      height: 820px;
      align-items: center;
    }}

    .split-text-photo-wide {{
      display: grid;
      grid-template-columns: 1.02fr 0.98fr;
      gap: 64px;
      height: 800px;
      align-items: center;
    }}

    .vis-box {{
      width: 100%;
      height: 750px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .vis-box-tall {{
      width: 100%;
      height: 740px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    /* Photos integrated naturally on pure black (ZERO cards/borders!) */
    .photo-col-center,
    .photo-col-blend {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      height: 780px;
    }}

    .photo-space-globe {{
      width: 650px;
      height: 650px;
      object-fit: contain;
      display: block;
    }}

    .libration-stage {{
      position: relative;
      width: 650px;
      height: 650px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .libration-stage img {{
      width: 560px;
      height: 560px;
      object-fit: contain;
    }}

    .libration-overlay {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
    }}

    .edge-vignette {{
      position: relative;
      width: 100%;
      overflow: hidden;
    }}

    .edge-vignette::after {{
      content: "";
      position: absolute;
      inset: 0;
      pointer-events: none;
      box-shadow: inset 0 0 64px 36px #000000;
    }}

    .photo-fade-edges {{
      width: 100%;
      max-height: 600px;
      object-fit: cover;
      display: block;
    }}

    figcaption {{
      margin-top: 16px;
      font-size: 16px;
      line-height: 1.4;
      color: var(--muted);
      text-align: center;
      max-width: 720px;
    }}

    /* ================= LUNAR ORBIT PARAMS (SLIDES 07-08) ================= */
    .param-recap {{
      font-size: 21px;
      margin-bottom: -6px;
    }}

    .param-block {{
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}

    .param-label {{
      font-family: 'Montserrat', sans-serif;
      font-size: 26px;
      font-weight: 700;
    }}

    .param-val {{
      font-size: 46px;
      color: var(--white);
      margin: 2px 0;
    }}

    .param-val .katex-display,
    .param-val .katex-display > .katex {{
      text-align: left !important;
    }}

    .param-desc {{
      font-size: 24px;
      line-height: 1.5;
      color: #CBD5E1;
    }}

    /* ================= EQUATIONS ================= */
    .eq-hero-left {{
      font-size: 34px;
      color: var(--gold);
      margin: 6px 0;
    }}

    .eq-white-left {{
      font-size: 30px;
      color: var(--white);
      margin: 4px 0;
    }}

    .eq-sub {{
      font-size: 28px;
    }}

    .eq-sub-lg {{
      font-size: 32px;
    }}

    .eq-hero-left .katex-display,
    .eq-hero-left .katex-display > .katex,
    .eq-white-left .katex-display,
    .eq-white-left .katex-display > .katex,
    .eq-gold-inline .katex-display,
    .eq-gold-inline .katex-display > .katex,
    .eq-white-inline .katex-display,
    .eq-white-inline .katex-display > .katex {{
      text-align: left !important;
    }}

    .top-vis-mid {{
      width: 100%;
      height: 465px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .bottom-formula-split {{
      display: grid;
      grid-template-columns: 1.15fr 0.85fr;
      gap: 64px;
      margin-top: 34px;
      align-items: center;
    }}

    .prose-compact p {{
      font-size: 25px;
      line-height: 1.54;
    }}

    .eq-stack-right {{
      display: flex;
      flex-direction: column;
      gap: 24px;
    }}

    .eq-gold-inline {{
      font-size: 38px;
      color: var(--gold);
    }}

    .eq-white-inline {{
      font-size: 38px;
      color: var(--white);
    }}

    .bottom-prose-2col {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 68px;
      margin-top: 40px;
      font-size: 26px;
      line-height: 1.56;
      color: var(--text);
    }}

    /* ================= MOON PHASES PROGRESSIVE (SLIDES 14-17) ================= */
    .phases-vis {{
      width: 100%;
      height: 625px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .phases-text {{
      margin-top: 26px;
      max-width: 1620px;
      font-size: 27px;
      line-height: 1.55;
      color: var(--text);
    }}

    /* ================= CLOCK TABLE & MNEMONIC (SLIDE 19) ================= */
    .split-table-mnem {{
      display: grid;
      grid-template-columns: 1.18fr 0.82fr;
      gap: 72px;
      margin-top: 28px;
      align-items: start;
    }}

    .clean-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 25px;
    }}

    .clean-table th {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 700;
      font-size: 22px;
      color: var(--sky);
      text-align: left;
      padding: 16px 14px 18px;
      border-bottom: 2px solid rgba(255, 255, 255, 0.22);
    }}

    .clean-table td {{
      padding: 24px 14px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.12);
      color: var(--text);
    }}

    .table-note {{
      margin-top: 26px;
      font-size: 21px;
      line-height: 1.5;
      color: var(--muted);
    }}

    .mnem-col {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      gap: 18px;
    }}

    .mnem-vis {{
      width: 100%;
      height: 310px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .mnem-desc {{
      font-size: 24px;
      line-height: 1.54;
      color: var(--text);
      max-width: 660px;
    }}

    /* ================= TWO-COL VISUALS (SLIDE 25 LIBRATIONS) ================= */
    .two-col-vis {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 72px;
      margin-top: 12px;
      align-items: start;
    }}

    .col-vis-block {{
      display: flex;
      flex-direction: column;
      gap: 20px;
      font-size: 24px;
      line-height: 1.55;
      color: var(--text);
    }}

    .mini-vis {{
      width: 100%;
      height: 410px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    /* ================= SOLAR ECLIPSE TRIO (SLIDES 28-30) ================= */
    .solar-trio {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 44px;
      margin-top: 10px;
      align-items: start;
    }}

    .trio-item {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
    }}

    .trio-dim {{
      opacity: 0.22;
    }}

    .trio-active {{
      opacity: 1.0;
    }}

    .trio-item img {{
      width: 440px;
      height: 440px;
      object-fit: contain;
      display: block;
    }}

    .trio-label {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 700;
      font-size: 27px;
      margin-top: 10px;
    }}

    .trio-sub {{
      font-size: 18px;
      color: var(--muted);
      margin-top: 6px;
    }}

    .trio-explain {{
      margin-top: 42px;
      max-width: 1640px;
      display: flex;
      flex-direction: column;
      gap: 18px;
      font-size: 26px;
      line-height: 1.54;
      color: var(--text);
    }}

    /* ================= LUNAR ECLIPSE TYPES (SLIDE 35) ================= */
    .lunar-seq-wrap {{
      width: 100%;
      height: 230px;
      display: flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 18px;
    }}

    .lunar-seq-wrap img {{
      max-width: 100%;
      max-height: 230px;
      object-fit: contain;
      display: block;
    }}

    .split-vis-text-compact {{
      display: grid;
      grid-template-columns: 0.94fr 1.06fr;
      gap: 60px;
      height: 510px;
      align-items: center;
    }}

    .vis-box-compact {{
      width: 100%;
      height: 480px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .prose-compact-list {{
      display: flex;
      flex-direction: column;
      gap: 26px;
      font-size: 26px;
      line-height: 1.55;
      color: var(--text);
    }}

    /* ================= PROBLEMS & SOLUTIONS ================= */
    .problem-center-wrap {{
      max-width: 1520px;
      margin-top: 64px;
      display: flex;
      flex-direction: column;
      gap: 38px;
    }}

    .lead-p {{
      font-size: 29px;
      line-height: 1.56;
      color: var(--text);
    }}

    .question-highlight {{
      font-size: 29px;
      font-weight: 600;
      line-height: 1.5;
      color: var(--gold);
    }}

    .subparts-list {{
      display: flex;
      flex-direction: column;
      gap: 28px;
    }}

    .choices-clean {{
      list-style: none;
      margin-top: 12px;
      font-size: 29px;
      color: var(--white);
    }}

    .choices-horiz-5 {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 24px;
    }}

    .choices-2x2 {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 28px 64px;
      max-width: 1200px;
    }}

    .sol-flow {{
      max-width: 1580px;
      margin-top: 24px;
      display: flex;
      flex-direction: column;
      gap: 30px;
      font-size: 27px;
      line-height: 1.56;
    }}

    .eq-white-center {{
      font-size: 38px;
      color: var(--white);
      margin: 6px 0;
    }}

    .eq-gold-center {{
      font-size: 40px;
      color: var(--gold);
      margin: 6px 0;
    }}

    .sol-notes {{
      margin-top: 20px;
      display: flex;
      flex-direction: column;
      gap: 20px;
      font-size: 25px;
      line-height: 1.55;
      color: var(--text);
    }}

    /* ================= RECAP, KAHOOT, SUPERNOVA, CREDITS ================= */
    .recap-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 50px 92px;
      margin-top: 32px;
    }}

    .recap-item {{
      display: flex;
      flex-direction: column;
      gap: 14px;
    }}

    .recap-name {{
      font-family: 'Montserrat', sans-serif;
      font-size: 23px;
      font-weight: 600;
      color: var(--sky);
    }}

    .recap-eq {{
      font-size: 30px;
      color: var(--gold);
    }}
    .recap-eq .katex-display,
    .recap-eq .katex-display > .katex {{
      text-align: left !important;
    }}

    .recap-text {{
      font-size: 24px;
      line-height: 1.52;
      color: var(--text);
    }}

    .hero-clean-title {{
      font-family: 'Montserrat', sans-serif;
      font-weight: 800;
      font-size: 76px;
      color: var(--white);
      margin-bottom: 24px;
    }}

    .hero-clean-sub {{
      font-size: 32px;
      color: var(--muted);
    }}

    .split-supernova {{
      display: grid;
      grid-template-columns: 0.92fr 1.08fr;
      gap: 72px;
      height: 800px;
      align-items: center;
    }}

    .sn-left {{
      display: flex;
      flex-direction: column;
      gap: 28px;
      font-size: 26px;
      line-height: 1.54;
    }}

    .sn-brand {{
      display: flex;
      align-items: center;
      gap: 18px;
    }}

    .sn-brand img {{
      width: 60px;
      height: 60px;
      object-fit: contain;
    }}

    .sn-brand span {{
      font-family: 'Montserrat', sans-serif;
      font-size: 30px;
      font-weight: 700;
      color: var(--white);
    }}

    .sn-list {{
      padding-left: 26px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      font-size: 24px;
      line-height: 1.48;
      color: #CBD5E1;
    }}

    .qr-clean {{
      margin-top: 8px;
      width: 136px;
      height: 136px;
      border: 1.5px dashed rgba(255, 255, 255, 0.35);
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: 'Montserrat', sans-serif;
      font-size: 14px;
      letter-spacing: 0.12em;
      color: var(--muted);
    }}

    .sn-right {{
      display: flex;
      flex-direction: column;
      align-items: center;
    }}

    .sn-right img {{
      width: 100%;
      height: auto;
      display: block;
    }}

    .credits-list {{
      display: flex;
      flex-direction: column;
      gap: 50px;
      margin-top: 28px;
      max-width: 1620px;
    }}

    .credit-group h3 {{
      font-family: 'Montserrat', sans-serif;
      font-size: 26px;
      font-weight: 700;
      color: var(--gold);
      margin-bottom: 18px;
    }}

    .credit-group ul {{
      padding-left: 28px;
      display: flex;
      flex-direction: column;
      gap: 15px;
      font-size: 24px;
      line-height: 1.5;
      color: #CBD5E1;
    }}
  </style>
</head>
<body>
{''.join(slides)}

  <script>
    window.__DECK_READY = false;
    window.addEventListener('load', async () => {{
      try {{
        if (window.renderMathInElement) {{
          renderMathInElement(document.body, {{
            delimiters: [
              {{ left: '$$', right: '$$', display: true }},
              {{ left: '$', right: '$', display: false }}
            ],
            throwOnError: true
          }});
        }}
        await document.fonts.ready;
        const imgs = Array.from(document.images);
        await Promise.all(imgs.map(img => img.complete ? Promise.resolve() : new Promise(res => {{ img.onload = res; img.onerror = res; }})));
        window.__DECK_READY = true;
      }} catch (err) {{
        window.__DECK_ERROR = String(err);
        console.error('Deck render error:', err);
      }}
    }});
  </script>
</body>
</html>
'''


if __name__ == "__main__":
    html = build_html()
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Built {OUT_HTML} ({len(html):,} bytes, 42 slides)")
