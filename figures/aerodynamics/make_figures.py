"""Generates the figures used in Sample_Lecture_Note_Aerodynamics.md.

Run with: python3 make_figures.py

The attached-flow figures are exact potential-flow solutions around Joukowski
airfoils. The stalled flow and the post-stall lift curve are illustrative.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Polygon
from scipy.interpolate import PchipInterpolator

OUT = Path(__file__).resolve().parent
BLUE, RED, GREEN = "#1f5fbf", "#c0263c", "#1b7a3d"
ORANGE, PURPLE, GRAY, LIGHT = "#b85c00", "#6b3fa0", "#666666", "#e9ecf1"

plt.rcParams.update({"font.size": 12, "figure.facecolor": "white", "mathtext.fontset": "cm"})


# ---------------------------------------------------------------- helpers
def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def arrow(ax, start, end, color="black", lw=2.2, style="-|>", ms=16, zorder=3, **kw):
    ax.annotate("", xy=end, xytext=start, annotation_clip=False, zorder=zorder,
                arrowprops=dict(arrowstyle=style, color=color, lw=lw, mutation_scale=ms,
                                shrinkA=0, shrinkB=0, **kw))


def dim(ax, p, q, color="black"):
    arrow(ax, p, q, color, 1.4, "<->", 13)


def bare(ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")


def rotate(p, angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.asarray(p) @ np.array([[c, s], [-s, c]])


def naca(camber=0.04, position=0.4, thickness=0.13, n=120):
    """NACA 4-digit section with the leading edge at (0, 0) and unit chord."""
    x = (1 - np.cos(np.linspace(0, np.pi, n))) / 2
    t = 5 * thickness * (0.2969 * np.sqrt(x) - 0.126 * x - 0.3516 * x**2
                         + 0.2843 * x**3 - 0.1036 * x**4)
    yc = np.where(x < position, camber / position**2 * (2 * position * x - x**2),
                  camber / (1 - position)**2 * (1 - 2 * position + 2 * position * x - x**2))
    return np.concatenate([np.c_[x, yc + t], np.c_[x, yc - t][::-1]])


def joukowski(alpha, mx, my):
    """Flow around a Joukowski airfoil at angle of attack alpha (rad).

    The free stream is horizontal with unit speed. Returns the grid, the stream
    function (zero on the surface), the speed, and the airfoil outline.
    """
    mu = mx + 1j * my
    radius = abs(1 - mu)
    gamma = 4 * np.pi * radius * np.sin(alpha + np.arcsin(my / radius))
    rr, th = np.meshgrid(radius * np.geomspace(1, 9, 260), np.linspace(0, 2 * np.pi, 721))
    s = rr * np.exp(1j * th)
    zeta = s + mu
    w = (s * np.exp(-1j * alpha) + radius**2 * np.exp(1j * alpha) / s
         + 1j * gamma / (2 * np.pi) * np.log(s / radius))
    with np.errstate(all="ignore"):
        dw = (np.exp(-1j * alpha) - radius**2 * np.exp(1j * alpha) / s**2
              + 1j * gamma / (2 * np.pi * s))
        z = (zeta + 1 / zeta) * np.exp(-1j * alpha)
        speed = np.abs(dw / (1 - 1 / zeta**2))
    return z, w.imag, speed, np.c_[z[:, 0].real, z[:, 0].imag]


def streamlines(ax, X, Y, psi, levels, arrows_at, ymax, color=BLUE, lw=1.3):
    cs = ax.contour(X, Y, psi, levels=levels, colors=color, linewidths=lw, linestyles="solid")
    for segs in cs.allsegs:
        for seg in segs:
            if len(seg) < 5:
                continue
            seg = seg if seg[-1, 0] > seg[0, 0] else seg[::-1]
            for x in arrows_at:
                hit = np.where((seg[:-1, 0] <= x) & (seg[1:, 0] > x))[0]
                if len(hit) and abs(seg[hit[0], 1]) < ymax:
                    k = hit[0]
                    d = seg[k + 1] - seg[k]
                    d = d / np.hypot(*d)
                    arrow(ax, seg[k], seg[k] + 0.12 * d, color, lw, ms=11)


# ---------------------------------------------------------------- figures
def terminal_velocity():
    m, g, rho, area, cd = 1.5, 9.81, 1.225, 0.05, 1.0
    vt = np.sqrt(2 * m * g / (rho * area * cd))
    t = np.linspace(0, 10, 300)
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    ax.plot(t, vt * np.tanh(g * t / vt), color=BLUE, lw=2.6)
    ax.plot(t[t < 2.7], g * t[t < 2.7], color=GRAY, ls="--", lw=1.6)
    ax.axhline(vt, color=RED, ls=":", lw=1.8)
    ax.text(0.1, vt + 0.6, f"$v_T$ = {vt:.1f} m/s", color=RED)
    ax.text(2.75, 25.7, "no drag", color=GRAY)
    ax.text(1.75, 11.6, "early: weight > drag,\nstill accelerating", color=BLUE)
    ax.text(5.6, 18.4, "late: drag = weight,\nconstant speed", color=BLUE)
    ax.set(xlabel="Time since the motors stopped (s)", ylabel="Falling speed (m/s)",
           xlim=(0, 10), ylim=(0, 28))
    ax.grid(alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "terminal_velocity")


def airfoil_pressure():
    z, psi, speed, body = joukowski(np.radians(6), -0.1, 0.16)
    X, Y = z.real, z.imag
    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    cp = np.clip(1 - speed**2, -1.6, 1)
    cf = ax.contourf(X, Y, cp, levels=np.linspace(-1.6, 1.6, 33), cmap="RdBu_r")
    levels = np.arange(-2.6, 2.7, 0.26) + 0.13
    streamlines(ax, X, Y, psi, levels, [-3.2, 0.1, 3.0], 2.0, color="#303a4a", lw=1.0)
    tube = [0.13, 0.39]
    ax.contourf(X, Y, psi, levels=tube, colors=["#ffd54a"], alpha=0.75)
    ax.add_patch(Polygon(body, fc="white", ec="black", lw=2, zorder=5))
    box = dict(fc="white", ec="none", alpha=0.88, pad=3)
    ax.text(0.9, 1.5, "low pressure, faster air", ha="center", weight="bold", color="#17479e", bbox=box)
    ax.text(0.1, -1.12, "high pressure, slower air", ha="center", weight="bold", color=RED, bbox=box)
    ax.annotate("same streamtube:\nwide here...", (-3.3, -0.12), (-3.1, 1.25), ha="center", bbox=box,
                arrowprops=dict(arrowstyle="-", lw=1))
    ax.annotate("...narrow here", (-0.75, 0.66), (-1.75, 2.0), ha="center", bbox=box,
                arrowprops=dict(arrowstyle="-", lw=1))
    bare(ax, (-4.4, 4.2), (-2.1, 2.4))
    cb = fig.colorbar(cf, ax=ax, shrink=0.72, ticks=[-1.6, 0, 1], pad=0.02)
    cb.ax.set_yticklabels(["lower", "free-stream\npressure", "higher"])
    cb.ax.set_ylim(-1.6, 1)
    save(fig, "airfoil_pressure")


def angle_of_attack():
    fig, axes = plt.subplots(3, 1, figsize=(8.2, 11))
    for ax, a in zip(axes[:2], (0, 10)):
        alpha = np.radians(a)
        z, psi, _, body = joukowski(alpha, -0.1, 0)
        streamlines(ax, z.real, z.imag, psi, np.arange(-1.65, 1.7, 0.3), [-3.2, 0.2, 3.1], 1.75)
        ax.add_patch(Polygon(body, fc=LIGHT, ec="black", lw=2, zorder=5))
        le, te = body[np.argmin(body[:, 0])], body[np.argmax(body[:, 0])]
        ax.plot(*zip(le, te), color=RED, lw=1.8, zorder=6)
        bare(ax, (-4.2, 4.2), (-1.8, 1.9))
    axes[0].set_title(r"$\alpha=0$: symmetric flow, no lift", loc="left")
    axes[1].set_title(r"$\alpha>0$: the air is turned downward, and the wing is pushed up", loc="left")
    ax = axes[1]
    ax.plot([-1.05, te[0]], [te[1]] * 2, color=RED, ls="--", lw=1.4, zorder=6)
    ax.add_patch(Arc(te, 6, 6, theta1=170, theta2=180, color=RED, lw=1.6, zorder=6))
    ax.text(-1.25, -0.16, r"$\alpha$", color=RED, fontsize=17, ha="center", va="center", zorder=7,
            bbox=dict(fc="white", ec="none", pad=1))
    arrow(ax, (-0.9, 0.15), (-0.9, 1.65), GREEN, 3, ms=20, zorder=8)
    ax.text(-0.72, 1.5, "$F_L$", color=GREEN, fontsize=17, bbox=dict(fc="white", ec="none", pad=1))

    # Stalled flow (illustrative): hand-placed streamlines and eddies
    ax = axes[2]
    ax.set_title(r"$\alpha$ too large: the flow separates and the wing stalls (illustrative)", loc="left")
    body = rotate((naca(0, 0.4, 0.13) - [0.5, 0]) * [3.9, 3.9], -np.radians(24))
    above = [([-4.2, -2.6, -1.75, -0.9, 0.6, 2.4, 4.2], [0.10 + d * 0.95, 0.42 + d, 1.03 + d * 0.72,
              1.16 + d * 0.72, 1.06 + d * 0.72, 0.84 + d * 0.76, 0.62 + d * 0.8]) for d in (0.0, 0.3, 0.6)]
    below = [([-4.2, -2.6, -1.6, 0, 1.8, 3.0, 4.2], [-0.2 - d, -0.08 - d, -0.02 - d * 0.95 + 0.1,
              -0.52 - d * 0.8, -1.12 - d * 0.62, -1.22 - d * 0.6, -1.2 - d * 0.6]) for d in (0.12, 0.45, 0.8)]
    for xs, ys in above + below:
        f = PchipInterpolator(xs, ys)
        x = np.linspace(-4.2, 4.2, 300)
        ax.plot(x, f(x), color=BLUE, lw=1.3)
        for x0 in (-3.2, 0.3, 3.2):
            arrow(ax, (x0, f(x0)), (x0 + 0.1, f(x0 + 0.1)), BLUE, 1.3, ms=11)
    for x, y, r, sgn in [(-0.05, 0.68, .22, 1), (0.75, 0.5, .3, 1), (1.6, 0.3, .33, 1), (1.05, -0.12, .2, 1),
                         (2.5, 0.35, .28, 1), (2.2, -0.55, .28, -1), (3.3, -0.05, .33, 1), (3.1, -0.75, .24, -1)]:
        th = np.linspace(0.2, 2 * np.pi * 0.86, 60)[:: -1 if sgn > 0 else 1]
        px, py = x + r * np.cos(th), y + r * np.sin(th)
        ax.plot(px, py, color=ORANGE, lw=1.6)
        arrow(ax, (px[-2], py[-2]), (px[-1], py[-1]), ORANGE, 1.6, ms=12)
    ax.add_patch(Polygon(body, fc=LIGHT, ec="black", lw=2, zorder=5))
    ax.plot(*zip(*rotate([[-1.95, 0], [1.95, 0]], -np.radians(24))), color=RED, lw=1.8, zorder=6)
    ax.text(4.3, -0.1, "separated,\nturbulent air", color=ORANGE, va="center")
    bare(ax, (-4.2, 4.2), (-1.8, 1.9))
    fig.subplots_adjust(hspace=0.12)
    save(fig, "angle_of_attack")


def flat_plate_vortex():
    alpha = np.radians(10)
    z, psi, _, _ = joukowski(alpha, 0, 0)
    fig, (a, b) = plt.subplots(1, 2, figsize=(12.5, 4.2))
    levels = np.arange(-2.55, 2.6, 0.3)
    streamlines(a, z.real, z.imag, psi, levels, [-3.0, 3.0], 2.0)
    ends = rotate([[-2, 0], [2, 0]], -alpha)
    a.plot(*ends.T, color=RED, lw=4, solid_capstyle="round")
    a.set_title("Flat plate")
    x, y = np.meshgrid(np.linspace(-4.4, 4.4, 500), np.linspace(-2.6, 2.6, 300))
    x0, y0 = rotate([[-1, 0]], -alpha)[0]  # quarter chord
    r = np.hypot(x - x0, y - y0)
    gamma = 4 * np.pi * np.sin(alpha)
    vortex = y + gamma / (2 * np.pi) * np.log(np.maximum(r, 0.12))
    streamlines(b, x, y, vortex, levels, [-3.0, 3.0], 2.0)
    b.plot(x0, y0, "o", color=RED, ms=8)
    th = np.radians(np.linspace(160, -120, 60))
    b.plot(x0 + 0.36 * np.cos(th), y0 + 0.36 * np.sin(th), color=RED, lw=2.4)
    e = np.array([x0 + 0.36 * np.cos(th[-1]), y0 + 0.36 * np.sin(th[-1])])
    arrow(b, e + [0.03, -0.02], e + [-0.06, 0.03], RED, 2.4)
    b.set_title("Uniform flow + point vortex")
    for ax in (a, b):
        bare(ax, (-4.2, 4.2), (-2.1, 2.1))
    fig.subplots_adjust(wspace=0.06)
    save(fig, "flat_plate_vortex")


CL0, SLOPE = 0.35, 2 * np.pi


def lift_axes(ax, xlim, ylim):
    ax.axhline(0, color="black", lw=1.2)
    ax.axvline(0, color="black", lw=1.2)
    ax.set(xlabel=r"Angle of attack $\alpha$ (degrees)", ylabel="Lift coefficient $C_L$", xlim=xlim, ylim=ylim)
    ax.grid(alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)


def slope_mark(ax, a0, a1, label):
    y0, y1 = (CL0 + SLOPE * np.radians(v) for v in (a0, a1))
    ax.plot([a0, a1, a1], [y0, y0, y1], color=GREEN, ls="--", lw=1.5)
    ax.text(a1 + 0.3, (y0 + y1) / 2, label, color=GREEN, va="center", fontsize=14,
            bbox=dict(fc="white", ec="none", pad=1.5, alpha=0.9))


def lift_curves():
    a = np.linspace(-10, 12, 50)
    fig, ax = plt.subplots(figsize=(7.5, 4.6))
    ax.plot(a, SLOPE * np.radians(a), color=GRAY, ls="--", lw=2, label="flat plate")
    ax.plot(a, CL0 + SLOPE * np.radians(a), color=BLUE, lw=2.6, label="thin cambered airfoil")
    ax.plot(0, CL0, "o", color=RED, ms=8, zorder=5)
    ax.text(-0.4, CL0 + 0.1, "$C_{L_0}$", color=RED, ha="right", fontsize=15)
    slope_mark(ax, 4, 8, r"slope $C_{L_\alpha}\approx2\pi$ per radian")
    lift_axes(ax, (-10, 17), (-0.9, 1.7))
    ax.legend(loc="lower right", frameon=False)
    save(fig, "lift_curve_thin")

    # Real airfoil (illustrative): linear, then rounding off to a maximum at 15 degrees
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    peak, knee = 15.0, 7.0
    s = np.radians(1) * SLOPE
    al = np.linspace(-9, 21, 400)
    lin = CL0 + s * al
    curve = np.where(al < knee, lin, lin - s * (al - knee) ** 2 / (2 * (peak - knee)))
    clmax = curve.max()
    ax.axvspan(peak, 22, color=RED, alpha=0.10)
    ax.axvspan(-12, -9, color=RED, alpha=0.10)
    ax.plot(al[al < 14], lin[al < 14], color=GRAY, ls="--", lw=1.8)
    ax.plot(al, curve, color=BLUE, lw=2.8)
    ax.plot([0, peak], [clmax] * 2, color=RED, ls=":", lw=1.6)
    ax.plot(peak, clmax, "o", color=RED, ms=8)
    ax.text(-0.4, clmax, "$C_{L,max}$", color=RED, ha="right", va="center", fontsize=15)
    ax.plot(0, CL0, "o", color=BLUE, ms=7)
    ax.text(0.5, CL0 - 0.13, "$C_{L_0}$", color=BLUE, fontsize=15)
    slope_mark(ax, 2, 5, r"slope $C_{L_\alpha}$")
    ax.text(18.5, 0.75, "stall", color=RED, ha="center", weight="bold", fontsize=14)
    ax.text(-10.5, 0.35, "stall", color=RED, ha="center", weight="bold", rotation=90, fontsize=14)
    ax.text(10.2, 1.72, "linear model", color=GRAY, ha="right")
    lift_axes(ax, (-12, 22), (-0.8, 1.95))
    save(fig, "lift_curve_real")


PLAN = np.array([[-3.5, 0], [3.5, 0], [3.5, -1.5], [0, -2.4], [-3.5, -1.5]])


def planform():
    fig, ax = plt.subplots(figsize=(9, 4.4))
    ax.add_patch(Polygon(PLAN, fc=LIGHT, ec="black", lw=2))
    ax.text(0, -0.95, "$S$\n(planform area)", ha="center", va="center", fontsize=14)
    ax.text(-1.9, -0.1, "leading edge", ha="center", va="top", color=BLUE)
    ax.text(-1.95, -1.72, "trailing edge", ha="center", va="bottom", color=BLUE, rotation=-14.4)
    dim(ax, (-3.5, -2.85), (3.5, -2.85), RED)
    ax.text(0, -2.95, "$b$ (wingspan)", ha="center", va="top", color=RED, fontsize=14)
    for x in (-3.5, 3.5):
        ax.plot([x, x], [-1.55, -3.0], color=RED, ls=":", lw=1.2)
    dim(ax, (3.95, 0), (3.95, -1.5), RED)
    ax.text(4.1, -0.75, "$c$ (chord, here\nat the tip)", va="center", color=RED, fontsize=14)
    arrow(ax, (0, 0.25), (0, 0.95), GRAY)
    ax.text(0.15, 0.6, "forward", color=GRAY, va="center")
    bare(ax, (-4, 6.3), (-3.5, 1.1))
    save(fig, "planform")


def wingtip_vortices():
    fig, (top, back) = plt.subplots(2, 1, figsize=(9, 9.4), gridspec_kw=dict(height_ratios=[1.12, 1]))
    top.add_patch(Polygon(PLAN, fc=LIGHT, ec="black", lw=2))
    for x0 in np.array([0.9, 1.7, 2.5, 3.2]):
        shift = 0.5 * x0 / 3.5
        for sx in (-1, 1):
            for direction, color, ls in ((-1, BLUE, "-"), (1, ORANGE, "--")):
                f = PchipInterpolator([-3.8, -2.0, 0, 1.3], np.array([1.15, 0.75, 0.05, 0]) * shift * direction + x0)
                y = np.linspace(1.3, -3.8, 120)
                top.plot(sx * f(y), y, color=color, ls=ls, lw=1.6)
                arrow(top, (sx * f(-3.7), -3.7), (sx * f(-3.85), -3.85), color, 1.6, ms=13)
    arrow(top, (0, 1.35), (0, 0.5), BLUE)
    top.text(0.12, 0.95, r"$v_\infty$", color=BLUE, fontsize=16)
    top.plot([4.35, 4.95], [-0.35] * 2, color=BLUE, lw=2)
    top.text(5.05, -0.35, "above the wing:\npulled inward", color=BLUE, va="center")
    top.plot([4.35, 4.95], [-1.35] * 2, color=ORANGE, lw=2, ls="--")
    top.text(5.05, -1.35, "below the wing:\npushed outward", color=ORANGE, va="center")
    top.set_title("Seen from above", loc="left", x=0.02)
    bare(top, (-4.6, 7.4), (-4, 1.5))

    # Velocity of two counter-rotating trailing vortices, seen from behind
    x, y = np.meshgrid(np.linspace(-6.6, 6.6, 27), np.linspace(-2.3, 2.3, 10))
    u, v = np.zeros_like(x), np.zeros_like(x)
    for xc, sgn in ((3.5, 1), (-3.5, -1)):  # right tip turns counterclockwise
        r2 = (x - xc) ** 2 + y**2 + 0.35
        u += -sgn * y / r2
        v += sgn * (x - xc) / r2
    mag = np.hypot(u, v)
    scale = np.minimum(mag, 0.9) / mag
    back.quiver(x, y, u * scale, v * scale, color=BLUE, alpha=0.75, scale=26, width=0.0028, zorder=1)
    back.add_patch(plt.Rectangle((-3.5, -0.07), 7, 0.14, fc="black", zorder=4))
    for xc, sgn in ((3.5, 1), (-3.5, -1)):
        th = np.radians(np.linspace(-150, 120, 60))
        px, py = xc + sgn * 0.75 * np.cos(th), 0.75 * np.sin(th)
        back.plot(px, py, color=ORANGE, lw=3, zorder=5)
        arrow(back, (px[-3], py[-3]), (px[-1], py[-1]), ORANGE, 3, ms=20, zorder=5)
    box = dict(fc="white", ec="none", alpha=0.9, pad=2)
    arrow(back, (0, 0.05), (0, 1.75), GREEN, 3, ms=20, zorder=6)
    back.text(0.15, 1.65, "$F_L$", color=GREEN, fontsize=17, bbox=box, zorder=6)
    back.text(-1.6, 0.42, "low pressure", color="#17479e", weight="bold", ha="center", bbox=box, zorder=6)
    back.text(-1.6, -0.48, "high pressure", color=RED, weight="bold", ha="center", va="center", bbox=box, zorder=6)
    back.text(5.0, 1.15, "wingtip vortex", color=ORANGE, weight="bold", ha="center", bbox=box, zorder=6)
    back.text(0, -1.5, "downwash", color=BLUE, weight="bold", ha="center", fontsize=14, bbox=box, zorder=6)
    back.set_title("Seen from behind", loc="left", x=0.02)
    bare(back, (-6.8, 6.8), (-2.4, 2.4))
    fig.subplots_adjust(hspace=0.08)
    save(fig, "wingtip_vortices")


def induced_angle():
    fig, (ax, tri) = plt.subplots(1, 2, figsize=(13, 5.6), gridspec_kw=dict(width_ratios=[2.5, 1]))
    al, ai = np.radians(24), np.radians(10)  # exaggerated
    te = np.array([3.2, 0.0])

    def ray(angle, r):
        return te + r * np.array([-np.cos(angle), np.sin(angle)])

    body = rotate((naca(0.05, 0.4, 0.12) - [1, 0]) * 4.2, -al) + te
    ax.add_patch(Polygon(body, fc=LIGHT, ec="black", lw=2))
    ax.plot(*zip(te, ray(al, 7.6)), color=ORANGE, lw=1.8, ls="--")
    ax.plot(*zip(te, ray(ai, 8.2)), color=BLUE, lw=1.8, ls="--")
    ax.plot(*zip(te, ray(0, 8.2)), color=GRAY, lw=1.8, ls="--")
    ax.text(*(ray(al, 7.65) + [0, 0.1]), "chord line", color=ORANGE, ha="right", va="bottom")
    ax.text(*(ray(0, 8.3)), "free stream\ndirection", color=GRAY, ha="right", va="center")
    ax.text(*(ray(ai, 8.3) + [0, 0.05]), "local airflow", color=BLUE, ha="right", va="center")
    for r, lo, hi, label, color in ((7.0, 0, al, r"$\alpha$", "black"), (5.2, 0, ai, r"$\alpha_i$", RED),
                                    (5.2, ai, al, r"$\alpha_e$", GREEN)):
        th = np.linspace(lo, hi, 40)
        pts = np.array([ray(t, r) for t in th])
        ax.plot(*pts.T, color=color, lw=2)
        arrow(ax, pts[-3], pts[-1], color, 2, ms=12)
        arrow(ax, pts[2], pts[0], color, 2, ms=12)
        ax.text(*ray((lo + hi) / 2 + (0.06 if r == 7 else 0), r + 0.32), label, color=color, fontsize=19, ha="center",
                va="center", bbox=dict(fc="white", ec="none", pad=1))
    cp = ray(al, 3.0) + [0, 0.05]
    length = 2.6
    tip = cp + length * np.array([np.sin(ai), np.cos(ai)])
    arrow(ax, cp, tip, BLUE, 3, ms=20, zorder=6)
    arrow(ax, cp, (cp[0], tip[1]), GREEN, 3, ms=20, zorder=6)
    arrow(ax, (cp[0], tip[1]), tip, RED, 3, ms=16, zorder=6)
    ax.text(cp[0] - 0.12, tip[1] - 0.35, "$F_L$", color=GREEN, fontsize=18, ha="right")
    ax.text(tip[0] + 0.12, tip[1] - 0.35, r"$F_\ell$ (perpendicular to the local airflow)", color=BLUE, fontsize=15)
    ax.text((cp[0] + tip[0]) / 2, tip[1] + 0.28, "$F_{D_i}$", color=RED, fontsize=18, ha="center")
    bare(ax, (-6.9, 5.2), (-0.5, 4.5))

    h, s = 3.0, 1.15
    arrow(tri, (0, 0), (s, h), BLUE, 3.2, ms=22)
    arrow(tri, (0, 0), (0, h), GREEN, 3.2, ms=22)
    arrow(tri, (0, h), (s, h), RED, 3.2, ms=20)
    tri.add_patch(Arc((0, 0), 2.2, 2.2, theta1=np.degrees(np.arctan2(h, s)), theta2=90, lw=1.8))
    tri.text(0.23, 1.28, r"$\alpha_i$", fontsize=18, ha="center")
    tri.text(-0.12, 1.6, r"$F_L=F_\ell\cos\alpha_i$", color=GREEN, fontsize=16, ha="right")
    tri.text(0.85, 1.6, r"$F_\ell$", color=BLUE, fontsize=18)
    tri.text(s / 2, h + 0.3, r"$F_{D_i}=F_\ell\sin\alpha_i$", color=RED, fontsize=16, ha="center")
    bare(tri, (-2.1, 1.9), (-0.4, 3.7))
    save(fig, "induced_angle")


def chord_dist(r):
    """Chord (as a fraction of the maximum) at radius fraction r."""
    r = np.abs(r)
    inner = PchipInterpolator([0, 0.1, 0.3, 0.55, 0.72, 0.9], [0.22, 0.32, 0.72, 0.97, 1, 0.88])(np.minimum(r, 0.9))
    return np.where(r < 0.9, inner, 0.88 * np.sqrt(np.clip(1 - ((r - 0.9) / 0.1) ** 2, 0, None)))


def propeller():
    fig, (ax, sec) = plt.subplots(2, 1, figsize=(9.5, 8.2), gridspec_kw=dict(height_ratios=[1.15, 1]))
    r = np.linspace(0.06, 1, 200)
    w = 0.13 * chord_dist(r)
    for s in (1, -1):
        ax.add_patch(Polygon(np.r_[np.c_[s * r, w], np.c_[s * r, -w][::-1]], fc=LIGHT, ec="black", lw=2))
    ax.add_patch(plt.Circle((0, 0), 0.065, fc="white", ec="black", lw=2, zorder=4))
    ax.plot(0, 0, "o", color=GREEN, ms=8, zorder=5)
    ax.annotate("$F_T$ (out of the page)", (-0.02, 0.02), (-0.42, 0.26), color=GREEN, fontsize=14, ha="center",
                arrowprops=dict(arrowstyle="-", color=GREEN, lw=1), zorder=6)
    r0, r1 = 0.58, 0.625
    m = (r >= r0) & (r <= r1)
    ax.add_patch(Polygon(np.r_[np.c_[r[m], w[m]], np.c_[r[m], -w[m]][::-1]], fc=ORANGE, ec=ORANGE, zorder=5))
    dim(ax, (0, 0.3), (1, 0.3), BLUE)
    ax.text(0.5, 0.315, "$R$", color=BLUE, fontsize=16, ha="center", va="bottom")
    ax.plot([1, 1], [0.02, 0.33], color=BLUE, ls=":", lw=1.2)
    ax.plot([0, 0], [0.16, 0.33], color=BLUE, ls=":", lw=1.2)
    arrow(ax, (0, -0.22), (r0, -0.22), ORANGE)
    ax.text(r0 / 2, -0.235, "$r$", color=ORANGE, fontsize=16, ha="center", va="top")
    ax.plot([r0, r0], [-0.14, -0.27], color=ORANGE, ls=":", lw=1.2)
    ax.plot([r1, r1], [-0.14, -0.27], color=ORANGE, ls=":", lw=1.2)
    ax.text((r0 + r1) / 2, -0.28, "$dr$", color=ORANGE, fontsize=16, ha="center", va="top")
    arc = Arc((0, 0), 2.3, 2.3, theta1=-9, theta2=9, color=PURPLE, lw=2.4)
    ax.add_patch(arc)
    e = np.radians(9)
    arrow(ax, 1.15 * np.array([np.cos(e - .02), np.sin(e - .02)]), 1.15 * np.array([np.cos(e), np.sin(e)]), PURPLE, 2.4)
    ax.text(1.18, 0, r"$\Omega$", color=PURPLE, fontsize=19, va="center")
    ax.set_title("Seen from above", loc="left", x=0.02)
    bare(ax, (-1.1, 1.35), (-0.4, 0.42))

    body = rotate(naca(0.05, 0.4, 0.14) - [0.3, 0], -np.radians(7))
    sec.add_patch(Polygon(body, fc="#f6dcc0", ec="black", lw=2))
    for y in (-0.06, 0.02, 0.1):
        arrow(sec, (-0.82, y), (-0.5, y), BLUE)
    sec.text(-0.66, 0.15, r"$v_\infty(r)=\Omega r$", color=BLUE, fontsize=15, ha="center")
    arrow(sec, (0, 0.05), (0, 0.42), GREEN, 3, ms=20)
    sec.text(0.03, 0.37, "$dF_L$", color=GREEN, fontsize=16)
    arrow(sec, (0, 0.05), (0.36, 0.05), RED, 3, ms=20)
    sec.text(0.38, 0.05, "$dF_D$", color=RED, fontsize=16, va="center",
             bbox=dict(fc="white", ec="none", pad=1, alpha=0.8))
    le, te = body[np.argmin(body[:, 0])], body[np.argmax(body[:, 0])]
    dim(sec, (le[0], -0.2), (te[0], -0.2), ORANGE)
    sec.text((le[0] + te[0]) / 2, -0.215, "$c(r)$", color=ORANGE, fontsize=16, ha="center", va="top")
    for p in (le, te):
        sec.plot([p[0]] * 2, [p[1] - 0.01, -0.22], color=ORANGE, ls=":", lw=1.2)
    sec.set_title("Cross-section of the shaded blade element", loc="left", x=0.02)
    bare(sec, (-1.0, 1.1), (-0.3, 0.48))
    fig.subplots_adjust(hspace=0.1)
    save(fig, "propeller_blade_element")


def propeller_torque():
    fig, (ax, tq) = plt.subplots(1, 2, figsize=(13.5, 6.6), gridspec_kw=dict(width_ratios=[1.45, 1]))
    er, et, up = np.array([0.8, 0.5]), np.array([0.72, -0.36]), np.array([0, 1.0])

    def place(sec, r, s):
        """Blade section at radius r; s=+1 or -1 selects the blade."""
        c = 1.6 * chord_dist(r / 4)
        t, z = (sec[:, 0] - 0.3) * c, sec[:, 1] * c
        ang = np.radians(-9)
        t, z = t * np.cos(ang) - z * np.sin(ang), t * np.sin(ang) + z * np.cos(ang)
        return s * r * er + np.outer(s * t, et) + np.outer(z, up)

    sec = naca(0.05, 0.4, 0.2)
    for s in (1, -1):
        rr = np.linspace(0.3, 4, 80)
        outline = np.array([place(sec, r, s) for r in rr])
        n = len(naca()) // 2
        for k in (0, n):
            ax.plot(*outline[:, k].T, color=GRAY, ls="--", lw=1.5)
        a, b = place(sec, 2.75, s), place(sec, 3.0, s)
        back_, front = (b, a) if s > 0 else (a, b)
        ax.add_patch(Polygon(back_, fc="#e2b98c", ec="black", lw=1.5, zorder=4))
        for k in range(len(front) - 1):
            ax.add_patch(Polygon([front[k], front[k + 1], back_[k + 1], back_[k]], fc="#e2b98c", ec="#e2b98c", zorder=4))
        ax.add_patch(Polygon(front, fc="#f6dcc0", ec="black", lw=2, zorder=5))
        o = s * 2.87 * er + 0.08 * up
        arrow(ax, o, o + 1.35 * up, GREEN, 3, ms=20, zorder=7)
        ax.text(*(o + 1.35 * up + [0.1, -0.1]), "$dF_L$", color=GREEN, fontsize=16)
        d = o + s * 1.45 * et
        arrow(ax, o, d, RED, 3, ms=20, zorder=7)
        ax.text(*(d + s * 0.28 * et), "$dF_D$", color=RED, fontsize=16, ha="center", va="center")
        for k in (-0.28, 0, 0.28):
            p = s * (2.87 + k * 1.3) * er - s * 2.1 * et
            arrow(ax, p, p + s * 0.8 * et, BLUE, 2, ms=14)
        p = s * 2.87 * er - s * 2.55 * et
        ax.text(*(p + ([0, 0.1] if s > 0 else [0.15, -0.1])), r"$v_\infty(r)$", color=BLUE, fontsize=16,
                ha="right" if s > 0 else "left", va="center")
    ax.add_patch(plt.Circle((0, 0), 0.17, fc="white", ec="black", lw=2, zorder=6))
    arrow(ax, (0, 0.17), (0, 1.0), "black", 1.4, ms=12)
    th = np.radians(np.linspace(-160, 130, 80))
    ax.plot(0.42 * np.cos(th), 0.95 + 0.14 * np.sin(th), color=PURPLE, lw=2.4)
    e = np.array([0.42 * np.cos(th[-1]), 0.95 + 0.14 * np.sin(th[-1])])
    arrow(ax, e + [0.06, -0.01], e + [-0.05, 0.0], PURPLE, 2.4)
    ax.text(0.52, 0.98, r"$\Omega$", color=PURPLE, fontsize=19, va="center")
    ax.set_title("One element on each blade", loc="left", x=0.02)
    bare(ax, (-4.8, 4.6), (-3.1, 3.4))

    tq.plot([-2, 2], [0, 0], color=GRAY, lw=2, ls="--")
    tq.add_patch(plt.Circle((0, 0), 0.12, fc="white", ec="black", lw=2, zorder=5))
    for s in (1, -1):
        arrow(tq, (2 * s, 0), (2 * s, -1.15 * s), RED, 3.2, ms=22)
        tq.plot(2 * s, 0, "o", color=RED, ms=6)
        tq.text(2 * s + 0.12, -0.75 * s, "$dF_D$", color=RED, fontsize=16, va="center")
        dim(tq, (0.14 * s, 0.22), (2 * s, 0.22))
        tq.text(s, 0.3, "$r$", fontsize=16, ha="center", va="bottom")
    for rad, color, sgn, label, pos in ((0.95, PURPLE, 1, r"$\Omega$", (0, 1.12)),
                                        (0.95, RED, -1, r"$d\tau$ opposes $\Omega$", (0, -1.18))):
        th = np.radians(np.linspace(50, 130, 40) if sgn > 0 else np.linspace(-50, -130, 40))
        tq.plot(rad * np.cos(th), rad * np.sin(th), color=color, lw=2.6)
        q = rad * np.c_[np.cos(th), np.sin(th)]
        arrow(tq, q[-3], q[-1], color, 2.6, ms=18)
        tq.text(*pos, label, color=color, fontsize=16, ha="center", va="bottom" if sgn > 0 else "top")
    tq.set_title("Seen from above", loc="left", x=0.02)
    bare(tq, (-2.4, 2.8), (-1.8, 1.8))
    fig.subplots_adjust(wspace=0.03)
    save(fig, "propeller_torque")


if __name__ == "__main__":
    for make in (terminal_velocity, airfoil_pressure, angle_of_attack, flat_plate_vortex, lift_curves,
                 planform, wingtip_vortices, induced_angle, propeller, propeller_torque):
        make()
