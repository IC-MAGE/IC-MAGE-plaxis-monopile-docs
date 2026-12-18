---
layout: default
title: 2 · Build and inspect the analysis
---
# 2 · Build and inspect the PLAXIS analysis

[All tutorials](../index.md) · [Previous · Specify the workbook](01-excel-input.md) · [Notebook 01](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01_build_analysis.ipynb)

Use Notebook 01 to check the completed workbook and build the DM2 analysis. The checks run without PLAXIS. The build requires a licensed PLAXIS 3D Input session and the IC-MAGE-M02-HCA v2.0 model.

The [Windows setup guide](../getting-started.md) covers the private library and PLAXIS scripting components. The reference calculation used PLAXIS 3D 2025.1.

> The DM2 calculation assumes fully drained sand. The builder supports fully drained or fully undrained conditions only. Partial drainage, consolidation and hydromechanically coupled analyses are unsupported.

## 1. Read the workbook

Save and close `01 Inputs/DM2.xlsx`. In your working folder open [01_build_analysis.ipynb](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01_build_analysis.ipynb) in JupyterLab. Run **Read the workbook** with **Shift+Enter**.

```python
from pathlib import Path
from getpass import getpass
from icmage_monopile import hca_ui

workbook = Path("01 Inputs/DM2.xlsx")
inputs = hca_ui.convert_workbook(workbook)
```

The workbook path is relative to the notebook. If Python cannot find the file, check for a duplicated extension such as `DM2.xlsx.xlsx`.

## 2. Check the inputs

Run **Check the inputs** before connecting to PLAXIS.

```python
checked = hca_ui.check_json(inputs)
```

Open `01 Inputs/checks/DM2.check.log`. For this workbook the information message **I5** lists the defaults used for the analysis name and optional model parameters. Compare `DM2.json` with the following inputs.

| Quantity | DM2 input | Where to check in Excel |
|---|---|---|
| Pile geometry | Diameter 0.762 m, embedded length 4 m and stickup 10 m | Worksheet **Main**, cells **B8:B10** |
| Initial void ratio | 0.54 for the fill and 0.628 for the sand | Worksheet **Soil materials**, cells **I3:I5**. Column **K** links to P02 in **Soil parameters**, cells **E7:F7**. |
| Maximum load | `average_kN` + `amplitude_kN` gives 10, 20, 40 and 80 kN | Worksheet **Cyclic loads**, cells **D3:E6**. Column **E** takes the amplitude. |
| Base of the soil domain | Z = −40 m | Worksheet **Borehole**, cell **D7** |

In `loading.cyclic_packages` the field `total_cycles` corresponds to column **G** in worksheet **Cyclic loads**. For package 2 the value is `3299`.

Review any warnings and resolve errors in Excel. Save the workbook and repeat both cells. The build reads the workbook again, so corrections made only in `DM2.json` will be lost.

## 3. Connect to the open Input window

