#!/usr/bin/env python3
"""
Cover plates for "Another Earth".

Style: blueprint.  The single draw for this book was taken from the fixed
fourteen-item house pool with the book's own title as seed material:
sha256("Another Earth")[:8] -> 1554166840, index 2 -> "blueprint".  The
draw is recorded in research/cover_draw.json.

The house idiom for this style is a flat drafting sheet: a deep Prussian
ground, a ruling grid, white ink linework, one amber line for the thing
being argued, and a frame with scale ticks.  There is no book, no spine,
no binding, no page edge and no perspective: the plate is a single flat
field, edge to edge, in orthogonal projection.

The front plate is a system chart: the Sun and the Earth's orbit at the
left, a second star and its planet at the right, the crossing drawn as a
dashed amber arc with a dimension line and a distance scale beneath it.
The back plate is a sail elevation: the beam arriving from the left, the
sail square under it in lattice, and the dimensions of the one structure
the literature agrees on.

Output: 300 DPI PNG at 6 x 9 inches, with the legibility scrim baked in.
"""
import hashlib
import json
import math
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.patches import Circle, FancyArrowPatch

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
FIG = ROOT / "figures"
FIG.mkdir(parents=True, exist_ok=True)

PAPER = "#0C2135"     # the ground of a blueprint print
GRID = "#1B4266"
GRID2 = "#2A5F8A"
INK = "#EAF2F8"       # white drafting ink
INK2 = "#9FBFD6"
ACCENT = "#E0A458"    # the one amber line
CYAN = "#6FD3E0"

W_IN, H_IN = 6.0, 9.0
DPI = 300

STYLE_POOL = [
    "watercolour", "swiss", "blueprint", "holographic", "vaporwave",
    "minimalist geometric", "retro sci-fi pulp", "woodcut", "isometric 3D",
    "paper-cut layers", "vintage NASA poster", "cyberpunk neon",
    "art deco", "ink and line art",
]


def sheet():
    fig = plt.figure(figsize=(W_IN, H_IN), dpi=DPI)
    fig.patch.set_facecolor(PAPER)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W_IN)
    ax.set_ylim(0, H_IN)
    ax.axis("off")
    return fig, ax


def ruling(ax, minor=0.125, major=0.5, alpha=1.0, z=0):
    """The ruling grid of a drafting sheet, major and minor."""
    xs_minor = np.arange(0.0, W_IN + 1e-6, minor)
    ys_minor = np.arange(0.0, H_IN + 1e-6, minor)
    xs_major = np.arange(0.0, W_IN + 1e-6, major)
    ys_major = np.arange(0.0, H_IN + 1e-6, major)
    minor_segs = [[(x, 0), (x, H_IN)] for x in xs_minor]
    minor_segs += [[(0, y), (W_IN, y)] for y in ys_minor]
    major_segs = [[(x, 0), (x, H_IN)] for x in xs_major]
    major_segs += [[(0, y), (W_IN, y)] for y in ys_major]
    ax.add_collection(LineCollection(minor_segs, colors=GRID, linewidths=0.25,
                                     alpha=0.45 * alpha, zorder=z))
    ax.add_collection(LineCollection(major_segs, colors=GRID2, linewidths=0.4,
                                     alpha=0.55 * alpha, zorder=z))


def frame(ax, inset=0.22, z=6):
    """The drawing frame, with scale ticks down both long sides."""
    x0, x1 = inset, W_IN - inset
    y0, y1 = inset, H_IN - inset
    ax.plot([x0, x1], [y0, y0], color=INK2, linewidth=0.7, alpha=0.85, zorder=z)
    ax.plot([x0, x1], [y1, y1], color=INK2, linewidth=0.7, alpha=0.85, zorder=z)
    ax.plot([x0, x0], [y0, y1], color=INK2, linewidth=0.7, alpha=0.85, zorder=z)
    ax.plot([x1, x1], [y0, y1], color=INK2, linewidth=0.7, alpha=0.85, zorder=z)
    n = 24
    for i in range(n + 1):
        y = y0 + (y1 - y0) * i / n
        t = 0.10 if i % 2 == 0 else 0.055
        ax.plot([x0, x0 + t], [y, y], color=INK2, linewidth=0.45, alpha=0.7, zorder=z)
        ax.plot([x1 - t, x1], [y, y], color=INK2, linewidth=0.45, alpha=0.7, zorder=z)


