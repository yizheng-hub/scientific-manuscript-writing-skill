"""Render three original, deterministic teaching plates from invented measurements."""

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyArrowPatch, Polygon

OUT = Path(__file__).resolve().parents[1] / "assets" / "visual-exemplars"
BLUE, ROSE, GREEN, PLUM = "#487bb0", "#d56861", "#349789", "#9073af"
INK = "#192c40"
mpl.rcParams.update(
    {
        "font.family": "Times New Roman",
        "font.size": 12,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "svg.fonttype": "none",
        "svg.hashsalt": "plates",
        "legend.frameon": False,
        "axes.linewidth": 0.85,
        "axes.titleweight": "bold",
        "axes.titlepad": 9,
        "axes.titlesize": 14,
        "text.color": INK,
        "axes.titlecolor": INK,
    }
)


def finish(fig, name):
    for ext in ("png", "svg"):
        fig.savefig(
            OUT / f"{name}.{ext}",
            dpi=300,
            bbox_inches="tight",
            pad_inches=0.055,
            metadata={"Date": None} if ext == "svg" else {},
        )
    svg = OUT / f"{name}.svg"
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text(encoding="utf8").splitlines()) + "\n", encoding="utf8")
    plt.close(fig)


def coast():
    # Synthetic survey in a local Cartesian coordinate system (km).
    fig = plt.figure(figsize=(11, 6.35))
    a = fig.add_axes([0.025, 0.23, 0.54, 0.708])
    b = fig.add_axes([0.64, 0.616, 0.337, 0.32])
    c = fig.add_axes([0.64, 0.102, 0.337, 0.30])
    x, y = np.meshgrid(np.linspace(0, 60, 481), np.linspace(0, 46, 369))
    shore = (
        31 + 0.22 * x + 3 * np.sin(x / 5) + 1.4 * np.sin(x / 1.6) + 0.48 * np.cos(2 * x)
    )
    land = (y > shore) | (
        ((x - 9) / 7) ** 2 + ((y - 17) / 4) ** 2 + 0.11 * np.cos(2 * x + y) < 1
    )
    depth = (
        2 + (0.62 * (shore - y)) + 6 * np.cos(x / 7 + y / 8) + 3 * np.sin(x / 4 - y / 6)
    )
    depth = np.maximum(0, depth)
    depth[land] = np.nan
    a.set_title("(a) Depth and survey transects", loc="left")
    a.set_facecolor("#eeeae0")
    cmap = LinearSegmentedColormap.from_list(
        "sea", ["#f5f7da", "#a7dcc4", "#5fb8bc", "#497fa8", "#554780"]
    )
    im = a.contourf(x, y, depth, levels=np.arange(0, 43, 2), cmap=cmap)
    a.contour(
        x,
        y,
        depth,
        levels=np.arange(5, 41, 5),
        colors="white",
        linewidths=0.6,
        alpha=0.8,
    )
    a.contour(x, y, land, levels=[0.5], colors="#857d68", linewidths=0.75)
    a.set(xticks=[], yticks=[], aspect="equal")
    for spine in a.spines.values():
        spine.set_visible(True)
    a.text(6.5, 40, "Mainland", fontstyle="italic")
    a.text(9, 17, "Islet", ha="center", va="center", fontstyle="italic")
    a.annotate(
        "N",
        xy=(56, 44),
        xytext=(56, 38),
        ha="center",
        arrowprops=dict(arrowstyle="-|>", color=INK),
    )
    a.plot([3, 13], [3, 3], color="white", lw=2.4)
    a.text(8, 4, "10 km", ha="center", color="white", weight="bold")
    bar = fig.colorbar(
        im,
        cax=fig.add_axes([0.067, 0.153, 0.45, 0.021]),
        orientation="horizontal",
        ticks=np.arange(0, 41, 10),
    )
    bar.set_label("Depth (m)     ·     White contours every 5 m")
    rng = np.random.default_rng(18)
    colors = [ROSE, PLUM, BLUE]
    for j, (name, col, mark) in enumerate(
        zip(["West", "Central", "East"], colors, ["o", "s", "^"])
    ):
        u = 20 + 14 * j
        dist = np.arange(0, 29, 2)
        row = (30 - dist) * 8
        z = depth[row, u * 8]
        assert np.isfinite(z).all()
        a.plot([u, u], [2, 30], lw=3, c="white")
        a.plot(
            np.full_like(dist, u),
            30 - dist,
            mark + "-",
            color=col,
            mec="white",
            ms=6,
            lw=1.1,
        )
        a.text(
            u,
            32.2,
            name,
            color=INK,
            ha="center",
            bbox=dict(fc="white", ec="none", pad=1.4),
        )
        b.plot(dist, z, mark + "-", label=name, ms=5, color=col, mec="white", mew=0.5)
        # Synthetic grain sizes conditional on depth at the same 15 stations.
        size = np.maximum(0.05, 1.6 - z * 0.036 + rng.normal(0, 0.18, len(z)))
        parts = c.violinplot(size, [j], widths=0.65, showextrema=False)
        parts["bodies"][0].set(fc=col, ec=col, alpha=0.27)
        c.scatter(
            j + np.linspace(-0.14, 0.14, len(size)),
            size,
            s=25,
            color=col,
            marker=mark,
            ec="white",
            lw=0.45,
        )
        c.plot([j - 0.26, j + 0.26], [np.median(size)] * 2, c=INK, lw=1.7)
    b.set_title("(b) Seabed profiles", loc="left")
    b.set(
        xlabel="Distance south from start (km)",
        ylabel="Depth (m)",
        xticks=np.arange(0, 29, 4),
        ylim=(40, 0),
    )
    b.legend(
        loc="lower left",
        ncol=3,
        columnspacing=0.65,
        handlelength=1,
        handletextpad=0.3,
        fontsize=10,
    )
    c.set_title("(c) Grain size at survey stations", loc="left")
    c.set(
        xticks=range(3),
        xticklabels=["West", "Central", "East"],
        ylabel="Diameter (mm)",
        ylim=(0, 2.25),
    )
    c.text(
        0.5,
        0.98,
        "15 stations per transect   ·   Bar = median",
        transform=c.transAxes,
        ha="center",
        va="top",
        fontsize=10.5,
    )
    finish(fig, "map-led-evidence")