1. Save and close any open project. Leave one empty **PLAXIS 3D Input** window open.
2. In **Expert → Configure remote scripting server**, set port `10000` and a private password. Start the [scripting server](https://bentleysystems.service-now.com/community?id=kb_article&sysparm_article=KB0108870).
3. In JupyterLab run **Build and save**. Enter the password at the hidden prompt. Leave the prompt empty if you have set `PLX_PWD`.

```python
background = False

project = hca_ui.execute(
    "build", workbook,
    background=background,
    port=None if background else 10000,
    password=None if background else getpass("PLAXIS Input password "),
)
print(project)
```

Wait for the build to finish before using Input. The builder saves the mesh and phases and leaves the project open for inspection. You start the calculation separately.

### Optional background build

Close PLAXIS first. Set `background = True` in **Build and save**. The builder opens a licensed Input session in the background and closes it after saving. Reopen the saved project in Input for the checks below.

## 4. Find the saved analysis

Keep `DM2.p3d` with its companion directory `DM2.p3dat`. The analysis builder saves the resolved inputs and phase schedule alongside the workbook checks.

```text
01 Inputs/checks/
  DM2.json
  DM2.check.log
  DM2.complete.json
  DM2.phases.csv
  DM2.phases.json
  …
02 PLAXIS/
  DM2.p3d
  DM2.p3dat/
```

Open `DM2.phases.csv` read-only. Use the following columns to compare the intended loading history with **Staged construction** in Input.

| Column | Meaning |
|---|---|
| `n` | Phase number in Input |
| `parent` | Phase supplying the starting state |
| `branch` | Main loading history or separate recording branch |
| `dN` | Cycle increment ΔN in the accumulation phase |

![PLAXIS Input toolbar with Soil, Structures, Mesh, Flow conditions and Staged construction tabs.](../images/plaxis/toolbar.png)

*The screenshots show an earlier uncalculated DM2 project. The phase numbers below follow the build records for the completed calculation.*

## 5. Inspect the model

**Soil and groundwater.** Check the layer boundaries at Z = −2, −3, −4 and −5.4 m. The fill ends at −3 m. The water table is at −5.4 m. Compare the suction between −2 and −4 m with the 13.5 kPa specified in worksheet **Borehole**, cells **H3** and **G6**.

The fill and both sand materials should use drained M02-HCA with K₀ = 0.4. Compare their initial void ratios with P02 in the assigned parameter sets.

**Structures.** View the pile along Y. The 14 mm elastic plate extends from +10 to −4 m and has zero unit weight. The outside shaft zero-thickness interface ends at the toe. The surface across the pile interior at the toe has no zero-thickness interface.

**Mesh.** Look for thin elements where the mesh rings approach a layer boundary. The comparison mesh has **27,372 soil elements and 43,046 nodes**. The target range is 24,000–36,000 soil elements. Assessing mesh convergence requires a separate sensitivity study.

![The saved DM2 mesh on Y equals zero shown over the whole domain and enlarged at the pile toe. The two embedded shaft edges are highlighted.](../images/plaxis/mesh.png)

*Section at Y = 0 m. The vertical lines indicate the embedded shaft. The right panel shows the mesh at the toe.*

**Curve points.** Locate the two plate nodes on the symmetry plane at ground level. Their X coordinates should be close to −0.381 m and +0.381 m with Y = Z = 0. Check that both points belong to the plate. Slip along the zero-thickness interface can cause the soil and plate to move differently.

## 6. Check the initial phase settings and loading

In **Staged construction**, check for **80 phases including InitialPhase**. Select each of the following phases in the model tree.

| Initial phase and first steps | What to check |
|---|---|
| InitialPhase | K₀ procedure with **Ignore suction** cleared. The pile is inactive. |
| Phase 1 · Nil | Starts from InitialPhase. The plates and horizontal load remain inactive. |
| Phase 2 · Build | The pile is wished in place. The plates and shaft zero-thickness interfaces are active. The horizontal load is inactive. |
| Phases 3–6 | The specified force follows the sequence 5 → 10 → 0 → 5 kN |

**Phase 2 · Pile wished-in-place.** The last saved step sets the reference for total displacement and rotation.

![PLAXIS model tree in the Build phase with plates, zero-thickness interfaces and soil active.](../images/plaxis/model-2.png)

**Phase 11 · First high-cycle initialisation.** The average load is 5 kN. Check that all three shaft intervals use their HCA material copies. At Z = −3.5 m the material should be `HCAintf_Sand above water table`. The original material applies again during unloading in Phase 21.

![PLAXIS model tree during Phase 11 showing active line loads and structural features.](../images/plaxis/model-11.png)

### Check the line load in package 2

Enter the total applied force in kN in the workbook. For the half-space model, the analysis builder distributes half this force along the semicircular rim at Z = +10 m.

Select **Phase 23** in **Staged construction**. Compare the X component of the PLAXIS line load with `qx_kN_per_m` in `DM2.phases.csv`.

| Phase | Applied load | Input (specified) load | PLAXIS line load (X direction) |
|---|---|---:|---:|
| 22 | Average | 10 kN | 4.1773 kN/m |
| 23 | Maximum (Peak) | 20 kN | 8.3546 kN/m |
| 24 | Minimum (Trough) | 0 kN | 0 kN/m |
| 25 | Average | 10 kN | 4.1773 kN/m |

## 7. Follow the two paths from Phase 6

The first irregular load cycle ends in Phase 6 at an average load of 5 kN. Expand both branches from Phase 6.

![Phase 6 ends the initial irregular cycle at the average load.](../images/plaxis/branch-6.png)

**Regular recording cycle.** Phases 7–10 take the load through the peak and trough and back to the average. The soil model records the strain path at each Gauss point. This branch must finish before Phase 11 starts.

**Mechanical state.** In the properties of **Phase 11**, check that **Start from phase** is **Phase 6**. Phases 6 and 10 both end at 5 kN. The parent phase determines which stresses and displacements carry forward.

![Phase 11 starts on the main branch at the same parent as the recording branch. Four recording entries appear above it.](../images/plaxis/branch-11.png)

The last step of Phase 11 sets the reference for accumulation in package 1. Phase 12 adds 100 cycles at the average load. Each subsequent increment has its own initialisation. Phase 20 adds the final 2,599 cycles.

![Package 1 from initialisation through the final increment of 2,599 cycles in Phase 20.](../images/plaxis/branch-20.png)

### Check the other packages

| Package | Initial irregular cycle | Regular recording cycle | First initialisation and its parent | Last accumulation phase | Return to zero |
|---:|---|---|---|---|---|
| 1 | 3–6 | 7–10 | 11 from 6 | 20 | 21 |
| 2 | 22–25 | 26–29 | 30 from 25 | 37 | 38 |
| 3 | 39–42 | 43–46 | 47 from 42 | 56 | 57 |
| 4 | 58–61 | 62–65 | 66 from 61 | 79 | None |

To check the operation assigned to a phase, compare the PLAXIS special option with `special_option` in the schedule. The hundreds digit of its absolute value identifies the HCA operation.

| DM2 examples | Meaning here |
|---|---|
| 200 and −201, then 300 | Record strain and finish the recording |
| 400 | Initialise the next increment and retain the cyclic history |
| 600 | Initialise the next package with a full cycle counter reset |
| −501 | Accumulate through one specified increment |

Initialisation takes no model time. With the specified frequency, Phase 12 spans 100 model days and Phase 20 spans 2,599 model days.

## 8. Calculate in PLAXIS

The saved project is ready to transfer if the calculation will run on another machine. On the calculation machine, check that the same soil model is available.

1. Save the inspected project. Follow the [M02-HCA manual](https://doi.org/10.5281/zenodo.24834299) for the working directory `C:\icmage\hca`. A fresh calculation requires an empty directory. First confirm that no other run uses it. Preserve previous records separately. The model creates the directory if needed.
2. Include every recording branch in the calculation selection. Selecting only the final phase and its parents can omit the strain recordings.
3. Choose **Calculate**. Each recording must finish before the corresponding initialisation. The model reads and removes the `.epsrec` files.
4. Review the soil model messages. A missing strain recording or warning −51 needs investigation. Check the working directory. Repeat the recording branch before rerunning its dependent phases.
5. Check that all phases through Phase 79 completed successfully. Save the project. In Output inspect the initial stresses and pore water pressures. Check that the soil reached equilibrium in Phase 1 before the pile was activated.
6. Close the project in Input and Output. Keep the companion directory and matching build records for extraction.

[Next · Extract the completed analysis](03-extract-results.md)