def scrim(ax, x0, x1, y0, y1, strength=1.0, z=3):
    """A baked legibility scrim: a ramp that falls to zero at every edge."""
    nx, ny = 400, 600
    gx, gy = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(y0, y1, ny))
    t = (gy - y0) / (y1 - y0)
    a = np.clip(1.0 - t, 0.0, 1.0) ** 1.7
    a = a * np.clip(t / 0.28, 0.0, 1.0)
    rgba = np.zeros((ny, nx, 4), dtype="float32")
    rgba[..., 0] = 0.047
    rgba[..., 1] = 0.129
    rgba[..., 2] = 0.208
    rgba[..., 3] = a * strength
    ax.imshow(rgba, extent=(x0, x1, y0, y1), origin="lower", zorder=z,
              interpolation="bilinear")


def dimension(ax, p0, p1, offsets=((0.0, 0.0), (0.0, 0.0)), tick=0.075,
              color=None, lw=0.8, alpha=0.9, z=5, arrows=True):
    """A dimension line between two points, with extension ticks."""
    color = color or INK2
    (xa, ya), (xb, yb) = p0, p1
    ax.plot([xa, xb], [ya, yb], color=color, linewidth=lw, alpha=alpha, zorder=z)
    ax.plot([xa, xa], [ya - tick, ya + tick], color=color, linewidth=lw,
            alpha=alpha, zorder=z)
    ax.plot([xb, xb], [yb - tick, yb + tick], color=color, linewidth=lw,
            alpha=alpha, zorder=z)
    if arrows:
        ax.add_patch(FancyArrowPatch((xa, ya), (xb, yb), arrowstyle="-|>",
                                     mutation_scale=6, color=color, alpha=alpha,
                                     linewidth=0.0, zorder=z))
        ax.add_patch(FancyArrowPatch((xb, yb), (xa, ya), arrowstyle="-|>",
                                     mutation_scale=6, color=color, alpha=alpha,
                                     linewidth=0.0, zorder=z))


def orbit(ax, cx, cy, r, color=INK2, lw=0.6, alpha=0.8, z=4):
    th = np.linspace(0, 2 * math.pi, 361)
    ax.plot(cx + r * np.cos(th), cy + r * np.sin(th), color=color,
            linewidth=lw, alpha=alpha, zorder=z)


def star(ax, cx, cy, r, color=INK, z=6):
    ax.add_patch(Circle((cx, cy), r, facecolor=color, edgecolor="none",
                        alpha=0.95, zorder=z))
    for k in range(8):
        ang = k * math.pi / 4
        ax.plot([cx + r * 1.3 * math.cos(ang), cx + r * 2.0 * math.cos(ang)],
                [cy + r * 1.3 * math.sin(ang), cy + r * 2.0 * math.sin(ang)],
                color=color, linewidth=0.45, alpha=0.55, zorder=z)


