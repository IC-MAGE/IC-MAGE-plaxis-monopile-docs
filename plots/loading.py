"""DM2 loading programme and the first package's two phase diagrams."""

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, Rectangle
import numpy as np
import pandas as pd

from _common import (
    DIAGRAM,
    RESPONSE,
    amber,
    blue,
    navy,
    pale,
    save,
    steel,
    teal,
    workbook,
)


def packages(book):
    """Read the mean and amplitude in kN and number of accumulation cycles."""
    return [
        (mean, amplitude, count)
        for mean, amplitude, _, _, count in book["Cyclic loads"].iter_rows(
            min_row=3, max_row=6, min_col=4, max_col=8, values_only=True
        )
    ]


@plt.rc_context(DIAGRAM)
def sequence(loads):
    """Order the branches schematically. Horizontal distance does not represent elapsed time."""
    fig, ax = plt.subplots(figsize=(10, 4.2))
    cycles = [count + 1 for _, _, count in loads]
    t = np.linspace(0, 1, 201)
    for i, (average, amplitude, _) in enumerate(loads):
        peak = average + amplitude
        x = i * 4
        # The ramp leads into the irregular cycle. Only the cycle adds to the physical count.
        ax.plot([x, x + 0.36], [0, average], color=blue, lw=2.3)
        for j, colour in enumerate([blue, teal]):
            ax.plot(
                x + 0.36 + 1.13 * (j + t),
                average + amplitude * np.sin(2 * np.pi * t),
                lw=2.3,
                color=colour,
            )
        # Accumulation starts from the average reached at the end of the irregular cycle.
        ax.plot(
            [x + 2.62, x + 3.64],
            [average, average],
            lw=2.2,
            color=amber,
            ls=(0, (3, 1.6)),
            dash_capstyle="butt",
        )
        if i < len(loads) - 1:
            ax.plot([x + 3.64, x + 4], [average, 0], color=steel, lw=1.8)
            ax.axvline(x + 4, ymax=0.645 if i < 2 else 1.0, color="#a6b7c7", ls=(0, (1, 3)), lw=1.1)
        else:
            ax.plot(x + 3.64, average, "o", color=amber, ms=5)
        ax.text(x + 1.205, peak + 3, f"{peak:g} kN", ha="center", weight="bold")
    ax.set(xlim=(-0.06, 16.08), ylim=(-0.5, 90), ylabel="Lateral force (kN)")
    ax.set_yticks([0, 20, 40, 60, 80])
    ax.set_xticks([2, 6, 10, 14], [f"Package {i + 1}\n{n:,} cycles" for i, n in enumerate(cycles)])
    ax.tick_params(axis="x", length=0, pad=8)
    ax.legend(
        handles=[
            Line2D([], [], color=blue, lw=2.3, label="Loading to the mean and initial irregular cycle"),
            Line2D(
                [], [], color=teal, lw=2.3, label="Applied force (first recorded regular cycle)"
            ),
            Line2D([], [], color=amber, lw=2.3, ls="--", label="Accumulation"),
            Line2D([], [], color=steel, lw=1.8, label="Unloading"),
        ],
        loc="upper left",
        frameon=False,
        handlelength=2.2,
        borderaxespad=0.35,
        fontsize=11.3,
    )
    return save(fig, "loading-sequence.png")


