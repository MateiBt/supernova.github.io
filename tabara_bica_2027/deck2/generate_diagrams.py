"""Generate 6 high-DPI dark-theme astronomy diagrams (Romanian) + transit graphic + QR code
for Lecture 2: Tabara Marin Dacian Bica 2027 (Juniori J2).
"""
import math
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Wedge, Circle, Polygon, Arc
import qrcode
from PIL import Image

OUT_DIR = r"D:\supernova.github.io\tabara_bica_2027\deck2\assets"
os.makedirs(OUT_DIR, exist_ok=True)

BG = "#0D1117"
CARD = "#161B22"
BORDER = "#2A3444"
WHITE = "#FFFFFF"
SEC = "#CBD5E1"
MUTED = "#8B98A9"
CYAN = "#35E6FF"
GOLD = "#FFCF5C"
SUN_CORE = "#FFF2B2"
SUN_EDGE = "#F59E0B"
VIOLET = "#B39CD0"
MINT = "#2BE38A"
CRIMSON = "#FF6B6B"
BLOOD = "#C93B2B"
EARTH_BLUE = "#38BDF8"
MOON_LIT = "#E2E8F0"
MOON_DARK = "#1E293B"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "text.color": WHITE,
    "axes.edgecolor": BORDER,
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
    "savefig.edgecolor": BG,
})


def draw_glow_circle(ax, cx, cy, r, core_color, edge_color, glow_color, zorder=5):
    for mult, alpha in [(1.95, 0.05), (1.60, 0.09), (1.32, 0.16), (1.13, 0.28)]:
        ax.add_patch(Circle((cx, cy), r * mult, facecolor=glow_color, edgecolor="none", alpha=alpha, zorder=zorder - 1))
    ax.add_patch(Circle((cx, cy), r, facecolor=edge_color, edgecolor="none", zorder=zorder))
    ax.add_patch(Circle((cx - r * 0.12, cy + r * 0.12), r * 0.78, facecolor=core_color, edgecolor="none", alpha=0.85, zorder=zorder + 0.1))


def draw_phase_disc(ax, cx, cy, r, phase_deg, zorder=8):
    ax.add_patch(Circle((cx, cy), r, facecolor=MOON_DARK, edgecolor="#64748B", lw=1.2, zorder=zorder))
    p = phase_deg % 360.0
    if abs(p) < 1e-3 or abs(p - 360.0) < 1e-3:
        return
    if abs(p - 180.0) < 1e-3:
        ax.add_patch(Circle((cx, cy), r * 0.96, facecolor=MOON_LIT, edgecolor="none", zorder=zorder + 0.2))
        return

    t = np.linspace(-math.pi / 2, math.pi / 2, 80)
    if p < 180.0:
        x_outer = cx + r * 0.96 * np.cos(t)
        y_outer = cy + r * 0.96 * np.sin(t)
        k = math.cos(math.radians(p))
        x_term = cx + r * 0.96 * k * np.cos(t[::-1])
        y_term = cy + r * 0.96 * np.sin(t[::-1])
    else:
        x_outer = cx - r * 0.96 * np.cos(t)
        y_outer = cy + r * 0.96 * np.sin(t)
        k = math.cos(math.radians(p))
        x_term = cx - r * 0.96 * k * np.cos(t[::-1])
        y_term = cy + r * 0.96 * np.sin(t[::-1])

    pts = np.column_stack([np.concatenate([x_outer, x_term]), np.concatenate([y_outer, y_term])])
    ax.add_patch(Polygon(pts, closed=True, facecolor=MOON_LIT, edgecolor="none", zorder=zorder + 0.2))
    ax.add_patch(Circle((cx, cy), r, facecolor="none", edgecolor="#94A3B8", lw=1.1, zorder=zorder + 0.4))


def draw_starfield(ax, xlim, ylim, n=45, seed=42):
    rng = np.random.default_rng(seed)
    xs = rng.uniform(xlim[0], xlim[1], n)
    ys = rng.uniform(ylim[0], ylim[1], n)
    ss = rng.uniform(1.5, 9.0, n)
    al = rng.uniform(0.12, 0.42, n)
    for x, y, s, a in zip(xs, ys, ss, al):
        ax.scatter(x, y, s=s, color=WHITE, alpha=a, edgecolors="none", zorder=0)


