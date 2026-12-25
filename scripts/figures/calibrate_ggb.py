#!/usr/bin/env python3
"""
Side-by-Side GeoGebra Calibration Script (Wave F0.3).

Reconstructs 3 diverse existing hand-made GeoGebra figures from first-principles
equations using scripts/figures/ggb_engine.py:
  1. q4_usaaao_2025  — Hohmann Transfer Orbit (Orbit2D conics, collinear vectors, formulas)
  2. q26_usaaao_2025 — Two 3D Inclined Orbits on Ecliptic Plane (Sphere3D front/back splits)
  3. q1_usaaao_2026  — Circular Orbit 3D Kinematics (basis vectors, angle arc, tangent/centripetal vectors)

Rasterizes the SVG clones via headless Chromium (Playwright) and stitches
docs/figure_calibration_sheet.png side-by-side against the original GeoGebra JPEGs.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "figures"))

from ggb_engine import GGBCanvas, Orbit2D, Sphere3D  # noqa: E402

CALIB_DIR = REPO_ROOT / "scripts" / "figures" / "calibration"
OUT_SHEET = REPO_ROOT / "docs" / "figure_calibration_sheet.png"


def build_calib_q4_2025() -> GGBCanvas:
    """Exact Hohmann Transfer Orbit matching assets/img/USAAAO_2025/Q04_USAAAO_2025.jpeg."""
    c = GGBCanvas(width=960, height=610, theme="ggb_match", title="USAAAO 2025 Q04 — Hohmann Transfer Orbit")

    # Exact concentric geometry matching the reference aspect:
    # Center of circular orbits C (central star = focus F1 of transfer ellipse)
    cx, cy = 365.0, 315.0
    r_init = 122.0
    r_final = 278.0
    a_trans = 0.5 * (r_init + r_final)       # 200.0
    e_trans = (r_final - r_init) / (r_final + r_init)  # 0.39

    # Circular orbits (solid charcoal)
    c.circle(cx, cy, r_final, stroke="ink", width=2.2)
    c.circle(cx, cy, r_init, stroke="ink", width=2.2)

    # Exact Hohmann transfer ellipse with primary strictly at true focus (cx, cy), periapsis at 0 deg (right)
    orb = Orbit2D(c, fx=cx, fy=cy, a=a_trans, e=e_trans, omega_deg=0.0)
    orb.draw(stroke="ink", width=2.1, dash="2.4,3.8")

    # Apsidal dotted horizontal line across outer orbit
    c.dotted((cx - r_final, cy), (cx + r_final, cy), color="muted", width=1.6, dash="2.2,3.8", layer="back")

    peri = orb.periapsis()
    aphe = orb.apoapsis()
    f2 = orb.other_focus()
    center_o = (orb.cx, orb.cy)

    # Key points along apsidal axis (F1 = C = focus; show exact F1/C, O, F2, Perihelion, Aphelion)
    c.point(aphe[0], aphe[1], label="Aphelion", color="black", r=4.0, offset=(8, 16), avoid_collisions=False)
    c.point(f2[0], f2[1], label="F2", color="black", r=4.0, offset=(6, -9), avoid_collisions=False)
    c.point(center_o[0], center_o[1], label="O", color="black", r=4.0, offset=(6, -9), avoid_collisions=False)
    c.point(cx, cy, label="C (F1)", color="black", r=4.5, offset=(6, -10), avoid_collisions=False)
    c.point(peri[0], peri[1], label="Perihelion", color="black", r=4.0, offset=(8, 16), avoid_collisions=False)

    # Orbit prose annotations
    c.label(cx - 148.0, cy + 88.0, "Initial Orbit", color="black", size=13.5, anchor="middle")
    c.label(cx - 175.0, cy + 260.0, "Final Orbit", color="black", size=13.5, anchor="middle")
    c.label(cx + 104.0, cy - 126.0, "Transfer orbit", color="black", size=13.5, anchor="start")

    # Exact collinear tangent velocity vectors at Perihelion (upward) and Aphelion (downward)
    scale_v = 78.0
    vc1_len = scale_v * 0.72
    vp_len = scale_v * 1.24
    c.vector(peri, (peri[0], peri[1] - vp_len), color="ink", width=2.0)
    c.vector(peri, (peri[0], peri[1] - vc1_len), color="muted", width=1.8)
    c.label(peri[0] + 9.0, peri[1] - vp_len + 8.0, "v_p", color="black", size=15.0, math=True)
    c.label(peri[0] + 9.0, peri[1] - 0.5 * (vp_len + vc1_len) + 5.0, "\\Delta v_1", color="black", size=14.5, math=True)
    c.label(peri[0] + 9.0, peri[1] - vc1_len + 9.0, "v_{c1}", color="black", size=15.0, math=True)

    va_len = scale_v * 1.65
    vc2_len = scale_v * 2.35
    c.vector(aphe, (aphe[0], aphe[1] + vc2_len), color="ink", width=2.0)
    c.vector(aphe, (aphe[0], aphe[1] + va_len), color="muted", width=1.8)
    c.label(aphe[0] - 9.0, aphe[1] + va_len - 4.0, "v_a", color="black", size=15.0, math=True, anchor="end")
    c.label(aphe[0] - 9.0, aphe[1] + 0.5 * (va_len + vc2_len) + 4.0, "\\Delta v_2", color="black", size=14.5, math=True, anchor="end")
    c.label(aphe[0] - 9.0, aphe[1] + vc2_len - 2.0, "v_{c2}", color="black", size=15.0, math=True, anchor="end")

    # Right-column stacked GeoGebra formulas (exact match to Q04_USAAAO_2025)
    fx_col = 775.0
    c.formula_fraction(fx_col - 10.0, 105.0, "GM", "r", lhs="v_c =", sqrt=True, size=16.0)
    c.label(fx_col, 200.0, "v^2 = GM(2/r - 1/a)", color="black", size=16.0, math=True, anchor="middle", halo=False)
    c.formula_fraction(fx_col, 315.0, "r_p + r_a", "2", lhs="a_{\\mathrm{trans}} =", size=15.5)
    c.label(fx_col, 415.0, "r_p \\cdot v_p = r_a \\cdot v_a", color="black", size=15.5, math=True, anchor="middle", halo=False)
    c.label(fx_col, 515.0, "\\Delta v_{\\mathrm{total}} = |v_p - v_{c1}| + |v_{c2} - v_a|", color="black", size=15.0, math=True, anchor="middle", halo=False)

    return c


def build_calib_q26_2025() -> GGBCanvas:
    """Exact 3D Inclined Orbits + Ecliptic Projection matching assets/img/USAAAO_2025/Q26_USAAAO_2025.jpeg."""
    c = GGBCanvas(width=960, height=500, theme="ggb_match", title="USAAAO 2025 Q26 — Inclined Orbits Ecliptic Projection")

    sp = Sphere3D(c, cx=445.0, cy=282.0, radius=385.0, az_deg=-72.0, el_deg=15.5)

    # Shaded ecliptic disk (z = 0 plane, radius 1.0)
    thetas = np.linspace(0.0, 2.0 * math.pi, 120)
    ecl_pts3 = np.column_stack([np.cos(thetas), np.sin(thetas), np.zeros_like(thetas)])
    ecl_2d = [(sp.project(p)[0], sp.project(p)[1]) for p in ecl_pts3]
    c.polygon(ecl_2d, stroke="none", fill="plane_fill", fill_opacity=0.82, layer="fills")
    sp.draw_curve_3d(ecl_pts3, color="black", front_width=2.3, back_width=1.8, back_dash="6,5", back_opacity=0.75)

    # Exact projected ellipse half-axes of the ecliptic disk (used for exact disk occlusion!)
    rx_disk = sp.R
    ry_disk = sp.R * math.sin(math.radians(15.5))

    def disk_occlusion_visibility(p3: np.ndarray, _depth: float) -> float:
        """Positive = visible solid (above z=0 OR below z=0 outside projected disk); Negative = occluded behind disk."""
        if p3[2] >= 0.0:
            return 1.0
        sx, sy, _ = sp.project(p3)
        u2 = ((sx - sp.cx) / rx_disk) ** 2 + ((sy - sp.cy) / ry_disk) ** 2
        return u2 - 1.0  # > 0 outside disk silhouette (solid!), < 0 behind gray disk (dashed!)

    # Line of nodes across the ecliptic disk
    node_az = math.radians(-38.0)
    u_node = np.array([math.cos(node_az), math.sin(node_az), 0.0])
    u_perp = np.array([-math.sin(node_az), math.cos(node_az), 0.0])
    u_z = np.array([0.0, 0.0, 1.0])

    n_neg = sp.project(-u_node)[:2]
    n_pos = sp.project(u_node)[:2]
    star_2d = sp.project([0, 0, 0])[:2]
    c.segment(n_neg, n_pos, color="black", width=2.3, layer="main")
    c.point(n_pos[0], n_pos[1], color="black", r=4.2)

    def make_orbit(r_orb: float, inc_deg: float, n_pts: int = 120) -> np.ndarray:
        inc = math.radians(inc_deg)
        v_in = math.cos(inc) * u_perp + math.sin(inc) * u_z
        ang = np.linspace(0.0, 2.0 * math.pi, n_pts)
        return r_orb * (np.outer(np.cos(ang), u_node) + np.outer(np.sin(ang), v_in))

    # Orbit A (crimson, r=0.80, i=34 deg)
    rA, iA = 0.80, 34.0
    orbA = make_orbit(rA, iA)
    sp.draw_curve_3d(orbA, color="crimson", front_width=2.6, back_width=2.2, back_dash="6,5", back_opacity=0.85, visibility_fn=disk_occlusion_visibility)

    # Orbit B (cobalt blue, r=0.55, i=74 deg)
    rB, iB = 0.55, 74.0
    orbB = make_orbit(rB, iB)
    sp.draw_curve_3d(orbB, color="blue", front_width=2.6, back_width=2.2, back_dash="6,5", back_opacity=0.85, visibility_fn=disk_occlusion_visibility)

    # Planet A & Projection A
    thA = math.radians(62.0)
    v_inA = math.cos(math.radians(iA)) * u_perp + math.sin(math.radians(iA)) * u_z
    pA_3d = rA * (math.cos(thA) * u_node + math.sin(thA) * v_inA)
    projA_3d = np.array([pA_3d[0], pA_3d[1], 0.0])
    pA_2d = sp.project(pA_3d)[:2]
    projA_2d = sp.project(projA_3d)[:2]
    c.dotted(pA_2d, projA_2d, color="crimson", width=2.2, dash="2.2,3.4")
    c.vector(star_2d, projA_2d, color="crimson", width=2.0, dash="6,4")
    c.point(pA_2d[0], pA_2d[1], label="Planet A", color="crimson", r=4.5, offset=(9, 4), avoid_collisions=False)
    c.point(projA_2d[0], projA_2d[1], label="Projection A", color="crimson", r=4.0, offset=(9, -5), avoid_collisions=False)

    # Planet B & Projection B
    thB = math.radians(108.0)
    v_inB = math.cos(math.radians(iB)) * u_perp + math.sin(math.radians(iB)) * u_z
    pB_3d = rB * (math.cos(thB) * u_node + math.sin(thB) * v_inB)
    projB_3d = np.array([pB_3d[0], pB_3d[1], 0.0])
    pB_2d = sp.project(pB_3d)[:2]
    projB_2d = sp.project(projB_3d)[:2]
    c.dotted(pB_2d, projB_2d, color="blue", width=2.2, dash="2.2,3.4")
    c.vector(star_2d, projB_2d, color="blue", width=2.0)
    c.point(pB_2d[0], pB_2d[1], label="Planet B", color="blue", r=4.5, offset=(12, -10), avoid_collisions=False)
    c.point(projB_2d[0], projB_2d[1], label="Projection B", color="blue", r=4.0, offset=(10, -10), avoid_collisions=False)

    # Central Star & projected longitude angle arcs lambda_A, lambda_B (zero overlap!)
    c.point(star_2d[0], star_2d[1], label="Star", color="black", r=5.0, offset=(-24, 15), avoid_collisions=False)
    c.angle_arc(star_2d, n_pos, projA_2d, r=24.0, label="\\lambda_A", color="black", fill_opacity=0.14, label_size=13.0, label_radius_factor=1.65)
    c.angle_arc(star_2d, projA_2d, projB_2d, r=28.0, label=None, color="black", fill_opacity=0.10)
    c.label(star_2d[0] + 24.0, star_2d[1] - 7.0, "\\lambda_B", color="black", size=13.0, math=True, anchor="start", halo=True)

    # Orbit labels cleanly spaced
    c.label(565.0, 330.0, "Orbit A", color="crimson", size=13.5, anchor="start")
    c.label(482.0, 316.0, "Orbit B", color="blue", size=13.5, anchor="start")

    # Top mathematical equations matching Q26_USAAAO_2025
    c.label(110.0, 46.0, "\\tan(\\lambda) = \\tan(\\theta)\\cos(i)", color="black", size=14.5, math=True, anchor="middle", halo=False)
    c.formula_fraction(268.0, 82.0, "2\\pi", "T", lhs="\\theta(t) =", rhs="t", size=14.0)
    c.label(510.0, 44.0, "\\tan(2\\pi t / T_1)\\cos(i_1) = \\tan(2\\pi t / T_2)\\cos(i_2)", color="black", size=14.5, math=True, anchor="middle", halo=False)
    c.formula_fraction(780.0, 74.0, "2\\tan(x)", "1 - \\tan^2(x)", lhs="\\tan(2x) =", size=14.0)

    return c


def build_calib_q1_2026() -> GGBCanvas:
    """Exact 3D Circular Kinematics matching assets/img/USAAAO_2026/Q01_USAAAO_2026.jpeg."""
    c = GGBCanvas(width=960, height=370, theme="ggb_match", title="USAAAO 2026 Q01 — Circular Orbit Vector Kinematics")

    # Shifted slightly left for generous white breathing room next to right-column equations
    sp = Sphere3D(c, cx=290.0, cy=205.0, radius=248.0, az_deg=-90.0, el_deg=21.5)
    thetas = np.linspace(0.0, 2.0 * math.pi, 140)
    orb_pts = np.column_stack([np.cos(thetas), np.sin(thetas), np.zeros_like(thetas)])
    orb_2d = [(sp.project(p)[0], sp.project(p)[1]) for p in orb_pts]
    c.polyline(orb_2d, stroke="ink", width=2.1, dash="2.2,3.8", closed=True, layer="main")

    O = sp.project([0, 0, 0])[:2]
    i_tip = sp.project([0.70, 0.0, 0.0])[:2]
    i_edge = sp.project([1.0, 0.0, 0.0])[:2]
    j_dir = np.array([-0.38, -0.925, 0.0])
    j_tip = sp.project(0.75 * j_dir)[:2]
    j_edge = sp.project(1.0 * j_dir)[:2]
    n_tip = sp.project([0.0, 0.0, 0.64])[:2]

    c.dotted(i_tip, i_edge, color="muted", width=1.8, dash="2.2,3.6")
    c.dotted(j_tip, j_edge, color="muted", width=1.8, dash="2.2,3.6")
    c.point(i_edge[0], i_edge[1], color="black", r=3.8)
    c.point(j_edge[0], j_edge[1], color="black", r=3.8)

    c.vector(O, n_tip, color="sky", width=2.2)
    c.label(n_tip[0] - 12.0, n_tip[1] + 10.0, "\\hat{n}", color="black", size=16.0, math=True, anchor="end")

    c.vector(O, i_tip, color="ink", width=2.1)
    c.label(i_tip[0] - 10.0, i_tip[1] - 12.0, "\\hat{i}", color="black", size=16.0, math=True, anchor="middle")

    c.vector(O, j_tip, color="ink", width=2.1)
    c.label(j_tip[0] - 8.0, j_tip[1] - 10.0, "\\hat{j}", color="black", size=16.0, math=True, anchor="end")

    wt = math.radians(-46.0)
    r3 = np.array([math.cos(wt), math.sin(wt), 0.0])
    P = sp.project(r3)[:2]
    t3 = np.array([-math.sin(wt), math.cos(wt), 0.0]) * (-0.52)
    v_tip = sp.project(r3 + t3)[:2]
    a_tip = sp.project(0.66 * r3)[:2]

    c.angle_arc(O, i_tip, P, r=28.0, label="\\omega t", color="muted", fill_opacity=0.22, label_size=14.0, label_radius_factor=1.65)

    # r(t) runs from O to P; a(t) overlays cleanly inward from P to a_tip
    c.vector(O, P, color="red", width=2.2)
    mid_r = (O[0] + 0.50 * (P[0] - O[0]), O[1] + 0.50 * (P[1] - O[1]))
    c.label(mid_r[0] + 10.0, mid_r[1] - 10.0, "\\vec{r}(t)", color="black", size=15.0, math=True, anchor="start")

    c.vector(P, a_tip, color="teal", width=2.5)
    c.label(0.5 * (P[0] + a_tip[0]) + 14.0, 0.5 * (P[1] + a_tip[1]) - 10.0, "\\vec{a}(t)", color="black", size=15.0, math=True, anchor="start")

    c.vector(P, v_tip, color="red", width=2.2)
    c.label(v_tip[0] + 16.0, v_tip[1] + 18.0, "\\vec{v}(t)", color="black", size=15.0, math=True, anchor="middle")

    c.point(P[0], P[1], label="Planet", color="black", r=4.5, offset=(7, 16), avoid_collisions=False)

    # Right-column kinematics formulas with clean separation from the dotted ellipse
    c.label(755.0, 88.0, "\\vec{v}(t) = v_0(\\cos(\\omega t)\\,\\hat{i} + \\sin(\\omega t)\\,\\hat{j})", color="black", size=14.5, math=True, anchor="middle", halo=False)
    c.label(755.0, 194.0, "\\vec{a}(t) = dv/dt = v_0(-\\omega\\sin(\\omega t)\\,\\hat{i} + \\omega\\cos(\\omega t)\\,\\hat{j})", color="black", size=13.5, math=True, anchor="middle", halo=False)
    c.label(755.0, 305.0, "|\\vec{a}| = v_0\\omega\\sqrt{\\sin^2(\\omega t) + \\cos^2(\\omega t)} = v_0\\omega", color="black", size=14.0, math=True, anchor="middle", halo=False)

    return c


def rasterize_svgs(svg_paths: list[Path], out_pngs: list[Path], scale: float = 2.0) -> None:
    """Rasterize SVGs using headless Chromium so font & vector rendering matches real browsers 1:1."""
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1600, "height": 1200}, device_scale_factor=scale)
        for svg_p, png_p in zip(svg_paths, out_pngs):
            svg_txt = svg_p.read_text(encoding="utf-8")
            page.set_content(f"<!doctype html><html><body style='margin:0;padding:0;background:#fff'>{svg_txt}</body></html>")
            el = page.locator("svg").first
            el.screenshot(path=str(png_p))
        browser.close()


def fit_box(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    """Letterbox image crisply onto a white tile preserving aspect ratio."""
    canvas = Image.new("RGB", (target_w, target_h), (255, 255, 255))
    im = img.convert("RGB")
    scale = min((target_w - 16) / im.width, (target_h - 16) / im.height)
    nw, nh = max(1, int(im.width * scale)), max(1, int(im.height * scale))
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas.paste(resized, ((target_w - nw) // 2, (target_h - nh) // 2))
    return canvas


def main() -> int:
    CALIB_DIR.mkdir(parents=True, exist_ok=True)
    specs = [
        ("q4_usaaao_2025", "USAAAO 2025 Q04 — Hohmann Transfer (Orbit2D)", REPO_ROOT / "assets/img/USAAAO_2025/Q04_USAAAO_2025.jpeg", build_calib_q4_2025),
        ("q26_usaaao_2025", "USAAAO 2025 Q26 — 3D Inclined Orbits (Sphere3D)", REPO_ROOT / "assets/img/USAAAO_2025/Q26_USAAAO_2025.jpeg", build_calib_q26_2025),
        ("q1_usaaao_2026", "USAAAO 2026 Q01 — Circular Kinematics (3D Vectors)", REPO_ROOT / "assets/img/USAAAO_2026/Q01_USAAAO_2026.jpeg", build_calib_q1_2026),
    ]

    svg_paths, png_paths = [], []
    for uid, _title, _orig, builder in specs:
        c = builder()
        sp = CALIB_DIR / f"{uid}_clone.svg"
        pp = CALIB_DIR / f"{uid}_clone.png"
        c.save(sp)
        svg_paths.append(sp)
        png_paths.append(pp)
        print(f"Generated {sp.relative_to(REPO_ROOT)} ({sp.stat().st_size / 1024:.1f} KB)")

    rasterize_svgs(svg_paths, png_paths, scale=2.0)

    # Assemble high-res side-by-side calibration poster
    col_w, row_h = 840, 480
    hdr_h = 64
    sub_h = 34
    pad = 24
    total_w = pad * 3 + col_w * 2
    total_h = hdr_h + len(specs) * (sub_h + row_h + pad) + pad

    sheet = Image.new("RGB", (total_w, total_h), (244, 246, 250))
    draw = ImageDraw.Draw(sheet)

    try:
        font_title = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 24)
        font_sub = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 16)
        font_tag = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 14)
    except OSError:
        font_title = font_sub = font_tag = ImageFont.load_default()

    draw.text((pad, 18), "Wave F0.3 — GeoGebra vs. ggb_engine.py Side-by-Side Calibration Sheet", fill=(20, 24, 34), font=font_title)

    y = hdr_h
    for (uid, title, orig_path, _), svg_p, clone_png in zip(specs, svg_paths, png_paths):
        kb = svg_p.stat().st_size / 1024.0
        draw.text((pad, y + 6), f"{title}   |   Original GeoGebra ({orig_path.name})", fill=(35, 42, 56), font=font_sub)
        draw.text((pad * 2 + col_w, y + 6), f"ggb_engine.py Vector Clone ({svg_p.name}, {kb:.1f} KB)", fill=(25, 92, 168), font=font_sub)
        y += sub_h

        left_tile = fit_box(Image.open(orig_path), col_w, row_h)
        right_tile = fit_box(Image.open(clone_png), col_w, row_h)

        sheet.paste(left_tile, (pad, y))
        sheet.paste(right_tile, (pad * 2 + col_w, y))
        draw.rectangle([pad, y, pad + col_w, y + row_h], outline=(195, 202, 214), width=2)
        draw.rectangle([pad * 2 + col_w, y, pad * 2 + col_w * 2, y + row_h], outline=(29, 99, 184), width=2)
        y += row_h + pad

    OUT_SHEET.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT_SHEET, format="PNG", optimize=True)
    print(f"Saved side-by-side calibration sheet -> {OUT_SHEET.relative_to(REPO_ROOT)} ({OUT_SHEET.stat().st_size / 1024:.0f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
