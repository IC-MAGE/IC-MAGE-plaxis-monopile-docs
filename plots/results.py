"""Reproduce Notebook 03 from the DM2 tables without a PLAXIS installation."""

import json

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from _common import RESPONSE, save

measures = [
    ("ground_level_ux_m", 1000, "Displacement (mm)"),
    ("ground_level_rotation_rad", 180 / np.pi, "Rotation (degrees)"),
]


def read_results():
    """Check the saved run and identify accumulation steps on the main branch."""
    checks = json.loads(RESPONSE.with_name("checks.json").read_text(encoding="utf-8-sig"))
    if (
        checks["status"] != "ok"
        or checks["phases_completed"] != checks["phases_expected"]
        or checks["warnings"]
    ):
        raise ValueError("Review checks.json before using these results.")

    response = pd.read_csv(RESPONSE)
    main = response.loc[response["branch"] == "main"]
    acc = main.loc[main["role"] == "accumulation"]
    last = acc.groupby("trace_sequence", sort=False).tail(1).copy()

    if not (
        last["phase_end"].all()
        and last["phase"].tolist() == [20, 37, 56, 79]
        and last["N_package"].tolist() == [5099, 3299, 8099, 11099]
        and last["N_accumulated"].tolist() == [5099, 8398, 16497, 27596]
    ):
        raise ValueError("Check the four DM2 package endpoints before reporting totals.")

    origins = main.loc[main["package_zero"]]
    if not (
        origins["phase"].tolist() == [11, 30, 47, 66]
        and origins["trace_sequence"].tolist() == last["trace_sequence"].tolist()
    ):
        raise ValueError("Check the four DM2 accumulation references.")
    return main, acc, last, origins


def total_cycles(main, last):
    """Include the irregular cycle once per package. Recording adds no physical cycles."""
    irregular = main.loc[(main["role"] == "irregular") & main["phase_end"]]
    completed = irregular.groupby("trace_sequence", sort=False).tail(1)
    if completed["phase"].tolist() != [6, 25, 42, 61]:
        raise ValueError("Check where the four initial irregular cycles finish.")

    irregular_count = main.index.isin(completed.index).cumsum()
    total = main["N_accumulated"] + irregular_count
    end_counts = total.loc[last.index]

    fig, axes = plt.subplots(2, 1, figsize=(9, 6), sharex=True, layout="constrained")
    fig.suptitle("Total ground-level movement from the end of Phase 2")
    for ax, (field, scale, label) in zip(axes, measures, strict=True):
        ax.plot(total, main[field] * scale)
        ax.plot(end_counts, last[field] * scale, "o", label="Package end")
        ax.set_ylabel(label)
        ax.set_xlim(left=0)
    axes[0].legend()
    axes[1].set_xticks([0, *end_counts])
    axes[1].set_xlabel("Total cycles, N")
    return save(fig, "visualisation/total-cycles.png", dpi=160, pad=None)


def packages(main, acc, origins):
    """Keep fractional cycle counts on the log axis. Mark each accumulation phase end."""
    fig, axes = plt.subplots(2, 4, figsize=(12, 6), sharex="col", layout="constrained")
    for col, (_, origin) in enumerate(origins.iterrows()):
        sequence = origin["trace_sequence"]
        part = acc.loc[(acc["trace_sequence"] == sequence) & (acc["N_package"] > 0)]
        average = origin["force_kN"]
        peak = main.loc[main["trace_sequence"] == sequence, "force_kN"].max()
        axes[0, col].set_title(f"Package {col + 1}\nAverage {average:g} kN\nPeak {peak:g} kN")

        for row, (field, scale, _) in enumerate(measures):
            values = part["package_" + field] * scale
            axes[row, col].semilogx(part["N_package"], values)
            ends = part["phase_end"]
            axes[row, col].plot(part.loc[ends, "N_package"], values.loc[ends], "o")
        axes[1, col].set_xlabel("Accumulated cycles")

    axes[0, 0].set_ylabel("Accumulated displacement (mm)")
    axes[1, 0].set_ylabel("Accumulated rotation (degrees)")
    return save(fig, "visualisation/packages.png", dpi=160, pad=None)


def main():
    history, acc, last, origins = read_results()
    return total_cycles(history, last), packages(history, acc, origins)


if __name__ == "__main__":
    main()
