---
layout: default
title: 2 · Build and inspect the analysis
---
# 2 · Build and inspect the PLAXIS analysis

[Notebook 01](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01_build_analysis.ipynb)

Use Notebook 01 to check the [completed workbook](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01%20Inputs/DM2.xlsx) and build the DM2 analysis. The checks run without PLAXIS. The build requires a licensed PLAXIS 3D Input session and the IC-MAGE-M02-HCA v2.0 model.

[Set up the Python environment](../getting-started.md#2-create-the-python-environment) and [check the PLAXIS installation](../getting-started.md#check-the-plaxis-installation-for-a-new-build). The reference calculation used PLAXIS 3D 2025.1.

DM2 uses fully drained sand and a horizontal force at +10 m. Keep the load angle at 0° for the +X response in [Notebook 02](03-extract-results.md). All three materials use `ic_mage_m02-hca_64.dll`. Only analyses that use IC-MAGE-M06-HCA need its DLL.

## 1. Select the workbook

Save and close `01 Inputs/DM2.xlsx`. Start JupyterLab from the [working folder](../getting-started.md#3-prepare-a-working-folder-for-a-new-analysis). Replace the path if you chose a different location. Keep the quotation marks. The `/d` option lets you change drive.

**Anaconda Prompt (cmd.exe)**

```bat
conda activate plaxis_analysis_builder
cd /d "%USERPROFILE%\DM2 run"
python -m jupyterlab
```

In JupyterLab look for `01_build_analysis.ipynb` beside the `01 Inputs` folder. Open the notebook and select **Python 3 (ipykernel)** in the `plaxis_analysis_builder` environment.

The library looks for PLAXIS in `C:\Program Files\Seequent\PLAXIS 3D 2025` by default. If your installation is elsewhere, remove the `#` from both commented lines below. Replace the example path with the folder containing `Plaxis3DInput.exe` and `udsm`. The library reads `PLAXIS_3D_HOME` when it first loads. Restart the kernel if you already imported it.

Run **Select the workbook** with **Shift+Enter**.

```python
checked = None
from pathlib import Path
from getpass import getpass

# import os
# os.environ["PLAXIS_3D_HOME"] = r"D:\Program Files\Seequent\PLAXIS 3D 2025"

from icmage_monopile import __version__, hca_ui

print("Installed library", __version__)
if __version__ != "0.10.2":
    print("This tutorial uses 0.10.2. Check the kernel and Windows setup before continuing.")

workbook = Path("01 Inputs/DM2.xlsx")
```

The first cell compares your installation with [library v0.10.2](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile/tree/v0.10.2). If you see a version warning, [check the environment and kernel](../getting-started.md#2-create-the-python-environment) before continuing.

The workbook path is relative to the notebook. If Python cannot find the file, check for a duplicated extension such as `DM2.xlsx.xlsx`.

## 2. Check the inputs

Run **Check the inputs** before connecting to PLAXIS.

```python
checked = None
reviewed = workbook.read_bytes()
checked = hca_ui.check_json(workbook, review=True, readable_json_output=True)
```

The first two lines show the supported layouts and the versions in your workbook. For DM2 expect **HCA workbook 14** from the hidden cell **Main <span class="cell">D1</span>** and JSON format **1.5** in **B14**{: .cell}. **B13**{: .cell} identifies the template release. Library v0.10.2 also accepts layout 13.

If the layout or format is incompatible, [create a new master](../getting-started.md#3-prepare-a-working-folder-for-a-new-analysis) for the [matching edition](../getting-started.md#choose-a-starting-point). Transfer your inputs. Keep the new headings, formulas and version cells.

Read the line for each worksheet. **OK** means the workbook passed with no issue reported for that sheet. **No entries** marks an empty table. If the check stops, the remaining sheets show **Unconfirmed**. Open `01 Inputs/checks/DM2.check.log` for full messages. Look up each code in the [list of errors and warnings](errors-and-warnings.md). [Information 5](errors-and-warnings.md#information-5) lists the defaults and the parameter positions supplied by the model definitions.

Check for **80 phases including InitialPhase**. The table shows one row per loading entry. Match the type and load ID in all seven rows to [Analysis phases B3:C9](01-excel-input.md#16-analysis-phases). Check the generated phase numbers. Each cyclic row gives the force range, mean, amplitude, reset and cycle counts. Entries 2, 4 and 6 use **Monotonic loads <span class="cell">C3:D3</span>** to return to 0 kN.

Check the load ranges and cycle counts in the preview against **Cyclic loads <span class="cell">D3:E6</span>** and **H3:H6**{: .cell}. DM2 has 27,596 accumulated cycles. The four initial irregular cycles bring the total to 27,600. Recording adds no cycles.

### Compare the workbook with the preview

Use the summary in JupyterLab. You can check these inputs without opening the JSON.

| Quantity | DM2 input | Where to check in Excel |
|---|---|---|
| Ground level and groundwater head | Z = 0 m and −5.4 m | Worksheet **Main**, cells **B6:B7**{: .cell} |
| Pile geometry | Diameter 0.762 m, embedded length 4 m and stickup 10 m | Worksheet **Main**, cells **B8:B10**{: .cell} |
| Initial void ratio | 0.54 for the fill and 0.628 for the sand | Worksheet **Soil materials**, cells **I3:I5**{: .cell}. Column **K** links to P02 in **Soil parameters**, cells **E7:F7**{: .cell}. |
| Maximum load | `average_kN` + `amplitude_kN` gives 10, 20, 40 and 80 kN | Worksheet **Cyclic loads**, cells **D3:E6**{: .cell}. Column **E** takes the amplitude. |
| Maximum load fractions | Loading and monotonic unloading 0.02. Accumulation 0.05. | Worksheet **Numerical settings**, cells **B5**{: .cell} and **B12**{: .cell} |
| Base of the soil domain | Z = −40 m | Worksheet **Borehole**, cell **D7**{: .cell} |

| Package | Average (kN) | Amplitude (kN) | Range (kN) | Accumulated cycles | Including initial cycle |
|---|---:|---:|---:|---:|---:|
| 1 | 5 | 5 | 0–10 | 5,099 | 5,100 |
| 2 | 10 | 10 | 0–20 | 3,299 | 3,300 |
| 3 | 20 | 20 | 0–40 | 8,099 | 8,100 |
| 4 | 40 | 40 | 0–80 | 11,099 | 11,100 |

After a failed check, correct the errors in Excel. Save the workbook and rerun **Check the inputs**. A previous JSON file may still be on disk. Notebook 01 clears its previous success before each check. It also stops the build if the workbook has changed since the last successful check.

### Optional check of the JSON

A successful check writes `01 Inputs/checks/DM2.json`. This example also requests a copy in `01 Inputs/checks/readable`. It groups soil parameters five per line. Both files contain the same values. Omit `readable_json_output` to skip the copy. The builder reads the workbook again. Make corrections in Excel.

For example, package 2 in `loading.cyclic_packages` corresponds to row 4 of **Cyclic loads**.

| JSON field | Expected value | Excel |
|---|---|---|
| `frequency_Hz` | 1/86,400 Hz, or one cycle per model day | <span class="cell">F4</span> |
| `total_cycles` | 3299 accumulated cycles | <span class="cell">H4</span> |
| `high_cycle_steps` | 2 | <span class="cell">I4</span> |
| `hydromechanical_coupling` | `false` | <span class="cell">J4</span> |

Leave <span class="cell">G4</span> blank. The drained input omits `real_frequency_Hz`. Under `calculation`, check `max_load_fraction` in both groups. It is 0.02 for `load_phases` and 0.05 for `accumulation_phases`.

## 3. Connect to the open Input window

### Prepare Input

Save and close your existing project. Open one **PLAXIS 3D Input** window. If you can open the **Expert** menu without starting a project, go straight to [Start the scripting server](#start-the-scripting-server).

If the **Quick start** window is in the way, select **Start a new project**.

[![PLAXIS Quick start with Start a new project outlined.](../images/plaxis/quick-start.png)](../images/plaxis/quick-start.png)

In **Project properties** leave **Title** blank and select **OK**. Leave the project untitled and unsaved. Do not add materials, geometry or phases. The builder sets up the project.

[![Project properties with the blank Title field and OK button outlined.](../images/plaxis/empty-project.png)](../images/plaxis/empty-project.png)

A title or filename alone can prevent a build, even if the drawing area is empty.

### Start the scripting server

In Input select **Expert → Configure remote scripting server**.

[![Configure remote scripting server highlighted on the Expert menu.](../images/plaxis/expert-menu.png)](../images/plaxis/expert-menu.png)

1. Set the port to `10000`. Choose a private password.
2. Click **Start server**. Check that the [server status](https://bentleysystems.service-now.com/community?id=kb_article&sysparm_article=KB0108870) reads **Running** on that port.
3. Return to JupyterLab. Run **Build and save**. At the **PLAXIS Input password** prompt type the same password and press **Enter**.

| In PLAXIS Input | In Notebook 01 |
|---|---|
| Port `10000` | The line starting with `port=` uses `10000`. If you change the port, use the same number here. |
| Password | Type it at the hidden prompt. Leave it empty only if you have already set `PLX_PWD`. |
| Running | Leave Input open while the notebook builds the analysis. |

Keep the password out of code cells and screenshots.

```python
if checked is None or workbook.read_bytes() != reviewed:
    raise ValueError("Check the current workbook before building.")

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

### If the build stops

- **Input already contains work.** The message identifies the first reason, such as a title or existing materials. Save any work you need and close the project. Check the server is still running.
- [Error 25](errors-and-warnings.md#error-25). Check for `ic_mage_m02-hca_64.dll` in the `udsm` folder under the selected PLAXIS installation. [Set the installation folder](#1-select-the-workbook) before importing the library. Restart the kernel and rerun the first two code cells. A successful workbook check alone does not verify installed DLLs.
- **Missing scripting client.** If Python cannot find PLAXIS Remote Scripting, set `PLAXIS_SCRIPTING_DIR` to the trusted PLAXIS Python `site-packages` folder containing `plxscripting` and `encryption.py`. Keep `PLAXIS_3D_HOME` set to the PLAXIS installation folder. Restart the kernel and rerun the notebook.
- **Curve points.** Open `01 Inputs/checks/DM2.build.json` and find the failed step `add_curve_points`. Check the message for the affected pile segment.
  - **`get_equivalent(plate)` failed.** The lookup stopped before Output could confirm a match. Keep the original scripting error from the log.
  - **`get_equivalent(plate)` found no plates.** The lookup completed without a match. Check the segment geometry and plate activation in PLAXIS.
  - **`addcurvepoint` failed.** Compare the reported segment and coordinates with the **Curve points** worksheet.
  - **`update()` failed.** Output could not confirm the selections.

These operations precede the project save. If `saved` is `false`, stop before calculating. Keep the matching workbook, version details and build log for diagnosis.

## 4. Find the saved analysis

Keep `DM2.p3d` with its companion directory `DM2.p3dat`. The analysis builder saves the resolved inputs and the sequence of phases alongside the workbook checks.

```text
01 Inputs/checks/
  DM2.json
  readable/DM2.json
  DM2.check.log
  DM2.build.json
  DM2.complete.json
  DM2.phases.csv
  DM2.phases.json
  …
02 PLAXIS/
  DM2.p3d
  DM2.p3dat/
```

Open `DM2.phases.csv` read-only. Use the following columns to [check the recording and accumulation branches](#7-check-the-recording-and-accumulation-branches) in **Staged construction**.

| Column | Meaning |
|---|---|
| `n` | Phase number in Input |
| `parent` | Phase supplying the starting state |
| `branch` | Main loading history or separate recording branch |
| `dN` | Cycle increment ΔN in the accumulation phase |

![PLAXIS Input toolbar with Soil, Structures, Mesh, Flow conditions and Staged construction tabs.](../images/plaxis/toolbar.png)

## 5. Inspect the model

**Soil and groundwater.** Check the layer boundaries at Z = −2, −3, −4 and −5.4 m. The fill ends at −3 m. The water table is at −5.4 m. Compare the suction between −2 and −4 m with the 13.5 kPa specified in worksheet **Borehole**, cells **H3**{: .cell} and **G6**{: .cell}.

The fill and both sand materials should use drained IC-MAGE-M02-HCA with K₀ = 0.4. Compare their initial void ratios with P02 in the assigned parameter sets.

**Structures.** View the pile along Y. The 14 mm elastic plate extends from +10 to −4 m and has zero unit weight. The outside shaft zero-thickness interface ends at the toe. The surface across the pile interior at the toe has no zero-thickness interface.

**Mesh.** Look for thin elements where the mesh rings approach a layer boundary. The supplied calculation has **27,372 soil elements and 43,046 nodes**. The target range is 24,000–36,000 soil elements. Assessing mesh convergence requires a separate sensitivity study.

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

<a id="7-follow-the-two-paths-from-phase-6"></a>

## 7. Check the recording and accumulation branches

The first irregular load cycle ends in Phase 6 at an average load of 5 kN. Expand both branches from Phase 6.

![Phase 6 ends the initial irregular cycle at the average load.](../images/plaxis/branch-6.png)

**Regular recording cycle.** Phases 7–10 take the load through the peak and trough and back to the average. The soil model records the strain path at each Gauss point. This branch must finish before Phase 11 starts.

**Starting at the end of irregular loading.** Open the properties of **Phase 11**. Check that **Start from phase** is **Phase 6**. Phases 6 and 10 both end at 5 kN. The parent phase determines which stresses and displacements carry forward.

![Phase 11 starts on the main branch at the same parent as the recording branch. Four recording entries appear above it.](../images/plaxis/branch-11.png)

The last step of Phase 11 sets the reference for accumulation in package 1. Phase 12 adds 100 cycles at the average load. Each subsequent increment has its own initialisation. Phase 20 adds the final 2,599 cycles.

![Package 1 from initialisation through the final increment of 2,599 cycles in Phase 20.](../images/plaxis/branch-20.png)

<a id="check-the-other-packages"></a>

### Check all four cyclic load packages in phase sequence

| Package | Ramp and initial irregular cycle | Regular recording cycle | First initialisation and its parent | Last accumulation phase | Return to zero |
|---:|---|---|---|---|---|
| 1 | 3–6 | 7–10 | 11 from 6 | 20 | 21 |
| 2 | 22–25 | 26–29 | 30 from 25 | 37 | 38 |
| 3 | 39–42 | 43–46 | 47 from 42 | 56 | 57 |
| 4 | 58–61 | 62–65 | 66 from 61 | 79 | None |

To check the operation assigned to a phase, compare the PLAXIS special option with `special_option` in the schedule. The hundreds digit of its absolute value identifies the HCA operation.

| DM2 examples | Meaning here |
|---|---|
| −1 | Load from the average to the peak in Phases 4, 23, 40 and 59. Return to zero in Phases 21, 38 and 57. |
| 200 and −201, then 300 | Record strain and finish the recording |
| 400 | Initialise the next increment and retain the cyclic history |
| 600 | Initialise the next package with a full cycle counter reset |
| −501 | Accumulate through one specified increment |

The first ramp to the average load takes 0.25 model days. Initialisation and the returns to zero take no model time. Phase 12 spans 100 model days and Phase 20 spans 2,599 model days. Check the [maximum load fractions](01-excel-input.md#21-numerical-settings) in PLAXIS. The irregular cycle, recording load changes and monotonic returns to zero in Phases 21, 38 and 57 all use 0.02. The limit is 0.2 at the end of recording and during high-cycle initialisation. Accumulation uses 0.05.

## 8. Calculate in PLAXIS

Save the inspected model. To calculate on another machine, transfer `DM2.p3d`, the full `DM2.p3dat` folder and `01 Inputs/checks` together. Confirm that the same IC-MAGE-M02-HCA model is installed.

The [IC-MAGE-M02-HCA manual](https://doi.org/10.5281/zenodo.24834299) describes the strain records in `C:\icmage\hca`. Run only one IC-MAGE-HCA calculation at a time on each machine. These calculations share the same recording directory. Start a fresh calculation with an empty directory. Check that no other run is using it before moving any earlier records to a safe location.

### Complete recording before initialisation

Phases 7 and 11 both start from Phase 6. PLAXIS can calculate these branches concurrently. Phase 11 needs the strain history from Phases 7–10.

1. In **Staged construction**, select **InitialPhase** through **Phase 10**. Leave Phase 11 and later phases unselected. Choose **Calculate**.
2. Check that Phase 10 completed successfully. Leave the strain records in place.
3. Calculate **Phase 11** alone. Keep **Start from phase** set to **Phase 6**. This supplies the starting stress and displacement.
4. Check the recorded amplitude in Output as described below. Repeat the sequence for each remaining package.

| Package | Calculate through recording | Then calculate alone | Start from phase |
|---:|---|---:|---:|
| 1 | InitialPhase to 10 | 11 | 6 |
| 2 | 12–29 | 30 | 25 |
| 3 | 31–46 | 47 | 42 |
| 4 | 48–65 | 66 | 61 |

### Check the recorded strain amplitude

In PLAXIS Output select the last step of **Phase 11**. Display **HP55** for IC-MAGE-M02-HCA. This is the recorded strain amplitude. Inspect several stress points in the loaded sand close to the shaft. Repeat this check at the end of Phases 30, 47 and 66.

Investigate unexpected zero amplitudes before continuing. The cycle count can advance even if recording failed. If IC-MAGE-M02-HCA reports [Warning 51](errors-and-warnings.md#warning-51) (initialisation without recorded cycles), stop and preserve the reports. Check the recording directory and the order of calculation before starting a fresh run.

After checking Phase 66, calculate **Phases 67–79**. Confirm that all 80 phases succeeded. Inspect initial stresses and pore pressures in Output. Check equilibrium at the end of Phase 1. Save and close the project in Input and Output.

[Next · Extract the completed analysis](03-extract-results.md)