def paired():
    rng = np.random.default_rng(51)
    fig = plt.figure(figsize=(11, 5.65))
    a = fig.add_axes([0.067, 0.155, 0.37, 0.74])
    b = fig.add_axes([0.515, 0.155, 0.26, 0.74])
    c = fig.add_axes([0.809, 0.155, 0.175, 0.74])
    labels = ["Linen", "Flax", "Cotton", "Hemp", "Bamboo", "Silk", "Wool", "Ramie"]
    a.set_title("(a) Tensile strength", loc="left")
    b.set_title("(b) Paired change", loc="left")
    c.set_title("(c) Mean and 95% CI", loc="left")
    b.axvline(0, color="#88939c", lw=0.9, ls="--")
    for j, (base, shift) in enumerate(
        zip([38, 29, 32, 43, 36, 25, 30, 40], [10, 8, 5, 3, 1, -2, -5, -8])
    ):
        y = 7 - j
        raw = rng.normal(base, 3.7, 48)
        delta = rng.normal(shift, 3 + j % 3, 48)
        for ax in (a, b, c):
            if j % 2 == 0:
                ax.axhspan(y - 0.5, y + 0.5, color="#f3f6f8", zorder=-2)
        for sign, vals, col in [(1, raw, BLUE), (-1, raw + delta, GREEN)]:
            assert vals.min() > 4 and vals.max() < 65 and np.max(abs(delta)) < 24
            parts = a.violinplot(
                vals,
                [y],
                orientation="horizontal",
                side="high" if sign > 0 else "low",
                widths=0.83,
                showextrema=False,
            )
            parts["bodies"][0].set(fc=col, ec=col, alpha=0.77, lw=0.7)
            lo, mid, hi = np.percentile(vals, [25, 50, 75])
            a.plot([lo, hi], [y + 0.11 * sign] * 2, c="white", lw=1.6)
            a.scatter(mid, y + 0.11 * sign, c=INK, s=13, zorder=4)
        col = PLUM if delta.mean() > 0 else ROSE
        b.scatter(
            delta,
            y + rng.uniform(-0.27, 0.27, len(raw)),
            s=13,
            fc=col,
            alpha=0.48,
            ec="none",
        )
        lo, hi = np.percentile(
            rng.choice(delta, (4000, len(raw))).mean(axis=1), [2.5, 97.5]
        )
        b.plot([lo, hi], [y] * 2, c=INK, lw=2.3)
        b.scatter(
            delta.mean(), y, marker="D", s=37, c=INK, ec="white", lw=0.7, zorder=4
        )
        c.text(
            0.5,
            y,
            f"{delta.mean():+.1f}  [{lo:+.1f}, {hi:+.1f}]".replace("-", "−"),
            ha="center",
            va="center",
            fontsize=12,
        )
    for ax in (a, b, c):
        ax.set_ylim(-0.5, 7.5)
    a.set(
        yticks=range(8), yticklabels=labels[::-1], xlabel="Strength (MPa)", xlim=(4, 65)
    )
    b.set(
        yticks=[],
        xlabel="Treated − untreated (MPa)",
        xlim=(-24, 24),
        xticks=[-20, -10, 0, 10, 20],
    )
    c.set(yticks=[], xticks=[], xlabel="Change (MPa)")
    for ax in (b, c):
        ax.spines["left"].set_visible(False)
    c.spines["bottom"].set_visible(False)
    for x, t, col in [
        (0.068, "Untreated", BLUE),
        (0.182, "Treated", GREEN),
        (0.515, "Mean gain", PLUM),
        (0.608, "Mean loss", ROSE),
    ]:
        fig.text(x, 0.966, t, color=col, weight="bold")
    fig.text(0.27, 0.966, "Dot = median   ·   Bar = IQR")
    fig.text(0.716, 0.966, "Diamond = mean difference")
    finish(fig, "mixed-evidence")