def first_package(ends, load):
    """Check the phase ends used by both package 1 diagrams."""
    mean, amplitude, _ = load
    expected = [mean, mean + amplitude, mean - amplitude, mean]
    if not (
        ends.at[7, "parent"] == ends.at[11, "parent"] == 6
        and ends.loc[7:10, "branch"].eq("side").all()
        and ends.loc[11:21, "branch"].eq("main").all()
        and ends.at[20, "start_ups"] == 1
        and np.allclose(ends.loc[3:6, "force_kN"], expected)
        and np.allclose(ends.loc[6:9, "force_kN"], expected)
        and np.allclose(ends.loc[10:20, "force_kN"], mean)
    ):
        raise ValueError("Check the package 1 loads and the two branches from Phase 6.")

    # Phase 11 sets the reference. Each subsequent accumulation adds one increment.
    steps = ends.loc[11:20]
    steps = steps.loc[(steps.index == 11) | (steps.role == "accumulation")]
    if steps.index.tolist() != [11, 12, 14, 16, 18, 20] or steps.N_package.iloc[0] != 0:
        raise ValueError("Check the initialisation and accumulation phase numbers in package 1.")
    # Suppress solver noise at zero load so the diagram never labels a point as −0 kN.
    force = ends.force_kN.mask(ends.force_kN.abs() < 1e-9, 0.0)
    return force, steps.N_package.astype(int)


def cycle_count(force, counts):
    """Recording repeats the force path without adding a physical cycle."""
    fig, (path, hca) = plt.subplots(1, 2, sharey=True, figsize=(7.4, 2.75), layout="constrained")
    path.plot(force.loc[2:6], "o-", label="Initial (1 cycle)")
    path.plot(force.loc[6:10], "s--", fillstyle="none", label="Recording (0)")
    path.set(
        xlabel="PLAXIS phase",
        ylabel="Horizontal force (kN)",
        xticks=range(2, 11),
        yticks=[0, force[3], force[4]],
        ylim=(-1, 14),
    )
    path.legend(loc="upper center", ncols=2, frameon=False, fontsize=9, columnspacing=1.2)
    path.set_title("Package 1")

    hca.plot(counts, force.loc[counts.index], "o-", markersize=3.2)
    ticks = counts.iloc[[0, 3, 4, 5]]
    hca.set_xticks(ticks, [f"{n:,}" for n in ticks])
    hca.set(xlabel="Accumulated cycles", xlim=(-250, 5500))
    hca.set_title("Main branch from Phase 6")
    hca.text(2550, 8, f"{counts.iloc[-1]:,} cycles at {force[11]:g} kN", ha="center")
    hca.text(2550, 1.5, f"Phases {counts.index[0]}–{counts.index[-1]}", ha="center")
    return save(fig, "excel/cycle-count.png", dpi=220, pad=None)


def arrow(ax, a, b, kind="-|>", dashed=False):
    ax.add_patch(
        FancyArrowPatch(
            a,
            b,
            arrowstyle=kind,
            mutation_scale=13,
            color=amber if dashed else navy,
            lw=1.25,
            linestyle="--" if dashed else "-",
            shrinkA=0,
            shrinkB=0,
        )
    )


