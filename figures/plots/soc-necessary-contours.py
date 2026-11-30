"""Lecture 21, necessary-condition example: objective contours with the constraint overlaid.

    figures/plots/soc-necessary-contours.py  ->  media/figures/soc-necessary-contours.{png,pdf}

    min f = -x1^2 + x1^3   s.t.   h = x2 - 0.6 x1^2 = 0,   x* = (0, 0).

Left panel: contours of f in the (x1, x2) plane, the constraint curve h = 0, the
straight tangent step along e1 and the feasible path z(t) = (t, 0.6 t^2). f does not
depend on x2, so its level sets are vertical lines x1 = c, found as the real roots of
x1^3 - x1^2 = c. Both sides of the origin have f < 0 = f(x*): the origin is a local
maximum of f along the curve, which is what the failed necessary condition says.
Right panel: f(z(t)) - f(x*) along the path (unchanged from soc-necessary-proof).

Line styles carry the meaning (solid black constraint, dashed tangent, dotted contours),
not colour alone.
"""
import numpy as np
import matplotlib.pyplot as plt


def make_figure():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0), layout="constrained")
    ax = axes[0]
    xlim, ylim = (-0.55, 0.62), (-0.19, 0.34)
    ax.set(xlim=xlim, ylim=ylim, xlabel="$x_1$", ylabel="$x_2$")
    # Level sets of f = -x1^2 + x1^3: vertical lines at the real roots of x^3 - x^2 - c = 0.
    for c in (-0.1, -0.03, 0.0):
        roots = sorted({round(r.real, 6) for r in np.roots([1, -1, 0, -c]) if abs(r.imag) < 1e-9})
        for r in roots:
            if xlim[0] < r < xlim[1]:
                ax.axvline(r, color="0.45", lw=1.0, ls=":", zorder=1)
                ax.text(r, ylim[1] - 0.012, f"$f={c:g}$", rotation=90, fontsize=8.5,
                        ha="right", va="top", color="0.25",
                        bbox=dict(facecolor="white", edgecolor="none", pad=0.4), zorder=2)
    x = np.linspace(xlim[0], xlim[1], 300)
    ax.plot(x, 0.6 * x**2, color="black", lw=1.8, zorder=4, label=r"$h=0$")
    t = np.linspace(0, 0.5, 100)
    ax.plot(t, 0 * t, color="#D55E00", lw=2.0, ls="--", zorder=5, label="tangent step")
    ax.plot(t, 0.6 * t**2, color="#0072B2", lw=3.2, zorder=6, label=r"path $\mathbf{z}(t)$")
    ax.plot(0, 0, "o", color="black", ms=5, zorder=7)
    ax.text(-0.13, -0.065, r"$\mathbf{x}^*$", fontsize=11)
    ax.legend(fontsize=8.5, loc="lower right", framealpha=0.95)
    ax.axhline(0, color="black", lw=0.5, zorder=0)
    # Right panel: f along the path.
    ax = axes[1]
    ax.plot(t[t <= 0.45], -t[t <= 0.45]**2, color="#0072B2", ls="--", label=r"quadratic: $-t^2$")
    ax.plot(t[t <= 0.45], (-t**2 + t**3)[t <= 0.45], color="#D55E00", ls="-", label=r"change: $-t^2+t^3$")
    ax.axhline(0, color="black", lw=1)
    ax.set(xlabel=r"path scale $t$", ylabel=r"$f(\mathbf{z}(t))-f(\mathbf{x}^*)$", ylim=(-0.23, 0.12))
    ax.legend(fontsize=10, loc="upper right")
    return fig
