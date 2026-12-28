"""Generates the figures used in Sample_Lecture_Note.md.

Run with: python3 make_figures.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
BLUE, ORANGE, GRAY = "#1f5fbf", "#c2510a", "#555555"

plt.rcParams.update({"font.size": 12, "figure.facecolor": "white"})


def stereo_geometry():
    """Top-down view. The image planes are drawn in front of the cameras."""
    b, f = 3.0, 1.6
    X, Z = 4.2, 6.0
    fig, ax = plt.subplots(figsize=(8, 6.6))

    cameras = [
        (0, "Left camera", BLUE, "L", -0.2, "right"),
        (b, "Right camera", ORANGE, "R", 0.75, "left"),
    ]
    for x0, name, color, u, label_dx, ha in cameras:
        hit = x0 + f * (X - x0) / Z
        ax.plot([x0, x0], [0, Z], ls=":", color=GRAY, lw=1.2)  # optical axis
        ax.plot([x0, X], [0, Z], color=color, lw=1.8)  # ray to P
        ax.plot([x0 - 0.9, x0 + 1.3], [f, f], color="black", lw=2.5)  # image plane
        ax.plot([x0, hit], [f, f], color=color, lw=6, solid_capstyle="butt")
        ax.plot(x0, 0, "o", color=color, ms=11)
        ax.text(x0, -0.3, name, ha="center", va="top", color=color, weight="bold")
        ax.annotate(
            rf"$u_{u}-c_x$", xy=((x0 + hit) / 2, f), xytext=(x0 + label_dx, f + 0.75),
            ha=ha, color=color, fontsize=13,
            arrowprops=dict(arrowstyle="-", color=color, lw=1),
        )

    ax.plot(X, Z, "k*", ms=17)
    ax.text(X + 0.2, Z, "P", va="center", fontsize=15, weight="bold")

    def dimension(p, q, label, xy, **kw):
        ax.annotate("", xy=p, xytext=q, arrowprops=dict(arrowstyle="<->", color="black", lw=1.3))
        ax.text(*xy, label, fontsize=14, **kw)

    dimension((0, -1.05), (b, -1.05), "$b$", (b / 2, -1.15), ha="center", va="top")
    dimension((0, Z + 1.2), (X, Z + 1.2), "$X$", (X / 2, Z + 1.3), ha="center", va="bottom")
    dimension((b, Z + 0.4), (X, Z + 0.4), "$X-b$", (b - 0.12, Z + 0.4), ha="right", va="center")
    dimension((6.3, 0), (6.3, Z), "$Z$", (6.45, Z / 2), va="center")
    dimension((-1.4, 0), (-1.4, f), "$f$", (-1.55, f / 2), ha="right", va="center")
    ax.plot([X + 0.6, 6.45], [Z, Z], color=GRAY, lw=0.8)
    ax.plot([b + 0.3, 6.45], [0, 0], color=GRAY, lw=0.8)
    ax.plot([-1.5, -0.9], [f, f], color=GRAY, lw=0.8)
    ax.plot([-1.5, -0.25], [0, 0], color=GRAY, lw=0.8)
    ax.text(b + 1.4, f, "image plane", va="center", fontsize=11)

    ax.set_xlim(-2.3, 7.1)
    ax.set_ylim(-1.8, 7.9)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(OUT / "stereo_geometry.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def depth_error():
    f, dd = 700, 0.5
    Z = np.linspace(0, 50, 300)
    fig, ax = plt.subplots(figsize=(8, 4.8))
    for b, color, ls in [(0.2, ORANGE, "--"), (0.5, BLUE, "-")]:
        ax.plot(Z, Z**2 / (f * b) * dd, color=color, ls=ls, lw=2.4, label=f"$b$ = {b} m")
        for z in (10, 40):
            err = z**2 / (f * b) * dd
            ax.plot(z, err, "o", color=color, ms=7)
            if z == 40:
                ax.annotate(f"{err:.2f} m", (z, err), xytext=(-8, 8), ha="right",
                            textcoords="offset points", color=color)
    ax.set_xlabel("Depth $Z$ (m)")
    ax.set_ylabel(r"Depth error $|\delta Z|$ (m)")
    ax.set_xlim(0, 50)
    ax.set_ylim(0, 10)
    ax.grid(alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(title="Baseline", loc="upper left", frameon=False)
    fig.savefig(OUT / "depth_error.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    stereo_geometry()
    depth_error()
