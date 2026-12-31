"""DM2 shaft contact and alternative zero-thickness interface strength sources."""

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle

from _common import DIAGRAM, amber, blue, navy, sand, save, steel, teal, workbook


def check_dm2(book):
    """The green path in the decision diagram follows these DM2 settings."""
    settings = book["Interface settings"]
    strengths = book["Soil materials"]["O3:P5"]
    if not (
        settings["B3"].value == "Outside shaft"
        and settings["B10"].value == "Use borehole assignments"
        and all(cell.value == "soil_tab" for (cell,) in book["Borehole"]["I3:I7"])
        and all(c.value is not None for row in strengths for c in row)
    ):
        raise ValueError("Check the highlighted DM2 choices against the workbook.")


@plt.rc_context(DIAGRAM)
def faces():
    """Compare the outside contact with outside and inside shaft contact in plan."""
    fig, axes = plt.subplots(1, 2, figsize=(9.7, 4.55))
    for both, ax in enumerate(axes):
        ax.set(xlim=(-1.8, 1.8), ylim=(-1.30, 1.30), aspect="equal")
        ax.axis("off")
        ax.set_title(
            ["Outside shaft (DM2)", "Outside and inside shaft"][both],
            weight="bold",
            fontsize=12.7,
            pad=9,
            color=navy,
        )
        ax.add_patch(Rectangle((-1.8, -1.30), 3.6, 2.60, fc=sand, ec="none"))
        ax.add_patch(Circle((0, 0), 1.08, fc="#b6c4d1", ec=blue, lw=3.4))
        ax.add_patch(
            Circle((0, 0), 0.88, fc=sand, ec=amber if both else steel, lw=3.4 if both else 1.1)
        )
        ax.text(0, 0, "Soil plug", ha="center", va="center")
        ax.text(-1.63, 0.93, "Soil", ha="left", va="center")
        ax.annotate(
            "Steel",
            xy=(0.735, 0.65),
            xytext=(1.15, 0.93),
            ha="left",
            va="center",
            arrowprops={"arrowstyle": "-", "color": navy, "lw": 1.1},
        )
    fig.subplots_adjust(wspace=0.06, bottom=0.30, top=0.90, left=0, right=1)
    fig.legend(
        handles=[
            Line2D([], [], color=colour, lw=3, label=label)
            for colour, label in [
                (blue, "Outer zero-thickness interface"),
                (amber, "Inner zero-thickness interface"),
            ]
        ],
        ncol=2,
        loc="center",
        bbox_to_anchor=(0.5, 0.228),
        frameon=False,
        fontsize=11.4,
    )
    fig.text(
        0.5,
        0.098,
        "Steel thickness is exaggerated here. It affects plate stiffness in PLAXIS.\n"
        "The model has no separate steel volume.",
        va="center",
        ha="center",
        linespacing=1.45,
    )
    return save(fig, "excel/zero-contact.png")


def source():
    """Show both choices. Automatic undrained strength applies to IC-MAGE-M06-HCA."""
    blue = "#00669c"
    dark = "#153347"
    fig, ax = plt.subplots(figsize=(10.4, 5.5))
    ax.set(xlim=(0, 10.4), ylim=(0, 5.45))
    ax.axis("off")

    def card(x, y, w, h, title, detail, color=blue):
        ax.add_patch(
            FancyBboxPatch(
                (x - w / 2, y - h / 2),
                w,
                h,
                boxstyle="round,pad=0.01,rounding_size=.065",
                facecolor="#e7f6f0" if color == teal else "#f1f7fd",
                edgecolor=color,
                lw=1.25,
            )
        )
        ax.text(
            x,
            y + h * 0.27,
            title,
            fontsize=11.6,
            weight="bold",
            color=color,
            ha="center",
            va="center",
        )
        ax.text(
            x,
            y - h * 0.132,
            detail,
            fontsize=11.05,
            color=dark,
            ha="center",
            va="center",
            linespacing=1.34,
        )

    def fork(x, top, mid, end, xvals):
        ax.plot([x, x], [top, mid], color=dark, lw=1.3)
        ax.plot([min(xvals), max(xvals)], [mid, mid], color=dark, lw=1.3)
        for xi in xvals:
            ax.add_patch(
                FancyArrowPatch(
                    (xi, mid + 0.01),
                    (xi, end),
                    arrowstyle="-|>",
                    mutation_scale=12,
                    color=dark,
                    lw=1.3,
                    shrinkA=0,
                    shrinkB=0,
                )
            )

    ax.text(
        5.2,
        5.20,
        "Start with Interface settings B10 (§8)",
        ha="center",
        va="center",
        fontsize=14,
        weight="bold",
        color=dark,
    )
    fork(5.2, 4.96, 4.77, 4.5, [3.67, 8.86])
    card(
        3.67,
        3.93,
        7.21,
        1.12,
        "Use borehole assignments (DM2 default)",
        "Choose a source in Borehole I (§4) for each layer.\nA blank uses the soil model default.",
        teal,
    )
    fork(3.67, 3.36, 3.07, 2.8, [1.20, 3.67, 6.14])
    card(
        1.2,
        1.48,
        2.25,
        2.6,
        "soil_tab  ·  DM2",
        "Soil materials (§2)\nO and P\n\nDefault cohesion\nand friction angle",
        teal,
    )
    card(
        3.67,
        1.48,
        2.25,
        2.6,
        "su_profile",
        "Interface Su (§9)\nor Profile point (§10)\n\nUse one profile for\nIC-MAGE-M06-HCA.",
    )
    card(
        6.14,
        1.48,
        2.25,
        2.6,
        "Named material",
        "Optional interface\nmaterials (§10)\n\nEnter the name,\ne.g. Su_intf_1.",
    )
    card(
        8.86,
        2.34,
        2.89,
        4.3,
        "Automatic calculation",
        "IC-MAGE-M06-HCA\nshaft layers only\n\nFit undrained strength\nfrom the initial stress\nand Lode angle.\n\nThis takes precedence\nover the layer request.",
    )
    return save(fig, "excel/shaft-source.png", dpi=180, pad=0.12)


def main():
    with workbook() as book:
        check_dm2(book)
    return faces(), source()


if __name__ == "__main__":
    main()