# ==============================================================================
# 1. d2_angular_size.png
# ==============================================================================
def make_angular_size():
    fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=300)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    draw_starfield(ax, (0, 10.5), (1.7, 6.2), n=45, seed=11)

    ex, ey = 9.25, 3.85
    sx, sy = 1.65, 3.85
    Rs = 1.12
    L = ex - sx
    sin_a = Rs / L
    alpha = math.asin(sin_a)
    Lm = 2.35
    mx = ex - Lm
    my = ey
    Rm = Lm * sin_a

    tx_s = sx + Rs * math.sin(alpha)
    ty_s_top = sy + Rs * math.cos(alpha)
    ty_s_bot = sy - Rs * math.cos(alpha)
    ax.add_patch(Polygon([(ex, ey), (tx_s, ty_s_top), (tx_s, ty_s_bot)],
                         closed=True, facecolor=CYAN, alpha=0.09, edgecolor="none", zorder=1))

    ax.plot([ex, tx_s], [ey, ty_s_top], color=CYAN, lw=1.8, ls="--", alpha=0.9, zorder=3)
    ax.plot([ex, tx_s], [ey, ty_s_bot], color=CYAN, lw=1.8, ls="--", alpha=0.9, zorder=3)
    ax.plot([sx, ex], [sy, ey], color=MUTED, lw=0.9, ls=":", alpha=0.55, zorder=2)

    draw_glow_circle(ax, sx, sy, Rs, SUN_CORE, GOLD, SUN_EDGE, zorder=5)
    ax.add_patch(Circle((mx, my), Rm, facecolor=MOON_LIT, edgecolor=WHITE, lw=1.2, zorder=6))
    ax.add_patch(Circle((ex, ey), 0.32, facecolor="#1D4ED8", edgecolor=EARTH_BLUE, lw=1.8, zorder=6))
    ax.add_patch(Circle((ex, ey), 0.08, facecolor=CYAN, edgecolor=WHITE, lw=1.0, zorder=7))

    # Angle arc near Earth + clean pill badge INSIDE wide cone (no arrow crossing Moon!)
    arc_r = 1.05
    deg_a = math.degrees(alpha)
    ax.add_patch(Arc((ex, ey), 2 * arc_r, 2 * arc_r, angle=0, theta1=180 - deg_a, theta2=180 + deg_a,
                     color=CYAN, lw=2.3, zorder=7))
    ax.text(ex - arc_r - 0.16, ey, r"$\theta$", color=CYAN, fontsize=13.5, fontweight="bold",
            ha="right", va="center", zorder=9)
    ax.text(4.85, ey, r"$\theta \approx 0,5^\circ$ (30')",
            color=CYAN, fontsize=14, fontweight="bold", ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.32", facecolor=BG, edgecolor=CYAN, lw=1.35, alpha=0.96), zorder=9)

    ax.text(sx, sy + Rs + 0.32, "SOARELE", color=GOLD, fontsize=13, fontweight="bold", ha="center")
    ax.text(sx, sy + Rs + 0.06, r"$D_\odot \approx 1.392.000\ \mathrm{km}$ (~400 × $D_{\mathrm{L}}$)",
            color=SEC, fontsize=10.2, ha="center")

    ax.text(mx, my + Rm + 0.62, "LUNA", color=WHITE, fontsize=12.5, fontweight="bold", ha="center")
    ax.text(mx, my + Rm + 0.36, r"$D_{\mathrm{L}} \approx 3.475\ \mathrm{km}$", color=SEC, fontsize=10.2, ha="center")
    ax.plot([mx, mx], [my + Rm + 0.05, my + Rm + 0.28], color=MUTED, lw=1.1)

    ax.text(ex, ey + 0.58, "PĂMÂNT", color=EARTH_BLUE, fontsize=12.5, fontweight="bold", ha="center")
    ax.text(ex, ey - 0.54, "Observator", color=MUTED, fontsize=10, ha="center")

    y_dm = 2.66
    ax.annotate("", xy=(mx, y_dm), xytext=(ex, y_dm),
                arrowprops=dict(arrowstyle="<->", color=WHITE, lw=1.6))
    ax.text((mx + ex) / 2, y_dm - 0.13, r"$d_{\mathrm{L}} \approx 384.400\ \mathrm{km}$",
            color=WHITE, fontsize=10.5, fontweight="bold", ha="center", va="top")

    y_ds = 2.00
    ax.annotate("", xy=(sx, y_ds), xytext=(ex, y_ds),
                arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.8))
    ax.text((sx + ex) / 2, y_ds - 0.12, r"$d_\odot \approx 150.000.000\ \mathrm{km}$ (~400 × $d_{\mathrm{L}}$)",
            color=GOLD, fontsize=11, fontweight="bold", ha="center", va="top")

    strip = patches.FancyBboxPatch((0.4, 0.15), 9.7, 1.28, boxstyle="round,pad=0.06,rounding_size=0.14",
                                   facecolor=CARD, edgecolor=BORDER, lw=1.2, zorder=2)
    ax.add_patch(strip)
    ax.text(0.68, 1.15, "DIAMETRU APARENT PE CER (ORBITA ELIPTICĂ A LUNII):",
            color=CYAN, fontsize=9.8, fontweight="bold", ha="left", va="center", zorder=4)

    items = [
        (2.15, 0.34, MOON_LIT, WHITE, "Lună la Perigeu", "363.300 km · 32,9'", MINT),
        (5.25, 0.33, GOLD, SUN_EDGE, "Discul Solar (mediu)", "1 UA · 32,0'", GOLD),
        (8.35, 0.30, "#94A3B8", MUTED, "Lună la Apogeu", "405.500 km · 29,5'", CRIMSON),
    ]
    for cx, r, fc, ec, title, sub, col in items:
        ax.add_patch(Circle((cx - 0.85, 0.57), r, facecolor=fc, edgecolor=ec, lw=1.4, zorder=4))
        ax.text(cx - 0.35, 0.68, title, color=col, fontsize=10.5, fontweight="bold", ha="left", va="center", zorder=4)
        ax.text(cx - 0.35, 0.41, sub, color=SEC, fontsize=9.5, ha="left", va="center", zorder=4)

    ax.text(5.25, 5.96, "SCHEMA NEPROPORȚIONALĂ · COINCIDENȚA DIAMETRELOR UNGHIULARE",
            color=MUTED, fontsize=9.2, fontweight="bold", ha="center", va="top")

    plt.tight_layout(pad=0.08)
    plt.savefig(os.path.join(OUT_DIR, "d2_angular_size.png"), dpi=300, facecolor=BG)
    plt.close(fig)


