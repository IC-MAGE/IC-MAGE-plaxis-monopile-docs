"""DM2 pile section, initial pore pressure and structured mesh rings."""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import numpy as np

from _common import DIAGRAM, blue, navy, pale, sand, save, workbook


def number(value):
    """Use a minus sign for negative elevations and pressures."""
    return f"{value:g}".replace("-", "−")


def section(book):
    """Draw the pile and plot the two user-defined pressure intervals above the water table."""
    (surface,), (head,), (diameter,), (length,), (height,) = book["Main"].iter_rows(
        min_row=6, max_row=10, min_col=2, max_col=2, values_only=True
    )
    toe, top = surface - length, surface + height
    layers = list(
        book["Borehole"].iter_rows(min_row=3, max_row=7, min_col=3, max_col=8, values_only=True)
    )
    fill_base = layers[1][1]
    if (
        [row[3] for row in layers]
        != ["User-defined", "Interpolate", "Interpolate", "User-defined", "Hydrostatic"]
        or head != layers[-1][0]
        or surface != 0
    ):
        raise ValueError("Check the DM2 borehole pressure profile and Main B6:B7.")

    # Plot the upper 8 m. PLAXIS uses negative pressure below the water table.
    base = -8
    z = [surface, layers[0][1], layers[3][0], head, base]
    u = [*layers[0][4:], *layers[3][4:], 10 * (base - head)]  # water unit weight 10 kN/m³
    blue = "tab:blue"

    # One plotted metre is the same length in X and Z. Align both plots at Z=0.
    fig = plt.figure(figsize=(10, 7.45))
    m = 0.334
    left = fig.add_axes([0.083, 0.11, 15.9 * m / 10, 19.6 * m / 7.45])
    left.set(xlim=(-7.95, 7.95), ylim=(-8, 11.6), ylabel="Elevation, Z (m)")
    left.set_aspect("equal", adjustable="box")
    levels = [base, head, toe, fill_base, surface, top / 2, top]
    left.set_yticks(levels, labels=[number(v) for v in levels])
    left.set_xticks([])
    left.spines[["top", "right", "bottom"]].set_visible(False)
    left.tick_params(axis="both", labelsize=11)
    left.yaxis.label.set_fontsize(12)
    # Soil colours change only at the base of the fill.
    left.axhspan(fill_base, surface, color="#f6dfb6")
    left.axhspan(base, fill_base, color="#edcd96")
    left.axhline(fill_base, color="#916530", lw=1)
    left.axhline(0, color="0.2", lw=1.2)
    left.axhline(head, color=blue, ls="--", lw=1.7)
    left.text(-7.5, 0.3, "Ground level", fontsize=11)
    left.text(-7.5, -1.45, "Dunkirk sand\nhydraulic fill", va="center", fontsize=11)
    left.text(-7.5, -4.2, "Dunkirk sand", va="center", fontsize=11)
    left.text(-7.5, -6.2, f"Water table at {number(head)} m", color="#125490", fontsize=11)
    # Open steel tube. Only the two shaft walls are drawn.
    radius = diameter / 2
    for x in [-radius, radius]:
        left.plot([x, x], [toe, top], color="0.17", lw=2)
    left.plot([-radius, radius], [top, top], color="0.17", lw=2)
    left.annotate(
        "",
        xy=(5.2, top),
        xytext=(0.4, top),
        arrowprops=dict(arrowstyle="-|>", color=blue, lw=2, mutation_scale=17),
    )
    left.text(2.8, top + 0.48, "Force (+X)", ha="center", color=blue, fontsize=12)
    left.text(-0.8, toe + 0.27, "Toe", ha="right", fontsize=10)

    def arrow(a, b, style):
        left.add_patch(
            FancyArrowPatch(
                a, b, arrowstyle=style, color="0.22", lw=1, mutation_scale=12, shrinkA=0, shrinkB=0
            )
        )

    for level in (toe, top):
        left.plot([0.55, 4], [level, level], lw=0.8, color="0.3", ls=":")
    for z1, z2, name in [(surface, top, "$h$"), (toe, surface, "$L$")]:
        arrow((3.2, z1), (3.2, z2), "<->")
        left.text(3.55, (z1 + z2) / 2, name, va="center", fontsize=11)
    for sign in [-1, 1]:
        arrow((sign * 2.0, 7.9), (sign * radius, 7.9), "->")
    left.text(-1.45, 8.45, "$D$", fontsize=11, ha="right")

    right = fig.add_axes([0.68, 0.11, 0.29, 8 * m / 7.45])
    right.set(xlim=(-30, 20), ylim=(-8, 0))
    right.set_xticks([-30, -20, -10, 0, 10, 20])
    right.set_yticks(z[::-1], labels=[number(v) for v in z[::-1]])
    right.spines[["right", "top"]].set_visible(False)
    right.set_xlabel("Pore water pressure (kPa)", fontsize=11, labelpad=8)
    right.tick_params(labelsize=10)
    right.axvline(0, color="0.5", lw=1.1)
    right.axhline(head, color=blue, ls="--", lw=1.7)
    right.plot(u, z, "o-", lw=2, ms=5, color=blue, clip_on=False)
    for x, y, offset, va in [
        (u[0], surface, -1.5, "top"),
        (u[1], (z[1] + z[2]) / 2, -2, "center"),
        (u[3], head, 5, "top"),
        (u[4], base, 7, "bottom"),
    ]:
        right.text(
            x + offset,
            y + (0.07 if y == base else -0.16 if y == head else 0),
            number(x),
            ha="left" if offset > 0 else "right",
            va=va,
            fontsize=10.5,
        )
    right.set_title("Initial pore water pressure", loc="left", pad=13, fontsize=12)
    fig.text(0.674, 0.91, "Dunkirk DM2", fontsize=15, weight="bold")
    fig.text(0.674, 0.857, "Pile geometry", fontsize=12, weight="bold")
    for k, (label, value) in enumerate(
        [
            ("Diameter, $D$", f"{diameter:g} m"),
            ("Stickup, $h$", f"{height:g} m"),
            ("Embedded length, $L$", f"{length:g} m"),
        ]
    ):
        fig.text(0.674, 0.814 - 0.044 * k, label, fontsize=11)
        fig.text(0.969, 0.814 - 0.044 * k, value, fontsize=11, ha="right")
    fig.text(0.674, 0.645, "PLAXIS pressure convention", fontsize=11.5, weight="bold")
    fig.text(0.674, 0.598, "Positive above the water table", fontsize=10.4)
    fig.text(0.674, 0.558, "Negative below the water table", fontsize=10.4)
    return save(fig, "excel/section.png", dpi=180, pad=0.13)


