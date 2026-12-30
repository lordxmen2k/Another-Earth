#!/usr/bin/env python3
"""
Figures for "Another Earth".

Three figures, each computed from the numbers the prose quotes:

  fig_clock.pdf        the four habitability horizons on one axis
  fig_brightening.pdf  solar luminosity over the window (linear approximation)
  fig_distance.pdf     travel time to Proxima Centauri against speed

The canvas is 4.6 inches wide, the text measure at this trim; each figure is
included at \textwidth with no scaling, so labels keep their stated size.

Output: vector PDF into ../figures/.
Run:    python3 build/make_figures.py
"""

import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
FIG.mkdir(parents=True, exist_ok=True)

BG = "#0C1216"
PANEL = "#161F22"
EDGE = "#2B3638"
ACCENT = "#DFA75E"
ACCENTDIM = "#7C5D34"
AMBER = "#EDC07A"
TXT = "#EFE8DC"
TXTDIM = "#A9A196"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
    "text.color": TXT,
    "axes.edgecolor": EDGE,
    "axes.labelcolor": TXTDIM,
    "xtick.color": TXTDIM,
    "ytick.color": TXTDIM,
    "font.family": "DejaVu Sans",
    "font.size": 6.6,
    "figure.dpi": 200,
    "pdf.fonttype": 42,
})

W = 4.6


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(EDGE)
    ax.spines["bottom"].set_color(EDGE)
    ax.tick_params(length=2, width=0.6, colors=TXTDIM)
    ax.grid(True, color=EDGE, linewidth=0.35, alpha=0.55)
    ax.set_axisbelow(True)


def clock():
    fig, ax = plt.subplots(figsize=(W, 1.95))
    fig.subplots_adjust(left=0.30, right=0.975, top=0.86, bottom=0.20)
    rows = [
        ("Oxygen", 1.08, ACCENT),
        ("Biosphere", 1.00, ACCENTDIM),
        ("Climate", 2.00, ACCENT),
    ]
    y = np.arange(len(rows))
    for i, (label, end, col) in enumerate(rows):
        ax.barh(i, end, height=0.42, color=col, alpha=0.85, edgecolor="none")
        ax.text(end + 0.12, i, ("%.2f Gyr" % end) if end != 1.0 else "1 Gyr",
                va="center", ha="left", color=TXT, fontsize=6.4)
    ax.axvline(7.59, color=AMBER, linewidth=0.9, linestyle=(0, (3, 2)))
    ax.text(7.55, 2.42, "red-giant tip 7.59 Gyr", color=AMBER, ha="right",
            va="center", fontsize=6.2)
    ax.axvspan(1.0, 2.0, color=ACCENT, alpha=0.07, linewidth=0)
    ax.set_yticks(y)
    ax.set_yticklabels([r[0] for r in rows], color=TXT, fontsize=6.8)
    ax.set_xlim(0, 9.2)
    ax.set_ylim(-0.6, 2.75)
    ax.set_xlabel("years from now (Gyr)")
    ax.set_xticks([0, 1, 2, 4, 6, 8])
    style(ax)
    fig.text(0.30, 0.955, "Four horizons for a habitable Earth",
             color=TXT, fontsize=7.4, ha="left", va="top")
    fig.savefig(FIG / "fig_clock.pdf", format="pdf")
    plt.close(fig)


def brightening():
    fig, ax = plt.subplots(figsize=(W, 1.9))
    fig.subplots_adjust(left=0.115, right=0.975, top=0.84, bottom=0.24)
    t = np.linspace(0.0, 2.5, 200)
    L = 1.0 + 0.05 * t          # 1 per cent per 100 Myr = 0.05 per 0.5 Gyr -> 0.1 per Gyr
    L = 1.0 + 0.1 * t
    ax.plot(t, L, color=ACCENT, linewidth=1.3)
    ax.axvspan(1.0, 2.0, color=AMBER, alpha=0.14, linewidth=0)
    ax.axvline(1.08, color=TXTDIM, linewidth=0.7, linestyle=(0, (2, 2)))
    ax.text(1.12, 1.012, "oxygen 1.08 Gyr", color=TXTDIM, fontsize=6.2)
    ax.text(1.5, 1.235, "the window", color=AMBER, fontsize=6.4, ha="center")
    ax.set_xlim(0, 2.5)
    ax.set_ylim(0.98, 1.30)
    ax.set_xlabel("years from now (Gyr)")
    ax.set_ylabel("solar luminosity / present")
    style(ax)
    fig.text(0.115, 0.955, "The brightening Sun over the window",
             color=TXT, fontsize=7.4, ha="left", va="top")
    fig.savefig(FIG / "fig_brightening.pdf", format="pdf")
    plt.close(fig)


def distance():
    fig, ax = plt.subplots(figsize=(W, 2.0))
    fig.subplots_adjust(left=0.115, right=0.975, top=0.85, bottom=0.24)
    v = np.logspace(-5, -0.6, 300)
    t = 4.24 / v
    ax.loglog(v, t, color=ACCENT, linewidth=1.3)
    pts = [(1.7e-5, "Voyager 1, 17 km/s", (-38, 8)),
           (0.01, "0.01 c, 424 yr", (6, 6)),
           (0.085, "0.085 c, 50 yr", (-10, -16))]
    for speed, label, off in pts:
        ax.plot([speed], [4.24 / speed], "o", color=AMBER, markersize=3.2)
        ax.annotate(label, xy=(speed, 4.24 / speed), xytext=off,
                    textcoords="offset points", color=TXT, fontsize=6.2)
    ax.axhline(50, color=TXTDIM, linewidth=0.6, linestyle=(0, (2, 2)))
    ax.set_xlim(1e-5, 0.3)
    ax.set_ylim(15, 5e5)
    ax.set_xlabel("speed (fraction of c)")
    ax.set_ylabel("travel time to Proxima (yr)")
    ax.set_xticks([1e-5, 1e-4, 1e-3, 1e-2, 1e-1])
    style(ax)
    fig.text(0.115, 0.955, "Travel time to Proxima Centauri against speed",
             color=TXT, fontsize=7.4, ha="left", va="top")
    fig.savefig(FIG / "fig_distance.pdf", format="pdf")
    plt.close(fig)


if __name__ == "__main__":
    clock()
    brightening()
    distance()
    print("figures written to", FIG)