# ==============================================================================
# 2. d2_sidereal_vs_synodic.png
# ==============================================================================
def make_sidereal_vs_synodic():
    fig, ax = plt.subplots(figsize=(10.5, 6.4), dpi=300)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.4)
    ax.axis("off")
    draw_starfield(ax, (0, 10.5), (0, 6.4), n=55, seed=22)

    sx, sy = 1.55, 1.15
    draw_glow_circle(ax, sx, sy, 0.66, SUN_CORE, GOLD, SUN_EDGE, zorder=5)
    ax.text(sx, sy - 0.94, "SOARELE", color=GOLD, fontsize=12, fontweight="bold", ha="center")

    R_orb = 5.60
    th1 = math.radians(7.0)
    th2 = math.radians(36.0)

    t_arc = np.linspace(math.radians(-4), math.radians(48), 120)
    ax.plot(sx + R_orb * np.cos(t_arc), sy + R_orb * np.sin(t_arc),
            color=EARTH_BLUE, lw=2.0, ls="--", alpha=0.55, zorder=1)

    e1x, e1y = sx + R_orb * math.cos(th1), sy + R_orb * math.sin(th1)
    e2x, e2y = sx + R_orb * math.cos(th2), sy + R_orb * math.sin(th2)

    th_mid = (th1 + th2) / 2
    ax.annotate("", xy=(sx + R_orb * math.cos(th_mid + 0.06), sy + R_orb * math.sin(th_mid + 0.06)),
                xytext=(sx + R_orb * math.cos(th_mid - 0.06), sy + R_orb * math.sin(th_mid - 0.06)),
                arrowprops=dict(arrowstyle="->", color=EARTH_BLUE, lw=2.2), zorder=4)
    ax.text(sx + (R_orb + 0.42) * math.cos(th_mid), sy + (R_orb + 0.42) * math.sin(th_mid) - 0.05,
            "Orbita Pământului\n(~27° într-o lună)", color=EARTH_BLUE, fontsize=10.2, fontweight="bold",
            ha="left", va="center")

    r_m = 1.08

    # Position 1
    ax.add_patch(Circle((e1x, e1y), r_m, facecolor="none", edgecolor=MUTED, lw=1.3, ls=":", zorder=2))
    ax.add_patch(Circle((e1x, e1y), 0.25, facecolor="#1D4ED8", edgecolor=EARTH_BLUE, lw=1.8, zorder=6))
    ax.text(e1x + 0.38, e1y - 0.30, "Pământ\n(Ziua 0)", color=WHITE, fontsize=10.2, fontweight="bold", ha="left", va="top")

    dir1 = th1 + math.pi
    m1x, m1y = e1x + r_m * math.cos(dir1), e1y + r_m * math.sin(dir1)
    ax.plot([sx + 0.78 * math.cos(th1), e1x], [sy + 0.78 * math.sin(th1), e1y],
            color=GOLD, lw=1.6, alpha=0.85, zorder=2)
    ax.add_patch(Circle((m1x, m1y), 0.13, facecolor=GOLD, edgecolor=WHITE, lw=1.2, zorder=7))
    ax.text(m1x - 0.10, m1y - 0.25, "Lună Nouă\n(start)", color=GOLD, fontsize=9.8, fontweight="bold", ha="center", va="top")

    # Parallel line from E2 in direction dir1 (sidereal alignment!)
    ux, uy = math.cos(dir1), math.sin(dir1)
    ax.plot([e2x, e2x + 3.05 * ux], [e2y, e2y + 3.05 * uy], color=CYAN, lw=1.8, ls="--", zorder=3)
    ax.annotate("", xy=(e2x + 3.22 * ux, e2y + 3.22 * uy), xytext=(e2x + 2.45 * ux, e2y + 2.45 * uy),
                arrowprops=dict(arrowstyle="->", color=CYAN, lw=2.0), zorder=4)
    ax.text(e2x + 3.15 * ux - 0.35, e2y + 3.15 * uy + 0.30, "Direcție paralelă\nspre aceeași stea",
            color=CYAN, fontsize=9.4, fontweight="bold", ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.22", facecolor=BG, edgecolor=CYAN, lw=0.9, alpha=0.92))

    # Position 2
    ax.add_patch(Circle((e2x, e2y), r_m, facecolor="none", edgecolor=SEC, lw=1.4, ls=":", zorder=2))
    ax.add_patch(Circle((e2x, e2y), 0.25, facecolor="#1D4ED8", edgecolor=EARTH_BLUE, lw=1.8, zorder=6))
    ax.text(e2x + 0.42, e2y + 0.15, "Pământ\n(~1 lună mai târziu)", color=WHITE, fontsize=10.2, fontweight="bold", ha="left", va="bottom")

    dir2 = th2 + math.pi
    ax.plot([sx + 0.78 * math.cos(th2), e2x], [sy + 0.78 * math.sin(th2), e2y],
            color=GOLD, lw=1.8, alpha=0.9, zorder=2)

    m2_sid_x, m2_sid_y = e2x + r_m * math.cos(dir1), e2y + r_m * math.sin(dir1)
    ax.add_patch(Circle((m2_sid_x, m2_sid_y), 0.13, facecolor=CYAN, edgecolor=WHITE, lw=1.2, zorder=7))

    m2_syn_x, m2_syn_y = e2x + r_m * math.cos(dir2), e2y + r_m * math.sin(dir2)
    ax.add_patch(Circle((m2_syn_x, m2_syn_y), 0.13, facecolor=GOLD, edgecolor=WHITE, lw=1.2, zorder=7))

    t_extra = np.linspace(dir1, dir2, 40)
    ax.plot(e2x + r_m * np.cos(t_extra), e2y + r_m * np.sin(t_extra), color=CRIMSON, lw=4.2, zorder=6)
    ax.add_patch(Wedge((e2x, e2y), r_m, math.degrees(dir1), math.degrees(dir2),
                       facecolor=CRIMSON, alpha=0.24, edgecolor="none", zorder=2))

    # CCW direction indicator cleanly on right-top of Moon orbit 2
    t_arr = math.radians(52)
    ax.annotate("", xy=(e2x + r_m * math.cos(t_arr + 0.14), e2y + r_m * math.sin(t_arr + 0.14)),
                xytext=(e2x + r_m * math.cos(t_arr - 0.14), e2y + r_m * math.sin(t_arr - 0.14)),
                arrowprops=dict(arrowstyle="->", color=SEC, lw=1.8), zorder=5)
    ax.text(e2x + 0.65, e2y + r_m + 0.16, "Revoluție antiorară (360°)", color=SEC, fontsize=9.2, ha="left")

    # Non-overlapping callout boxes neatly stacked on left
    ax.annotate("Lună siderală: 27,32 zile\n(360° față de stele)",
                xy=(m2_sid_x + 0.04, m2_sid_y + 0.12), xytext=(3.85, 5.42),
                color=CYAN, fontsize=10.2, fontweight="bold", ha="center",
                bbox=dict(boxstyle="round,pad=0.28", facecolor=CARD, edgecolor=CYAN, lw=1.3),
                arrowprops=dict(arrowstyle="->", color=CYAN, lw=1.5, connectionstyle="arc3,rad=-0.12"), zorder=9)

    ax.annotate("Arc suplimentar ~27°\n(+2,21 zile)",
                xy=(e2x + r_m * math.cos((dir1 + dir2) / 2) - 0.05, e2y + r_m * math.sin((dir1 + dir2) / 2)),
                xytext=(1.65, 3.65),
                color=CRIMSON, fontsize=10.2, fontweight="bold", ha="center",
                bbox=dict(boxstyle="round,pad=0.26", facecolor=CARD, edgecolor=CRIMSON, lw=1.3),
                arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.6, connectionstyle="arc3,rad=0.05"), zorder=9)

    ax.annotate("Lună sinodică: 29,53 zile\n(din nou Lună Nouă!)",
                xy=(m2_syn_x - 0.08, m2_syn_y - 0.09), xytext=(2.85, 2.52),
                color=GOLD, fontsize=10.2, fontweight="bold", ha="center",
                bbox=dict(boxstyle="round,pad=0.28", facecolor=CARD, edgecolor=GOLD, lw=1.3),
                arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.5, connectionstyle="arc3,rad=0.12"), zorder=9)

    ax.add_patch(Arc((sx, sy), 3.1, 3.1, angle=0, theta1=7, theta2=36, color=EARTH_BLUE, lw=1.5, ls="--"))
    ax.text(sx + 1.80, sy + 0.72, "~27°", color=EARTH_BLUE, fontsize=10.5, fontweight="bold")

    ax.text(5.25, 6.22, "DE CE LUNA SINODICĂ (29,53 ZILE) > LUNA SIDERALĂ (27,32 ZILE)",
            color=MUTED, fontsize=9.5, fontweight="bold", ha="center", va="top")

    plt.tight_layout(pad=0.06)
    plt.savefig(os.path.join(OUT_DIR, "d2_sidereal_vs_synodic.png"), dpi=300, facecolor=BG)
    plt.close(fig)


