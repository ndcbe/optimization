"""Example 1 of the second order conditions: objective contours with the constraints.

    figures/plots/soc-example1-contours.py  ->  media/figures/soc-example1-contours.{png,pdf}

Supports `lecture-notes/lectures/newton-equality-nlp.tex`, Example 1:

    min f = -x1 + x2^2   s.t.   g1 = x1 <= 0,  g2 = x2 <= 0,   x* = (0, 0).

Everything is drawn in x-space, so the reader sees the problem rather than the
direction sets: contours of f, the feasible quadrant, the minimizer, the two
active constraint gradients and the critical cone C2 (the ray along -x2).
Contours are x1 = x2^2 - c, parabolas opening to the right; f = 0 passes
through x* and f increases to the left, so x* is the lowest point of the
feasible quadrant. Linestyles, not colour alone, separate the contour levels
from the constraint boundaries.
"""

import numpy as np
import matplotlib.pyplot as plt

SET = "#0072B2"   # the critical cone C2
G2 = "#E69F00"    # grad g2, weakly active (u2* = 0)


def make_figure():
    fig, ax = plt.subplots(figsize=(4.6, 3.1), layout="constrained")
    xlim, ylim = (-1.8, 0.55), (-1.15, 0.55)
    ax.set(xlim=xlim, ylim=ylim, xlabel="$x_1$", ylabel="$x_2$")
    ax.set_aspect("equal")
    ax.set_xticks([-1.5, -1.0, -0.5, 0.0])
    ax.set_yticks([-1.0, -0.5, 0.0, 0.5])
    # Feasible set: the third quadrant, hatched.
    ax.fill_between([xlim[0], 0], [ylim[0], ylim[0]], [0, 0], facecolor="0.9",
                    edgecolor="0.6", hatch="//", linewidth=0.0, zorder=0)
    # Constraint boundaries.
    ax.axvline(0, color="black", lw=1.6, zorder=2)
    ax.axhline(0, color="black", lw=1.6, zorder=2)
    ax.text(-1.76, 0.07, r"$g_2=x_2\leq 0$", fontsize=10.5)
    ax.text(0.09, -0.62, r"$g_1=x_1\leq 0$", fontsize=10.5, rotation=90, va="center")
    # Objective contours f = -x1 + x2^2 = c, labelled along x2 = 0.44.
    y = np.linspace(ylim[0], ylim[1], 300)
    for c in (0.0, 0.5, 1.0, 1.5):
        ax.plot(y**2 - c, y, color="0.25", lw=1.0, ls="--", zorder=3)
        ax.text(0.44**2 - c, 0.44, f"$f={c:g}$", fontsize=9, ha="center", va="center",
                color="0.15", bbox=dict(facecolor="white", edgecolor="none", pad=0.6),
                zorder=6)
    # Critical cone C2: the ray along -x2.
    ax.annotate("", xy=(0, -0.72), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=SET, lw=3.2), zorder=5)
    ax.text(-0.07, -0.42, r"$C_2$", color=SET, fontsize=12, ha="right",
            fontweight="bold")
    # Gradients at x*: grad f = (-1, 0), grad g1 = (1, 0), grad g2 = (0, 1).
    for vec, name, col, pos, ha in (
        ((-0.62, 0), r"$\nabla f$", "0.35", (-0.33, -0.12), "center"),
        ((0.40, 0), r"$\nabla g_1$", "black", (0.20, -0.14), "center"),
        ((0, 0.34), r"$\nabla g_2$", G2, (0.07, 0.24), "left"),
    ):
        ax.annotate("", xy=vec, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=1.8,
                                    mutation_scale=12), zorder=7)
        ax.text(*pos, name, fontsize=11, ha=ha, color="0.1", zorder=8)
    ax.plot(0, 0, "o", color="black", ms=6, zorder=9)
    ax.text(-0.17, 0.07, r"$\mathbf{x}^*$", fontsize=12)
    return fig
