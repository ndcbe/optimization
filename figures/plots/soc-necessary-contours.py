"""Second-order necessary condition example: f shaded over the plane, and f along the constraint.

    figures/plots/soc-necessary-contours.py  ->  media/figures/soc-necessary-contours.{png,pdf}

    min f = -x1^2 + x1^3   s.t.   h = x2 - 0.6 x1^2 = 0,   x* = (0, 0).

Left panel: f shaded over the (x1, x2) plane (lighter = higher f, darker = lower f), with the
feasible parabola h = 0 on top. f does not depend on x2, so its level sets are vertical lines,
and the highest values sit in the stripe through x1 = 0. The parabola is U-shaped, but that
bowl belongs to the constraint, not to f: leaving the origin along it, in either direction,
moves toward darker (lower) f.
Right panel: f along the constraint, f(x1, 0.6 x1^2) = -x1^2 + x1^3. The origin is a hilltop,
i.e. a local MAXIMUM along the constraint, which the failed second-order necessary condition
(p^T W p = -2 p1^2 < 0 on the critical cone) detects.

Shading is monotone in lightness (viridis), so the figure also reads in greyscale; the
feasible curve is a solid black line and the origin a marked point.
"""
import numpy as np
import matplotlib.pyplot as plt


def f(x1):
    return -x1**2 + x1**3


def make_figure():
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.0), layout="constrained")

    # Left: f shaded over the plane.
    ax = axes[0]
    xlim, ylim = (-0.6, 0.6), (-0.07, 0.3)
    xx, yy = np.meshgrid(np.linspace(*xlim, 400), np.linspace(*ylim, 10))
    im = ax.contourf(xx, yy, f(xx), levels=np.linspace(-0.6, 0, 61), cmap="viridis", vmin=-0.6, vmax=0)
    cb = fig.colorbar(im, ax=ax, ticks=[-0.6, -0.4, -0.2, 0], pad=0.02)
    cb.set_label(r"$f(x_1)$")
    x = np.linspace(*xlim, 300)
    ax.plot(x, 0.6 * x**2, color="black", lw=2.2, label=r"feasible set $x_2=0.6x_1^2$")
    ax.plot(0, 0, "o", color="white", mec="black", ms=7, zorder=5)
    ax.annotate(r"$\mathbf{x}^*$: highest $f$", (0, 0), (0.1, -0.05), color="black", fontsize=11,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5, alpha=0.9),
                arrowprops=dict(arrowstyle="->", color="black"))
    # Arrows along the constraint pointing toward lower f (away from the origin).
    for s in (-1, 1):
        a, b = s * 0.30, s * 0.42
        ax.annotate("", (b, 0.6 * b**2), (a, 0.6 * a**2),
                    arrowprops=dict(arrowstyle="-|>", fc="white", ec="black", lw=1.8, mutation_scale=20))
    ax.text(0.0, 0.285, "arrows: $f$ decreases", fontsize=11, ha="center", va="top",
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5, alpha=0.9))
    ax.set(xlim=xlim, ylim=ylim, xlabel="$x_1$", ylabel="$x_2$",
           title=r"$f$ ignores $x_2$: highest at $x_1=0$")
    ax.title.set_fontsize(13)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), fontsize=11, frameon=False)

    # Right: f along the constraint.
    ax = axes[1]
    t = np.linspace(-0.6, 0.6, 301)
    ax.plot(t, f(t), color="black", lw=2.2)
    ax.axhline(0, color="0.5", lw=0.8)
    ax.plot(0, 0, "o", color="white", mec="black", ms=7, zorder=5)
    ax.annotate("origin: local maximum\nalong the constraint", (0, 0), (0.08, -0.33), fontsize=11,
                arrowprops=dict(arrowstyle="->", color="black"))
    ax.set(xlabel=r"$x_1$ (along the constraint)", ylabel=r"$f$",
           title="$f$ along the constraint: a hilltop", ylim=(-0.65, 0.05))
    ax.title.set_fontsize(13)
    return fig
