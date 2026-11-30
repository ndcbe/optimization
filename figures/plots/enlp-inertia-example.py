"""Lecture 21, inertia-correction example: Newton with and without correction.

    figures/plots/enlp-inertia-example.py  ->  media/figures/enlp-inertia-example.{png,pdf}

    min f = 3 x2   s.t.   h = x1^2 + x2^2 - 1 = 0   (the unit circle), from x0 = (0.8, 0.6).

Contours of f are horizontal lines (f = 3 x2). On the circle f has a MAXIMUM at (0, 1)
and a MINIMUM at (0, -1). The two iterate sequences are the ones printed by the
tagged cell `inertia-corrected-example` in notebooks/7-dev/Interior-Point2 (rounded
to four decimals): plain Newton (Algorithm 5.1) and inertia-corrected Newton
(Algorithm 5.2). check_*-style verification: lecture-notes/verification/
l21-annotations-checks-2026-11-30.py recomputes both sequences and compares them
with PLAIN and CORRECTED below.

Greyscale: the two sequences differ by line style AND marker (dashed open circles vs
solid filled squares); the constraint is the solid black circle; contours are dotted.
"""
import numpy as np
import matplotlib.pyplot as plt

PLAIN = np.array([[0.8, 0.6], [0.0, 1.6667], [0.0, 1.1333], [0.0, 1.0078], [0.0, 1.0], [0.0, 1.0]])
CORRECTED = np.array([[0.8, 0.6], [1.7751, -0.7001], [0.9837, -0.8204], [0.3146, -1.2322],
                      [-0.0872, -1.0843], [0.0088, -1.0075], [-0.0001, -1.0001], [0.0, -1.0]])
ORANGE, BLUE = "#D55E00", "#0072B2"


def make_figure():
    fig, ax = plt.subplots(figsize=(4.9, 4.1), layout="constrained")
    xlim, ylim = (-1.3, 2.2), (-1.5, 1.9)
    ax.set(xlim=xlim, ylim=ylim, xlabel="$x_1$", ylabel="$x_2$")
    ax.set_aspect("equal")
    for c in (-3, -1.5, 0, 1.5, 3, 4.5):
        ax.axhline(c / 3, color="0.55", lw=0.9, ls=":", zorder=1)
        ax.text(xlim[1] - 0.04, c / 3 + 0.04, f"$f={c:g}$", fontsize=8, ha="right", va="bottom",
                color="0.3", zorder=2)
    th = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(th), np.sin(th), color="black", lw=1.8, zorder=3)
    ax.text(-1.25, 0.0, r"$h=0$", fontsize=9.5, ha="left", va="center",
            bbox=dict(facecolor="white", edgecolor="none", pad=0.5), zorder=4)
    ax.plot(*PLAIN.T, ls="--", color=ORANGE, lw=1.6, marker="o", mfc="white", mec=ORANGE,
            mew=1.5, ms=5.5, zorder=5, label="Newton, no inertia correction")
    ax.plot(*CORRECTED.T, ls="-", color=BLUE, lw=1.6, marker="s", ms=5, zorder=6,
            label="Newton with inertia correction")
    ax.plot(*PLAIN[0], marker="*", color="black", ms=12, zorder=8)
    ax.text(0.92, 0.72, r"$\mathbf{x}^0$", fontsize=11)
    ax.annotate("maximum", (0, 1), xytext=(-1.25, 1.4), fontsize=9,
                arrowprops=dict(arrowstyle="-|>", color="0.2", lw=1.0))
    ax.annotate("minimum", (0, -1), xytext=(-1.25, -1.38), fontsize=9,
                arrowprops=dict(arrowstyle="-|>", color="0.2", lw=1.0))
    ax.legend(fontsize=8.5, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=1, framealpha=0.95)
    return fig
