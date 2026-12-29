---
layout: default
title: 4 · Plot ground-level movements
---
# 4 · Plot ground-level displacement and rotation

[Notebook 03](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/03_visualise_results.ipynb)

To plot the ground-level response of DM2, open Notebook 03 beside `03 Results`. Use the [supplied results](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/tree/main/tutorials/Dunkirk%20DM2/03%20Results/DM2) or [your own export](03-extract-results.md#files).

<a id="1-choose-the-displacement-reference"></a>

## 1. Choose the reference for displacement and rotation

**Total movement** is measured from the last step of Phase 2, when the pile is wished in place. It includes the initial irregular load cycle in each package and the three returns to zero load.

**Accumulated movement** is measured within a cyclic load package. The reference is the last step of its first high-cycle initialisation. By this stage the initial irregular load cycle has finished and the pile carries the new average load.

### Ground-level plate readings

The two plate nodes lie on opposite sides of the pile in the loading plane. The left node is at negative X and the right node at positive X. The reader uses the change in each node’s displacement from the selected reference.

| Quantity | Calculation | Total movement field | Accumulated movement field |
|---|---|---|---|
| Horizontal displacement | Mean X displacement of the two nodes | `ground_level_ux_m` | `package_ground_level_ux_m` |
| Small rotation about Y | (Left Z displacement − right Z displacement) / original X span | `ground_level_rotation_rad` | `package_ground_level_rotation_rad` |

At the joint between the two pile segments, `points.csv` can contain several readings for the same node. The reader checks agreement and uses one reading on each side from the lower plate.

## 2. Read the response in calculation order

If you chose a different [output folder](03-extract-results.md#2-export-the-curve-points), change the path in `results.read`. Run **Read the DM2 results**.

The main branch contains the physical loading history. The regular recording cycles belong to separate branches. Their strain paths inform the calculation, but their displacements do not carry forward.

```python
import numpy as np
import matplotlib.pyplot as plt
from icmage_monopile import results

plt.style.use("default")
analysis = results.read("03 Results/DM2")
checks = analysis.checks
print(checks["status"], checks["phases_completed"], "of", checks["phases_expected"], "phases")
for warning in checks["warnings"]:
    print(warning)

if checks["status"] != "ok" or checks["phases_completed"] != checks["phases_expected"] or checks["warnings"]:
    raise ValueError("Review checks.json before using these results.")

main = analysis.response.loc[analysis.response["branch"] == "main"].copy()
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

measures = [
    ("ground_level_ux_m", 1000, "Displacement (mm)"),
    ("ground_level_rotation_rad", 180 / np.pi, "Rotation (degrees)"),
]
```

<a id="3-plot-total-movement-against-total-cycle-number"></a>

## 3. Plot movement from Phase 2 against total cycles

The four packages have average loads of 5, 10, 20 and 40 kN respectively. The model computes an initial irregular load cycle at each new average load level. Run **Figure 1 · Total cycles** to include each of these cycles at the end of the corresponding irregular loading phase.

```python
irregular = main.loc[(main["role"] == "irregular") & main["phase_end"]]
completed = irregular.groupby("trace_sequence", sort=False).tail(1)
if completed["phase"].tolist() != [6, 25, 42, 61]:
    raise ValueError("Check where the four initial irregular cycles finish.")

irregular_count = main.index.isin(completed.index).cumsum()
total = main["N_accumulated"] + irregular_count
end_counts = total.loc[last.index]

fig, axes = plt.subplots(2, 1, figsize=(9, 6), sharex=True, layout="constrained")
fig.suptitle("Total ground-level movement from the end of Phase 2")
for ax, (field, scale, label) in zip(axes, measures):
    ax.plot(total, main[field] * scale)
    ax.plot(end_counts, last[field] * scale, "o", label="Package end")
    ax.set_ylabel(label)
    ax.set_xlim(left=0)
axes[0].legend()
axes[1].set_xticks([0, *end_counts])
axes[1].set_xlabel("Total cycles, N")
plt.show()
```

![Total ground-level displacement and rotation against total cycle number across all four cyclic load packages.](../images/visualisation/total-cycles.png)

*Figure 1. Total displacement and rotation at ground level. The markers indicate the end of each cyclic load package.*

## 4. Plot accumulation within each package

Run **Figure 2 · Accumulation within each package**. Each package has a new reference at its average load after the initial irregular cycle. These references occur at the end of Phases 11, 30, 47 and 66. The horizontal axis is logarithmic. Include the first non-zero reading even when it represents a fraction of a cycle.

```python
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
plt.show()
```

![Accumulated displacement and rotation after the initial irregular cycle in each of the four packages. The panels use separate vertical scales.](../images/visualisation/packages.png)

*Figure 2. Ground-level movement accumulated at the average load in each package. Markers indicate the end of each accumulation phase.*

<a id="6-compare-the-final-readings"></a>

## 5. Compare the final readings

Run **Compare the final readings**. The phase numbers below identify the reference and final accumulation phase of each package.

```python
summary = end_counts.astype(int).to_frame("Total cycles")
phase_pairs = zip(origins["phase"], last["phase"])
summary.insert(0, "Reference → end", [f"{a:.0f} → {b:.0f}" for a, b in phase_pairs])
for prefix, name in [("", "Total"), ("package_", "Accumulated")]:
    summary[f"{name} displacement (mm)"] = last[prefix + "ground_level_ux_m"] * 1000
    summary[f"{name} rotation (°)"] = np.degrees(last[prefix + "ground_level_rotation_rad"])
summary.index = range(1, len(summary) + 1)
summary.index.name = "Package"
summary
```

| Package | Reference → end | Total cycles | Total displacement (mm) | Total rotation (°) | Accumulated displacement (mm) | Accumulated rotation (°) |
|---|---|---:|---:|---:|---:|---:|
| 1 | 11 → 20 | 5,100 | 0.6808 | 0.02203 | 0.3706 | 0.00773 |
| 2 | 30 → 37 | 8,400 | 2.3531 | 0.06434 | 1.2569 | 0.02581 |
| 3 | 47 → 56 | 16,500 | 9.6915 | 0.23109 | 6.2334 | 0.12773 |
| 4 | 66 → 79 | 27,600 | 37.9768 | 0.84940 | 25.1337 | 0.51582 |

At the start of accumulation in package 4 the pile has already moved 12.8431 mm at ground level. This includes the initial irregular cycle up to 80 kN. The subsequent 25.1337 mm accumulates at an average load of 40 kN.

[Return to the tutorials](../index.md)