def method():
    fig, ax = plt.subplots(figsize=(11, 4.4))
    ax.set(xlim=(0, 110), ylim=(0, 44), aspect="equal")
    ax.axis("off")

    def label(x, y, t, **kw):
        ax.text(x, y, t, ha="center", va="center", **kw)

    def arrow(x, y, u, v):
        ax.add_patch(
            FancyArrowPatch(
                (x, y), (u, v), arrowstyle="-|>", color=INK, lw=1.2, mutation_scale=13
            )
        )

    def textile(x, y, col):
        for i in range(3):
            u = x + i * 0.55
            v = y + i * 0.65
            ax.add_patch(
                Polygon(
                    [(u, v), (u + 12, v), (u + 15, v + 5), (u + 3, v + 5)],
                    fc=col,
                    ec=INK,
                    lw=0.8,
                )
            )
        for j in range(1, 12):
            ax.plot([x + 1.1 + j, x + 4.1 + j], [y + 1.3, y + 6.3], c="white", lw=0.75)
        for k in range(1, 5):
            ax.plot(
                [x + 1.1 + k * 0.6, x + 13.1 + k * 0.6],
                [y + 1.3 + k, y + 1.3 + k],
                c=INK,
                lw=0.45,
            )

    def machine(x, y, col):
        ax.add_patch(
            Polygon(
                [
                    (x - 1.9, y - 3),
                    (x + 1.9, y - 3),
                    (x + 1.9, y + 3),
                    (x - 1.9, y + 3),
                ],
                fc=col,
                ec=INK,
            )
        )
        for sign in [-1, 1]:
            ax.plot(
                [x - 3, x + 3], [y + sign * 3] * 2, c=INK, lw=5, solid_capstyle="butt"
            )
            arrow(x, y + sign * 3.4, x, y + sign * 6.6)
        ax.plot([x - 1.9, x + 1.9], [y - 1, y + 1], lw=1.6, c="white", ls="--")

    for x, t in [
        (10, "Matched strips"),
        (39, "Random allocation"),
        (64, "Load to failure"),
        (94, "Within-pair difference"),
    ]:
        label(x, 42, t, weight="bold", fontsize=14)
    textile(2, 19, "#d3dce3")
    label(10, 15, "One roll per pair")
    label(10, 11.8, "Adjacent samples", fontsize=11)
    for y, col, name in [(32, BLUE, "Untreated"), (12, GREEN, "Treated")]:
        arrow(19, 22, 29, y)
        textile(31, y - 3, col)
        label(39, y - 5.8, name, color=col, weight="bold")
        arrow(49, y, 58, y)
        machine(64, y, col)
        arrow(70, y, 79, 22)
    label(94, 29, "Stress at failure", weight="bold")
    label(94, 24, "Treated − untreated", fontsize=13)
    label(94, 19.8, "One value per pair")
    ax.plot([82, 106], [16.5] * 2, lw=0.8, color="#adb9bf")
    label(94, 13, "Resample pairs")
    label(94, 9.5, "within each fabric")
    label(
        55,
        1.3,
        "Illustrative design   ·   Match by roll and weave direction   ·   Keep both strips together during resampling",
        fontsize=11,
    )
    finish(fig, "paired-design")


if __name__ == "__main__":
    method()
    paired()
    coast()