@plt.rc_context(DIAGRAM)
def phases(force, counts):
    """Phase 11 continues Phase 6. Phase 10 supplies its strain record only."""
    fig, ax = plt.subplots(figsize=(10, 10.4))
    ax.set(xlim=(0, 10), ylim=(0, 10.4))
    ax.axis("off")
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    x, width = 0.05, 5.78
    centre = x + width / 2

    def block(y, head, detail, record=False):
        xx, ww = (6.18, 3.77) if record else (x, width)
        ax.add_patch(
            Rectangle(
                (xx, y - 0.35),
                ww,
                0.70,
                lw=1.1,
                edgecolor=amber if record else blue,
                facecolor="#fff4e8" if record else pale,
            )
        )
        ax.text(xx + ww / 2, y + 0.137, head, weight="bold", ha="center", va="center")
        ax.text(xx + ww / 2, y - 0.14, detail, ha="center", va="center", fontsize=11.2)

    def path(start, end):
        return " → ".join(f"{value:g}" for value in force.loc[start:end]) + " kN"

    block(10, "InitialPhase and Phase 1", "Set K₀ stresses and check equilibrium")
    block(9, "Phase 2 · Activate the pile", "Set the displacement and rotation reference")
    block(8, "Phase 3 · Load to the average", path(2, 3))
    block(7, "Phases 4–6 · Initial irregular cycle", path(3, 6) + "   ·   1 physical cycle")
    for y in [10, 9, 8]:
        arrow(ax, (centre, y - 0.35), (centre, y - 0.65))
    ax.text(6.19, 10.1, "DM2 · Package 1", fontsize=15, weight="bold", va="center")
    for y, dashed, text in [(9.64, False, "Starting phase"), (9.27, True, "Recorded strain path")]:
        arrow(ax, (6.2, y), (6.74, y), dashed=dashed)
        ax.text(6.84, y, text, va="center")
    ax.text(6.19, 8.30, "Recording branch", weight="bold", color=amber, fontsize=12.5)
    ax.text(6.19, 7.92, "Finish before Phase 11.")
    block(7, "Phases 7–9 · Regular cycle", "Record " + path(6, 9), True)
    block(6, "Phase 10 · End recording", "No extra physical cycle", True)
    arrow(ax, (x + width, 7), (6.18, 7))
    arrow(ax, (8.065, 6.65), (8.065, 6.35))
    # The five phase pairs form one vertical sequence. Only the second phase adds cycles.
    start = 5.11
    arrow(ax, (centre, 6.65), (centre, start + 0.32))
    ax.text(0.16, 6.03, "Continue from Phase 6", va="center", weight="bold", fontsize=11.1)
    ax.plot([6.45, 6.45], [5.65, start], color=amber, lw=1.25, ls="--")
    arrow(ax, (6.45, start), (x + width, start), dashed=True)
    for k, (phase, count) in enumerate(counts.iloc[1:].items()):
        y = start - 0.91 * k
        first = phase - 1
        increment = count - counts.iloc[k]
        total = count + 1
        ax.add_patch(Rectangle((x, y - 0.315), width, 0.63, ec=blue, fc=pale, lw=1.15))
        ax.text(x + 0.16, y, f"Phase {first}", ha="left", va="center", weight="bold")
        arrow(ax, (1.44, y), (1.84, y))
        ax.text(2.02, y, f"Phase {first + 1}", ha="left", va="center", weight="bold")
        ax.text(x + width - 0.18, y, f"+{increment:,} cycles", ha="right", va="center")
        ax.text(8.24, y, f"{total:,}", ha="center", va="center", weight="bold", color=blue)
        arrow(ax, (centre, y - 0.315), (centre, y - 0.595))
    ax.text(0.20, 5.60, "Initialise", fontsize=10.8, va="bottom")
    ax.text(1.87, 5.60, "Accumulate", fontsize=10.8, va="bottom")
    ax.text(5.65, 5.60, f"At {force[11]:g} kN", fontsize=10.8, ha="right", va="bottom")
    ax.text(8.24, 5.47, "Total cycles applied to pile", ha="center", va="center", fontsize=10.9)
    block(0.525, "Phase 21 · Unload", path(20, 21))
    ax.text(
        8.24,
        0.525,
        "Totals include the initial\nirregular cycle.",
        ha="center",
        va="center",
        fontsize=11,
    )
    return save(fig, "excel/phase-sequence.png")


def main():
    rows = pd.read_csv(RESPONSE)
    ends = rows.loc[rows.phase_end].set_index("phase")
    with workbook() as book:
        loads = packages(book)
        # Check each Direct list against the saved accumulation phase ends.
        for row, (mean, amplitude, count) in enumerate(loads, start=3):
            increments = [
                int(n) for n in book["High-cycle acc settings"][f"D{row}"].value.split(",")
            ]
            package = ends.loc[ends.package == row - 2]
            acc = package.loc[package.role == "accumulation"]
            if not (
                sum(increments) == count
                and np.array_equal(acc.N_package, np.cumsum(increments))
                and np.allclose(acc.force_kN, mean)
                and np.isclose(package.force_kN.max(), mean + amplitude)
            ):
                raise ValueError(
                    f"Compare Cyclic loads and High-cycle acc settings row {row} with the results."
                )
    force, counts = first_package(ends, loads[0])
    return sequence(loads), cycle_count(force, counts), phases(force, counts)


if __name__ == "__main__":
    main()