# ==============================================================================
# 3. d2_moon_phases_clock.png
# ==============================================================================
def make_moon_phases_clock():
    fig, ax = plt.subplots(figsize=(10.6, 8.4), dpi=300)
    ax.set_xlim(-5.5, 5.95)
    ax.set_ylim(-4.55, 4.65)
    ax.set_aspect("equal")
    ax.axis("off")
    draw_starfield(ax, (-5.5, 5.95), (-4.55, 4.65), n=65, seed=33)

    for y in [-2.6, -1.3, 0.0, 1.3, 2.6]:
        ax.annotate("", xy=(4.58, y), xytext=(5.68, y),
                    arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=2.2, mutation_scale=16), zorder=2)
    ax.text(5.32, 3.55, "LUMINA\nSOARELUI", color=GOLD, fontsize=12.5, fontweight="bold", ha="center", va="center")
    ax.text(5.32, -3.55, "(spre Soare\n→)", color=GOLD, fontsize=10, fontweight="bold", ha="center", va="center", alpha=0.85)

    Re = 0.84
    ax.add_patch(Wedge((0, 0), Re, -90, 90, facecolor="#2563EB", edgecolor=EARTH_BLUE, lw=1.6, zorder=5))
    ax.add_patch(Wedge((0, 0), Re, 90, 270, facecolor="#0F172A", edgecolor="#475569", lw=1.6, zorder=5))
    ax.plot([0, 0], [-Re, Re], color=CYAN, lw=1.0, ls=":", alpha=0.6, zorder=6)
    ax.text(0, 0, "Pământ\n(Pol N)", color=WHITE, fontsize=9.8, fontweight="bold", ha="center", va="center", zorder=8)

    ax.add_patch(Arc((0, 0), 2 * (Re + 0.16), 2 * (Re + 0.16), angle=0, theta1=18, theta2=72,
                     color=CYAN, lw=1.8, zorder=7))
    ax.annotate("", xy=((Re + 0.16) * math.cos(math.radians(74)), (Re + 0.16) * math.sin(math.radians(74))),
                xytext=((Re + 0.16) * math.cos(math.radians(64)), (Re + 0.16) * math.sin(math.radians(64))),
                arrowprops=dict(arrowstyle="->", color=CYAN, lw=1.8), zorder=7)

    hour_labels = [
        ("12:00", GOLD, (1.28, 0.0)),
        ("18:00", CYAN, (0.0, 1.24)),
        ("00:00", VIOLET, (-1.30, 0.0)),
        ("06:00", MINT, (0.0, -1.24)),
    ]
    for htxt, col, (hx, hy) in hour_labels:
        ax.text(hx, hy, htxt, color=col, fontsize=11.5, fontweight="bold", ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.22", facecolor=CARD, edgecolor=col, lw=1.3), zorder=9)

    R_orb = 2.38
    ax.add_patch(Circle((0, 0), R_orb, facecolor="none", edgecolor="#334155", lw=1.8, ls="--", zorder=1))
    for a_deg in [24, 114, 204, 294]:
        a1, a2 = math.radians(a_deg - 4), math.radians(a_deg + 5)
        ax.annotate("", xy=(R_orb * math.cos(a2), R_orb * math.sin(a2)),
                    xytext=(R_orb * math.cos(a1), R_orb * math.sin(a1)),
                    arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.5), zorder=2)

    phases = [
        (0,   "Lună Nouă",            "culm. 12:00", GOLD,   "center"),
        (45,  "Seceră\ncrescătoare",  "~15:00",      SEC,    "left"),
        (90,  "Primul Pătrar",        "culm. 18:00", CYAN,   "center"),
        (135, "Giboasă\ncrescătoare", "~21:00",      SEC,    "right"),
        (180, "Lună Plină",           "culm. 00:00", VIOLET, "right"),
        (225, "Giboasă\ndescresc.",   "~03:00",      SEC,    "right"),
        (270, "Ultimul Pătrar",       "culm. 06:00", MINT,   "center"),
        (315, "Seceră\ndescresc.",    "~09:00",      SEC,    "left"),
    ]

    for ang, name, tstr, col, ha in phases:
        rad = math.radians(ang)
        mx, my = R_orb * math.cos(rad), R_orb * math.sin(rad)

        rm_orb = 0.26
        ax.add_patch(Wedge((mx, my), rm_orb, -90, 90, facecolor=MOON_LIT, edgecolor=WHITE, lw=0.9, zorder=6))
        ax.add_patch(Wedge((mx, my), rm_orb, 90, 270, facecolor=MOON_DARK, edgecolor="#64748B", lw=0.9, zorder=6))

        if ang == 0:
            vx, vy = 3.55, 0.0
        elif ang == 180:
            vx, vy = -3.45, 0.0
        elif ang == 90:
            vx, vy = 0.0, 3.24
        elif ang == 270:
            vx, vy = 0.0, -3.24
        else:
            vx, vy = 3.34 * math.cos(rad), 3.34 * math.sin(rad)

        ax.plot([mx + rm_orb * 1.1 * math.cos(rad), vx - 0.36 * math.cos(rad)],
                [my + rm_orb * 1.1 * math.sin(rad), vy - 0.36 * math.sin(rad)],
                color=BORDER, lw=1.0, zorder=2)

        draw_phase_disc(ax, vx, vy, 0.33, ang, zorder=8)

        if ang == 0:
            tx, ty = vx, vy - 0.68
        elif ang == 90:
            tx, ty = vx, vy + 0.72
        elif ang == 270:
            tx, ty = vx, vy - 0.68
        elif ang == 180:
            tx, ty = vx - 0.52, vy + 0.08
        else:
            tx = vx + (0.50 if math.cos(rad) > 0 else -0.50)
            ty = vy + (0.10 if math.sin(rad) > 0 else -0.10)

        is_main = ang in (0, 90, 180, 270)
        ax.text(tx, ty + (0.12 if is_main else 0.08), name,
                color=col if is_main else WHITE,
                fontsize=11.0 if is_main else 9.6,
                fontweight="bold",
                ha=ha, va="center", zorder=10)
        ax.text(tx, ty - (0.20 if is_main else 0.30), tstr,
                color=col if is_main else MUTED,
                fontsize=9.4 if is_main else 8.8,
                fontweight="bold" if is_main else "normal",
                ha=ha, va="center", zorder=10)

    # Clean non-colliding corner legends
    ax.text(-5.35, 4.42, "Vedere de deasupra Polului Nord\nRotație & revoluție antiorară",
            color=MUTED, fontsize=9.0, fontweight="bold", ha="left", va="top")
    ax.text(-5.35, -4.40, "Cerc interior: Luna în spațiu  |  Cerc exterior: faza văzută de pe Pământ",
            color=SEC, fontsize=8.8, ha="left", va="bottom")

    plt.tight_layout(pad=0.05)
    plt.savefig(os.path.join(OUT_DIR, "d2_moon_phases_clock.png"), dpi=300, facecolor=BG)
    plt.close(fig)