def front():
    fig, ax = sheet()
    ruling(ax)

    # --- the two ends of the chart -----------------------------------------
    sx, sy = 1.60, 5.05          # the Sun
    ex, ey, er = 2.60, 5.05, 1.00
    tx, ty = 4.80, 6.16          # the destination
    orbit(ax, sx, sy, er)
    star(ax, sx, sy, 0.20)
    star(ax, tx, ty, 0.13, color=CYAN)
    orbit(ax, tx, ty, 0.40, color=CYAN, lw=0.5, alpha=0.62)
    ax.add_patch(Circle((tx + 0.40, ty), 0.035, facecolor=INK, edgecolor="none",
                        zorder=7))
    # the Earth, at the point the departure is drawn from
    ax.add_patch(Circle((ex, ey), 0.055, facecolor=INK, edgecolor="none",
                        zorder=7))

    # --- the crossing --------------------------------------------------------
    p0 = (ex + 0.04, ey + 0.06)
    p1 = (tx - 0.42, ty - 0.19)
    cx, cy = 3.50, 6.92
    tt = np.linspace(0, 1, 220)
    bx = (1 - tt) ** 2 * p0[0] + 2 * (1 - tt) * tt * cx + tt ** 2 * p1[0]
    by = (1 - tt) ** 2 * p0[1] + 2 * (1 - tt) * tt * cy + tt ** 2 * p1[1]
    ax.plot(bx, by, color=ACCENT, linewidth=1.25, alpha=0.95, zorder=6,
            linestyle=(0, (5, 2.4)))
    # successive positions along the crossing: the distance closed
    for i in (30, 88, 148, 204):
        ax.add_patch(Circle((bx[i], by[i]), 0.028, facecolor=ACCENT,
                            edgecolor="none", alpha=0.95, zorder=7))
    ax.add_patch(FancyArrowPatch((bx[209], by[209]), (bx[219], by[219]),
                                 arrowstyle="-|>", mutation_scale=9,
                                 color=ACCENT, linewidth=0.0, zorder=7))

    # --- the distance scale --------------------------------------------------
    dimension(ax, (2.72, 3.72), (5.06, 3.72), color=INK2, tick=0.09)
    for k in range(11):
        x = 2.72 + (5.06 - 2.72) * k / 10
        t = 0.075 if k % 5 == 0 else 0.045
        ax.plot([x, x], [3.72 - t, 3.72 + t], color=INK2, linewidth=0.5,
                alpha=0.8, zorder=6)
    # --- reference marks and a coordinate tick in the corner ------------------
    ax.plot([sx, sx], [sy - 1.34, sy + 1.34], color=INK2, linewidth=0.45,
            alpha=0.55, zorder=5)
    ax.plot([sx - 1.34, sx + 1.34], [sy, sy], color=INK2, linewidth=0.45,
            alpha=0.55, zorder=5)

    frame(ax)
    scrim(ax, 0.0, W_IN, 7.34, H_IN, strength=0.95)
    scrim(ax, 0.0, W_IN, 0.0, 3.35, strength=0.94)
    fig.savefig(FIG / "cover_front_art.png", dpi=DPI, facecolor=PAPER)
    plt.close(fig)
    print("wrote cover_front_art.png")