@plt.rc_context(DIAGRAM)
def rings(book):
    """Section normal to the shaft. Both axes use metres at the same scale."""
    length, diameter = book["Main"]["B9"].value, book["Main"]["B8"].value
    spacing, offset = [c.value for c in book["Pile geometry"]["J4:K4"][0]]
    # At 30,000 target elements the DM2 preset uses 40 intervals and a radial offset of 0.1D.
    if (
        None in (spacing, offset)
        or book["Mesh settings"]["B5"].value != 30000
        or not np.allclose([spacing, offset], [length / 40, diameter / 10])
    ):
        raise ValueError("Check the mesh target and recalculate Pile geometry J4:K4 in Excel.")
    fig, ax = plt.subplots(figsize=(9.1, 4.6))
    left, right = -0.165, 0.38
    ax.set(xlim=(left, right), ylim=(-0.144, 0.136))
    ax.set_aspect("equal", adjustable="box")
    ax.axis("off")
    ax.axvspan(left, 0, color=pale)
    ax.axvspan(0, right, color=sand)
    ax.axvline(0, color=navy, lw=3.0)
    for y in (-spacing, 0, spacing):
        ax.plot([0, offset], [y, y], color=blue, lw=2.3, solid_capstyle="butt")
    ax.text(-0.083, 0.105, "Inside the pile", va="center", ha="center")
    ax.text(0.296, 0.105, "Surrounding soil", va="center", ha="center")
    ax.annotate(
        "Steel plate",
        xy=(0, 0),
        xytext=(-0.084, -0.049),
        ha="center",
        va="center",
        arrowprops={"arrowstyle": "-", "color": navy, "lw": 1.1},
    )
    ax.annotate(
        "Ring",
        xy=(0.053, -spacing),
        xytext=(0.125, -0.117),
        ha="left",
        va="center",
        arrowprops={"arrowstyle": "-", "color": navy, "lw": 1.1},
    )

    def dimension(a, b):
        ax.add_patch(
            FancyArrowPatch(
                a, b, arrowstyle="<->", mutation_scale=13, color=navy, lw=1.25, shrinkA=0, shrinkB=0
            )
        )

    ax.plot([offset, offset], [spacing, 0.039], ls=":", lw=1, color=navy)
    dimension((0, 0.055), (offset, 0.055))
    ax.text(0.096, 0.065, "Radial offset (K4)", va="center", weight="bold")
    ax.text(0.096, 0.038, f"{offset:.4f} m", va="center")
    for y in [0, -spacing]:
        ax.plot([offset, 0.162], [y, y], ls=":", lw=1, color=navy)
    dimension((0.146, 0), (0.146, -spacing))
    ax.text(0.165, -0.037, "Vertical spacing (J4)", va="center", weight="bold")
    ax.text(0.165, -0.065, f"{spacing:.3f} m", va="center")
    return save(fig, "excel/rings.png")


def main():
    with workbook() as book:
        return section(book), rings(book)


if __name__ == "__main__":
    main()