# ==============================================================================
# 4. d2_orbital_tilt_nodes.png
# ==============================================================================
def make_orbital_tilt_nodes():
    fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=300)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    draw_starfield(ax, (0, 10.5), (0, 6.2), n=50, seed=44)

    cx, cy = 3.65, 3.25
    R = 2.68
    i_rad = math.radians(22.0)
    phi = np.linspace(0, 2 * math.pi, 300)

    def proj(x, y, z):
        az = math.radians(-22)
        el = math.radians(21)
        x1 = x * math.cos(az) - y * math.sin(az)
        y1 = x * math.sin(az) + y * math.cos(az)
        return cx + x1, cy + y1 * math.sin(el) + z * math.cos(el)

    ex3, ey3 = proj(R * np.cos(phi), R * np.sin(phi), np.zeros_like(phi))
    ax.fill(ex3, ey3, color=CYAN, alpha=0.09, zorder=1)
    ax.plot(ex3, ey3, color=CYAN, lw=2.0, alpha=0.82, zorder=2)

    mx3, my3 = proj(R * np.cos(phi), R * np.sin(phi) * math.cos(i_rad), R * np.sin(phi) * math.sin(i_rad))
    above = np.sin(phi) >= 0
    below = np.sin(phi) <= 0
    ax.plot(mx3[below], my3[below], color=GOLD, lw=2.3, ls="--", alpha=0.75, zorder=3)
    ax.plot(mx3[above], my3[above], color=GOLD, lw=2.8, ls="-", alpha=0.98, zorder=6)

    top_m = proj(0, R * math.cos(i_rad), R * math.sin(i_rad))
    top_e = proj(0, R, 0)
    ax.plot([top_e[0], top_m[0]], [top_e[1], top_m[1]], color=CRIMSON, lw=1.8, ls=":", zorder=5)
    ax.plot([cx, top_e[0]], [cy, top_e[1]], color=CYAN, lw=1.1, ls=":", alpha=0.6, zorder=2)
    ax.plot([cx, top_m[0]], [cy, top_m[1]], color=GOLD, lw=1.1, ls=":", alpha=0.7, zorder=4)
    ax.text((top_e[0] + top_m[0]) / 2 + 0.14, (top_e[1] + top_m[1]) / 2 + 0.04,
            "5,14°", color=CRIMSON, fontsize=13.5, fontweight="bold", ha="left", va="center",
            bbox=dict(boxstyle="round,pad=0.22", facecolor=BG, edgecolor=CRIMSON, lw=1.2), zorder=9)

    n_asc = proj(R, 0, 0)
    n_desc = proj(-R, 0, 0)
    ax.plot([n_desc[0] - 0.30, n_asc[0] + 0.30],
            [n_desc[1] + 0.12, n_asc[1] - 0.12],
            color=WHITE, lw=2.0, ls="-.", alpha=0.9, zorder=5)

    ax.add_patch(Circle((cx, cy), 0.32, facecolor="#1D4ED8", edgecolor=EARTH_BLUE, lw=2.0, zorder=7))
    ax.text(cx, cy - 0.54, "Pământ", color=EARTH_BLUE, fontsize=11, fontweight="bold", ha="center", zorder=8)

    # Place Moon at phi = 128 deg (upper-left above ecliptic, well away from right sidebar card!)
    m_ang = math.radians(58)
    moon_pt = proj(R * math.cos(m_ang), R * math.sin(m_ang) * math.cos(i_rad), R * math.sin(m_ang) * math.sin(i_rad))
    ax.add_patch(Circle(moon_pt, 0.18, facecolor=MOON_LIT, edgecolor=WHITE, lw=1.2, zorder=8))
    ax.annotate("Luna\n(deasupra eclipticii)",
                xy=(moon_pt[0] + 0.12, moon_pt[1] + 0.14), xytext=(6.05, 5.15),
                color=WHITE, fontsize=9.8, fontweight="bold", ha="center", va="center",
                arrowprops=dict(arrowstyle="->", color=SEC, lw=1.3), zorder=9)

    ax.scatter([n_asc[0]], [n_asc[1]], s=110, color=MINT, edgecolors=WHITE, linewidths=1.5, zorder=9)
    ax.scatter([n_desc[0]], [n_desc[1]], s=110, color=VIOLET, edgecolors=WHITE, linewidths=1.5, zorder=9)

    ax.annotate("Nod ascendent", xy=(n_asc[0] + 0.04, n_asc[1] - 0.08), xytext=(6.20, 1.98),
                color=MINT, fontsize=10.2, fontweight="bold", ha="center",
                arrowprops=dict(arrowstyle="->", color=MINT, lw=1.3), zorder=9)
    ax.annotate("Nod descendent", xy=(n_desc[0] - 0.04, n_desc[1] + 0.08), xytext=(1.02, 4.42),
                color=VIOLET, fontsize=10.2, fontweight="bold", ha="center",
                arrowprops=dict(arrowstyle="->", color=VIOLET, lw=1.3), zorder=9)

    ax.text(cx - 1.32, cy + 0.28, "LINIA NODURILOR", color=WHITE, fontsize=9.5, fontweight="bold",
            rotation=-11, ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.18", facecolor=BG, edgecolor=BORDER, lw=0.8, alpha=0.90), zorder=8)

    ax.text(1.48, 1.62, "Planul eclipticii\n(orbita Pământ–Soare)", color=CYAN,
            fontsize=10.2, fontweight="bold", ha="center", zorder=8)
    ax.text(3.85, 5.26, "Orbita Lunii (înclinată cu 5,14°)", color=GOLD,
            fontsize=10.5, fontweight="bold", ha="center", zorder=8)

    # Right sidebar card
    card = patches.FancyBboxPatch((7.35, 0.55), 2.95, 5.15, boxstyle="round,pad=0.08,rounding_size=0.16",
                                  facecolor=CARD, edgecolor=BORDER, lw=1.3, zorder=2)
    ax.add_patch(card)
    ax.text(8.82, 5.42, "SEZOANE DE ECLIPSE", color=GOLD, fontsize=10.8, fontweight="bold", ha="center", zorder=4)
    ax.text(8.82, 5.10, "(de ~2 ori pe an)", color=SEC, fontsize=9.2, ha="center", zorder=4)

    ocx, ocy, oR = 8.82, 3.25, 1.02
    ax.add_patch(Circle((ocx, ocy), oR, facecolor="none", edgecolor=EARTH_BLUE, lw=1.4, ls="--", zorder=3))
    draw_glow_circle(ax, ocx, ocy, 0.22, SUN_CORE, GOLD, SUN_EDGE, zorder=5)

    for ex_m, ey_m, ok in [(ocx - oR, ocy, True), (ocx + oR, ocy, True),
                           (ocx, ocy + oR, False), (ocx, ocy - oR, False)]:
        col = MINT if ok else CRIMSON
        ax.add_patch(Circle((ex_m, ey_m), 0.12, facecolor="#1D4ED8", edgecolor=col, lw=1.6, zorder=6))
        ax.plot([ex_m - 0.28, ex_m + 0.28], [ey_m, ey_m], color=col, lw=2.2, zorder=7)

    ax.text(ocx, ocy + oR + 0.28, "Fără eclipse", color=CRIMSON, fontsize=9.0, fontweight="bold", ha="center", zorder=8)
    ax.text(ocx, ocy - oR - 0.30, "Fără eclipse", color=CRIMSON, fontsize=9.0, fontweight="bold", ha="center", zorder=8)
    ax.text(ocx - oR + 0.10, ocy + 0.28, "Sezon!", color=MINT, fontsize=8.8, fontweight="bold", ha="center", zorder=8)
    ax.text(ocx + oR - 0.10, ocy + 0.28, "Sezon!", color=MINT, fontsize=8.8, fontweight="bold", ha="center", zorder=8)

    ax.text(8.82, 1.48, "Linia nodurilor rămâne\naproape paralelă cu ea însăși.",
            color=SEC, fontsize=8.8, ha="center", va="center", zorder=4)
    ax.text(8.82, 0.90, "Eclipse apar DOAR când\nlinia nodurilor indică\nspre Soare!",
            color=MINT, fontsize=9.2, fontweight="bold", ha="center", va="center", zorder=4)

    ax.text(3.65, 6.02, "UNGHIUL DE 5,14° EXAGERAT PENTRU CLARITATE",
            color=MUTED, fontsize=9.0, fontweight="bold", ha="center", va="top")

    plt.tight_layout(pad=0.06)
    plt.savefig(os.path.join(OUT_DIR, "d2_orbital_tilt_nodes.png"), dpi=300, facecolor=BG)
    plt.close(fig)


# ==============================================================================
# 5. d2_solar_eclipse_types.png
# ==============================================================================
def make_solar_eclipse_types():
    fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=300)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    def draw_solar_panel(y0, title, badge_text, badge_col, is_total):
        panel = patches.FancyBboxPatch((0.2, y0), 10.1, 2.82, boxstyle="round,pad=0.04,rounding_size=0.14",
                                       facecolor=CARD, edgecolor=BORDER, lw=1.2, zorder=0)
        ax.add_patch(panel)
        ax.text(0.45, y0 + 2.52, title, color=WHITE, fontsize=12.0, fontweight="bold", ha="left", va="center", zorder=8)
        ax.text(9.95, y0 + 2.52, badge_text, color=badge_col, fontsize=10.2, fontweight="bold", ha="right", va="center",
                bbox=dict(boxstyle="round,pad=0.22", facecolor=BG, edgecolor=badge_col, lw=1.1), zorder=8)

        cy = y0 + 1.22
        sx, Rs = 1.25, 0.78
        ex, Re = 8.15, 0.62

        if is_total:
            mx, Rm = 6.25, 0.24
        else:
            mx, Rm = 5.45, 0.24

        m_u = -(Rs - Rm) / (mx - sx)
        x_apex = mx - Rm / m_u

        m_p = (Rs + Rm) / (mx - sx)
        x_end = ex + 0.10
        y_pen_top = cy + Rm + m_p * (x_end - mx)
        y_pen_bot = cy - Rm - m_p * (x_end - mx)

        ax.add_patch(Polygon([(mx, cy + Rm), (x_end, y_pen_top), (x_end, y_pen_bot), (mx, cy - Rm)],
                             closed=True, facecolor="#64748B", alpha=0.22, edgecolor="none", zorder=2))

        if is_total:
            x_hit = ex - Re + 0.04
            y_hit = Rm + m_u * (x_hit - mx)
            ax.add_patch(Polygon([(mx, cy + Rm), (x_hit, cy + y_hit), (x_hit, cy - y_hit), (mx, cy - Rm)],
                                 closed=True, facecolor="#020617", alpha=0.92, edgecolor="none", zorder=4))
            ax.plot([sx, x_hit], [cy + Rs, cy + y_hit], color=GOLD, lw=1.3, alpha=0.85, zorder=5)
            ax.plot([sx, x_hit], [cy - Rs, cy - y_hit], color=GOLD, lw=1.3, alpha=0.85, zorder=5)
            ax.scatter([ex - Re], [cy], s=75, color=CYAN, edgecolors=WHITE, linewidths=1.2, zorder=9)
            ax.text((mx + x_hit) / 2, cy, "UMBRĂ", color=WHITE, fontsize=8.8, fontweight="bold", ha="center", va="center", zorder=7)
            ax.text(6.92, cy + 0.68, "Penumbră\n(parțială)", color=SEC, fontsize=8.8, ha="center", va="center", zorder=7)
        else:
            ax.add_patch(Polygon([(mx, cy + Rm), (x_apex, cy), (mx, cy - Rm)],
                                 closed=True, facecolor="#020617", alpha=0.92, edgecolor="none", zorder=4))
            x_hit = ex - Re + 0.04
            y_ant = abs(m_u) * (x_hit - x_apex)
            ax.add_patch(Polygon([(x_apex, cy), (x_hit, cy + y_ant), (x_hit, cy - y_ant)],
                                 closed=True, facecolor=CRIMSON, alpha=0.28, edgecolor="none", zorder=4))
            ax.plot([sx, x_hit], [cy + Rs, cy - y_ant], color=GOLD, lw=1.3, alpha=0.85, zorder=5)
            ax.plot([sx, x_hit], [cy - Rs, cy + y_ant], color=GOLD, lw=1.3, alpha=0.85, zorder=5)
            ax.scatter([x_apex], [cy], s=42, color=CRIMSON, zorder=9)
            ax.text((mx + x_apex) / 2 - 0.15, cy, "Umbră", color=WHITE, fontsize=8.5, fontweight="bold", ha="center", va="center", zorder=7)
            ax.annotate("Antiumbră\n(vârful nu atinge Pământul!)",
                        xy=((x_apex + x_hit) / 2, cy - 0.06), xytext=(5.95, y0 + 0.36),
                        color=CRIMSON, fontsize=8.8, fontweight="bold", ha="center", va="center",
                        arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.3), zorder=9)

        ax.plot([sx, x_end], [cy - Rs, y_pen_top], color=MUTED, lw=0.9, ls="--", alpha=0.55, zorder=3)
        ax.plot([sx, x_end], [cy + Rs, y_pen_bot], color=MUTED, lw=0.9, ls="--", alpha=0.55, zorder=3)

        draw_glow_circle(ax, sx, cy, Rs, SUN_CORE, GOLD, SUN_EDGE, zorder=6)
        ax.text(sx, cy - Rs - 0.24, "Soare", color=GOLD, fontsize=9.8, fontweight="bold", ha="center", zorder=8)

        ax.add_patch(Circle((mx, cy), Rm, facecolor=MOON_DARK, edgecolor=SEC, lw=1.2, zorder=7))
        ax.add_patch(Wedge((mx, cy), Rm, 90, 270, facecolor=MOON_LIT, edgecolor="none", zorder=7.2))
        ax.text(mx, cy + Rm + 0.20, "Lună Nouă", color=WHITE, fontsize=9.2, fontweight="bold", ha="center", zorder=8)

        ax.add_patch(Circle((ex, cy), Re, facecolor="#1D4ED8", edgecolor=EARTH_BLUE, lw=1.7, zorder=7))
        ax.add_patch(Wedge((ex, cy), Re, -90, 90, facecolor="#0F172A", edgecolor="none", alpha=0.72, zorder=7.2))
        ax.text(ex, cy - Re - 0.24, "Pământ", color=EARTH_BLUE, fontsize=9.8, fontweight="bold", ha="center", zorder=8)

        ix, iy = 9.52, cy
        ax.add_patch(Circle((ix, iy), 0.56, facecolor=BG, edgecolor=BORDER, lw=1.1, zorder=6))
        if is_total:
            for r_c, a_c in [(0.45, 0.14), (0.37, 0.26), (0.31, 0.45)]:
                ax.add_patch(Circle((ix, iy), r_c, facecolor="#E0F2FE", edgecolor="none", alpha=a_c, zorder=7))
            ax.add_patch(Circle((ix, iy), 0.27, facecolor="#020617", edgecolor=CYAN, lw=0.8, zorder=8))
            ax.text(ix, iy - 0.78, "Coroană solară", color=CYAN, fontsize=8.6, fontweight="bold", ha="center", zorder=8)
        else:
            ax.add_patch(Circle((ix, iy), 0.34, facecolor=GOLD, edgecolor=SUN_EDGE, lw=1.0, zorder=7))
            ax.add_patch(Circle((ix, iy), 0.26, facecolor="#020617", edgecolor="none", zorder=8))
            ax.text(ix, iy - 0.78, "„Inel de foc”", color=GOLD, fontsize=8.6, fontweight="bold", ha="center", zorder=8)

    draw_solar_panel(3.22, "A. Eclipsă TOTALĂ de Soare", r"Perigeu (~363.000 km) · $\theta_{\mathrm{L}} > \theta_\odot$", CYAN, True)
    draw_solar_panel(0.18, "B. Eclipsă INELARĂ de Soare", r"Apogeu (~405.000 km) · $\theta_{\mathrm{L}} < \theta_\odot$", GOLD, False)

    plt.tight_layout(pad=0.05)
    plt.savefig(os.path.join(OUT_DIR, "d2_solar_eclipse_types.png"), dpi=300, facecolor=BG)
    plt.close(fig)