def back():
    fig, ax = sheet()
    ruling(ax)

    # --- the beam arriving from the left ------------------------------------
    for y0 in np.linspace(3.20, 5.30, 15):
        ax.plot([0.44, 2.28], [y0, y0 + 0.10], color=CYAN, linewidth=0.55,
                alpha=0.55, zorder=4)
    ax.add_patch(FancyArrowPatch((0.44, 4.24), (2.22, 4.30), arrowstyle="-|>",
                                 mutation_scale=11, color=CYAN, linewidth=0.9,
                                 alpha=0.85, zorder=5))

    # --- the sail: a square in lattice, orthographic --------------------------
    x0, x1 = 2.42, 5.22
    y0, y1 = 3.05, 5.55
    ax.plot([x0, x1, x1, x0, x0], [y0, y0, y1, y1, y0], color=INK, linewidth=1.1,
            alpha=0.95, zorder=6)
    n = 12
    for k in range(1, n):
        x = x0 + (x1 - x0) * k / n
        ax.plot([x, x], [y0, y1], color=INK2, linewidth=0.4, alpha=0.6, zorder=5)
        y = y0 + (y1 - y0) * k / n
        ax.plot([x0, x1], [y, y], color=INK2, linewidth=0.4, alpha=0.6, zorder=5)
    # the booms and the payload: the one structure the literature agrees on
    ax.plot([(x0 + x1) / 2, (x0 + x1) / 2], [y0 - 0.30, y1 + 0.22], color=INK,
            linewidth=0.6, alpha=0.75, zorder=7)
    ax.add_patch(Circle(((x0 + x1) / 2, y0 - 0.42), 0.075, facecolor=ACCENT,
                        edgecolor="none", zorder=8))
    for sx_, sy_ in ((x0, y0), (x1, y1)):
        ax.plot([sx_, (x0 + x1) / 2], [sy_, y0 - 0.42], color=INK2, linewidth=0.4,
                alpha=0.55, zorder=7)
    for sx_, sy_ in ((x1, y0), (x0, y1)):
        ax.plot([sx_, (x0 + x1) / 2], [sy_, y0 - 0.42], color=INK2, linewidth=0.4,
                alpha=0.55, zorder=7)

    # --- dimensions ----------------------------------------------------------
    dimension(ax, (5.62, y0), (5.62, y1), color=INK2, tick=0.09)
    dimension(ax, (2.06, y0 + 0.20), (2.06, y1 - 0.20), color=CYAN, tick=0.08,
              alpha=0.8)
    # a foot-rule along the bottom of the drawing field
    ax.plot([1.05, 4.95], [2.14, 2.14], color=INK2, linewidth=0.7, alpha=0.8,
            zorder=6)
    for k in range(31):
        x = 1.05 + (4.95 - 1.05) * k / 30
        t = 0.12 if k % 10 == 0 else (0.075 if k % 5 == 0 else 0.045)
        ax.plot([x, x], [2.14, 2.14 + t], color=INK2, linewidth=0.45, alpha=0.75,
                zorder=6)

    frame(ax)
    scrim(ax, 0.0, W_IN, 5.96, H_IN, strength=0.95)
    scrim(ax, 0.0, W_IN, 0.0, 2.10, strength=0.95)
    fig.savefig(FIG / "cover_back_art.png", dpi=DPI, facecolor=PAPER)
    plt.close(fig)
    print("wrote cover_back_art.png")


def record():
    material = "Another Earth"
    seed = int(hashlib.sha256(material.encode("utf-8")).hexdigest()[:8], 16)
    index = seed % len(STYLE_POOL)
    out = {
        "pool_size": len(STYLE_POOL),
        "pool": STYLE_POOL,
        "draws": [
            {
                "draw": 1,
                "seed_material": material,
                "seed": seed,
                "index": index,
                "style": STYLE_POOL[index],
                "used": True,
                "reason": "First and only draw for this book, taken from the "
                          "fixed fourteen-item house pool with the book's own "
                          "title as seed material. The draw landed on "
                          "blueprint, a flat 2D style, and was used.",
            },
        ],
        "plate": {
            "style_interpretation":
                "Blueprint: a deep Prussian ground, a ruling grid in two "
                "weights, white drafting ink, one amber line for the thing "
                "being argued, cyan for the second system and the beam, a "
                "drawing frame with scale ticks on both long sides. Flat "
                "2D, orthogonal projection, no shading of any solid.",
            "draw_order": [
                "Prussian ground",
                "ruling grid, minor and major",
                "the Sun and the Earth's orbit, the second star and its planet",
                "the crossing as a dashed amber arc with progress marks",
                "dimension lines and the distance scale",
                "reference crosshair",
                "drawing frame with scale ticks",
                "baked legibility scrim",
            ],
            "front": "System chart: the Sun and the Earth's orbit at the "
                     "left, a second star and its planet at the right, the "
                     "crossing between them in amber, a distance scale under "
                     "the chart.",
            "back": "Sail elevation: the beam arriving from the left, the sail "
                    "square under it in lattice with a centreline and payload, "
                    "dimensions across and down, a foot-rule beneath.",
            "flat_2d_compliance": "No spine, no binding, no page edges, no "
                                  "perspective tilt, no 3D object. The plate "
                                  "is a flat field at 300 DPI, full bleed, "
                                  "with no white border and no watermark or "
                                  "service identifier in any corner.",
            "aspect": "2:3 portrait",
        },
        "redraws": [],
    }
    (ROOT / "research" / "cover_draw.json").write_text(
        json.dumps(out, indent=2), encoding="utf-8")


if __name__ == "__main__":
    record()
    front()
    back()