# ==============================================================================
# 6. d2_lunar_eclipse.png
# ==============================================================================
def make_lunar_eclipse():
    fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=300)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 5.8)
    ax.axis("off")
    draw_starfield(ax, (0, 10.5), (0, 5.8), n=55, seed=66)

    cy = 3.10
    sx, Rs_eff = 1.05, 0.88
    ex, Re = 4.10, 0.62
    m_u = -(Rs_eff - Re) / (ex - sx)
    x_m = 7.45
    x_end = 10.45
    y_u_end = max(0.04, Re + m_u * (x_end - ex))

    m_p = (Rs_eff + Re) / (ex - sx)
    y_p_end = Re + m_p * (x_end - ex)

    # Clip penumbra polygon smoothly to y in [1.15, 5.35] so it never spills over header/footer
    pen_poly = Polygon([(ex, cy + Re), (x_end, cy + y_p_end), (x_end, cy - y_p_end), (ex, cy - Re)],
                       closed=True, facecolor="#64748B", alpha=0.16, edgecolor="none", zorder=1)
    clip_rect = patches.Rectangle((0, 1.15), 10.5, 4.20, transform=ax.transData)
    ax.add_patch(pen_poly)
    pen_poly.set_clip_path(clip_rect)

    ax.add_patch(Polygon([(ex, cy + Re), (x_end, cy + y_u_end), (x_end, cy - y_u_end), (ex, cy - Re)],
                         closed=True, facecolor="#1F0B0D", alpha=0.92, edgecolor="none", zorder=2))
    ax.add_patch(Polygon([(ex, cy + Re * 0.72), (x_end, cy + y_u_end * 0.72), (x_end, cy - y_u_end * 0.72), (ex, cy - Re * 0.72)],
                         closed=True, facecolor=BLOOD, alpha=0.22, edgecolor="none", zorder=2.5))

    ax.plot([sx, x_end], [cy + Rs_eff, cy + y_u_end], color=GOLD, lw=1.3, alpha=0.82, zorder=4)
    ax.plot([sx, x_end], [cy - Rs_eff, cy - y_u_end], color=GOLD, lw=1.3, alpha=0.82, zorder=4)

    l1, = ax.plot([sx, x_end], [cy - Rs_eff, cy + y_p_end], color=MUTED, lw=1.0, ls="--", alpha=0.5, zorder=3)
    l2, = ax.plot([sx, x_end], [cy + Rs_eff, cy - y_p_end], color=MUTED, lw=1.0, ls="--", alpha=0.5, zorder=3)
    l1.set_clip_path(clip_rect)
    l2.set_clip_path(clip_rect)

    # Red refracted atmospheric rays
    ax.plot([sx + Rs_eff * 0.4, ex, x_m + 0.10], [cy + Re + 0.09, cy + Re + 0.08, cy + 0.05],
            color=CRIMSON, lw=1.6, alpha=0.78, zorder=5)
    ax.plot([sx + Rs_eff * 0.4, ex, x_m + 0.10], [cy - Re - 0.09, cy - Re - 0.08, cy - 0.05],
            color=CRIMSON, lw=1.6, alpha=0.78, zorder=5)

    # Blue Rayleigh scattering callout cleanly to upper-left of Earth (zero collision!)
    ax.annotate("", xy=(ex - 0.25, cy + Re + 0.75), xytext=(ex, cy + Re + 0.10),
                arrowprops=dict(arrowstyle="->", color=CYAN, lw=1.6, ls=":"), zorder=6)
    ax.text(ex - 0.35, cy + Re + 0.84, "Lumina albastră:\ndispersată (Rayleigh)", color=CYAN,
            fontsize=9.2, fontweight="bold", ha="center", va="bottom", zorder=8)

    draw_glow_circle(ax, sx, cy, Rs_eff, SUN_CORE, GOLD, SUN_EDGE, zorder=6)
    ax.text(sx, cy - Rs_eff - 0.30, "SOARELE", color=GOLD, fontsize=11.5, fontweight="bold", ha="center")

    ax.add_patch(Circle((ex, cy), Re + 0.11, facecolor="none", edgecolor=CYAN, lw=2.5, alpha=0.55, zorder=5.5))
    ax.add_patch(Circle((ex, cy), Re, facecolor="#1D4ED8", edgecolor=EARTH_BLUE, lw=1.6, zorder=6))
    ax.add_patch(Wedge((ex, cy), Re, -90, 90, facecolor="#0F172A", edgecolor="none", alpha=0.72, zorder=6.2))
    ax.text(ex, cy - Re - 0.32, "Pământ + atmosferă", color=EARTH_BLUE, fontsize=10.5, fontweight="bold", ha="center")

    # Moon trajectory
    path_y = np.linspace(cy - 1.65, cy + 1.85, 80)
    path_x = x_m - 0.09 * (path_y - cy) ** 2 + 0.10
    ax.plot(path_x, path_y, color=SEC, lw=1.6, ls=":", alpha=0.75, zorder=3)
    ax.annotate("", xy=(x_m - 0.09 * (1.72) ** 2 + 0.10, cy + 1.72),
                xytext=(x_m - 0.09 * (1.45) ** 2 + 0.10, cy + 1.45),
                arrowprops=dict(arrowstyle="->", color=SEC, lw=1.6), zorder=4)

    Rm = 0.17
    # 1) Penumbral
    m1y = cy - 1.12
    m1x = x_m - 0.09 * (m1y - cy) ** 2 + 0.10
    ax.add_patch(Circle((m1x, m1y), Rm, facecolor="#CBD5E1", edgecolor=WHITE, lw=1.0, zorder=7))
    ax.text(m1x + 0.28, m1y, "1. Prin penumbră\n(slăbire discretă)", color=SEC, fontsize=9.4, ha="left", va="center", zorder=8)

    # 2) Partial
    m2y = cy + 0.62
    m2x = x_m - 0.09 * (m2y - cy) ** 2 + 0.10
    ax.add_patch(Circle((m2x, m2y), Rm, facecolor=MOON_LIT, edgecolor=WHITE, lw=1.0, zorder=7))
    ax.add_patch(Wedge((m2x, m2y), Rm, 180, 360, facecolor="#4A151B", edgecolor="none", zorder=7.2))
    ax.text(m2x + 0.28, m2y + 0.14, "2. Eclipsă parțială\n(intrare în umbră)", color=GOLD, fontsize=9.4, fontweight="bold", ha="left", va="center", zorder=8)

    # 3) Total
    m3y = cy
    m3x = x_m + 0.10
    draw_glow_circle(ax, m3x, m3y, Rm * 1.12, "#F97316", BLOOD, CRIMSON, zorder=8)
    ax.text(m3x + 0.30, m3y - 0.03, "3. Eclipsă TOTALĂ\n(„Luna sângerie”)", color=CRIMSON, fontsize=10.4, fontweight="bold", ha="left", va="center", zorder=9)

    ax.text(5.85, cy + 0.03, r"UMBRA PĂMÂNTULUI" + "\n" + r"($D \approx 2,6 \times D_{\mathrm{L}}$)",
            color=CRIMSON, fontsize=9.6, fontweight="bold", ha="center", va="center", zorder=7)
    ax.text(6.05, cy - 1.25, "PENUMBRĂ", color=MUTED, fontsize=9.2, fontweight="bold", ha="center", zorder=7)
    ax.text(6.15, cy + 1.35, "PENUMBRĂ", color=MUTED, fontsize=9.2, fontweight="bold", ha="center", zorder=7)

    # Bottom banner cleanly fits 2 lines inside box!
    banner = patches.FancyBboxPatch((0.40, 0.18), 9.70, 0.80, boxstyle="round,pad=0.05,rounding_size=0.12",
                                    facecolor=CARD, edgecolor=CRIMSON, lw=1.2, zorder=4)
    ax.add_patch(banner)
    ax.text(5.25, 0.58,
            "Lumina roșie este refractată prin atmosfera Pământului în conul de umbră —\ntoate apusurile Pământului proiectate simultan pe Lună!",
            color=WHITE, fontsize=9.8, fontweight="bold", ha="center", va="center", zorder=6)

    ax.text(5.25, 5.65, "ECLIPSĂ DE LUNĂ · DOAR LA LUNĂ PLINĂ · VIZIBILĂ DE PE TOATĂ EMISFERA NOCTURNĂ",
            color=MUTED, fontsize=9.2, fontweight="bold", ha="center", va="top")

    plt.tight_layout(pad=0.05)
    plt.savefig(os.path.join(OUT_DIR, "d2_lunar_eclipse.png"), dpi=300, facecolor=BG)
    plt.close(fig)


# ==============================================================================
# 7. d2_app4_transit.png
# ==============================================================================
def make_app4_transit():
    fig, ax = plt.subplots(figsize=(5.2, 4.6), dpi=300)
    ax.set_xlim(-2.85, 2.85)
    ax.set_ylim(-2.55, 2.55)
    ax.set_aspect("equal")
    ax.axis("off")

    R_sun = 1.38
    R_moon = R_sun / 3.0

    draw_glow_circle(ax, 0, 0.05, R_sun, SUN_CORE, GOLD, SUN_EDGE, zorder=3)
    mx, my = 0.26, -0.10
    ax.add_patch(Circle((mx, my), R_moon, facecolor="#090D14", edgecolor=CYAN, lw=1.6, zorder=6))

    ax.annotate("", xy=(-R_sun, 1.78), xytext=(R_sun, 1.78),
                arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.8), zorder=8)
    ax.text(0, 1.92, r"$\theta_\odot = 32'$", color=GOLD, fontsize=13.5, fontweight="bold", ha="center", va="bottom", zorder=9)

    ax.annotate("", xy=(mx - R_moon, my - R_moon - 0.22), xytext=(mx + R_moon, my - R_moon - 0.22),
                arrowprops=dict(arrowstyle="<->", color=CYAN, lw=1.8), zorder=8)
    ax.text(mx, my - R_moon - 0.36, r"$\theta_{\mathrm{L}} = \theta_\odot / 3$", color=CYAN,
            fontsize=12.5, fontweight="bold", ha="center", va="top",
            bbox=dict(boxstyle="round,pad=0.18", facecolor=BG, edgecolor=CYAN, lw=1.0), zorder=9)

    ax.text(0, -2.26, "Imagine din satelit · raport diametre 3 : 1", color=SEC, fontsize=10, ha="center")

    plt.tight_layout(pad=0.05)
    plt.savefig(os.path.join(OUT_DIR, "d2_app4_transit.png"), dpi=300, facecolor=BG)
    plt.close(fig)


def make_qr():
    qr = qrcode.QRCode(version=2, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=14, border=2)
    qr.add_data("https://supernovaguide.com")
    qr.make(fit=True)
    img = qr.make_image(fill_color="#0D1117", back_color="#FFFFFF").convert("RGBA")
    img.save(os.path.join(OUT_DIR, "d2_qr_supernova.png"))


if __name__ == "__main__":
    make_angular_size()
    make_sidereal_vs_synodic()
    make_moon_phases_clock()
    make_orbital_tilt_nodes()
    make_solar_eclipse_types()
    make_lunar_eclipse()
    make_app4_transit()
    make_qr()
    print("Regenerated all 8 polished assets cleanly.")
