---
layout: default
title: 3 · Extract the results
---
# 3 · Extract results from the completed analysis

[Notebook 02](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/02_extract_results.ipynb)

**Using the supplied results.** Go straight to [Plot results](04-visualise-results.md) or inspect the [three reference files](#files).

The DM2 extractor assumes loading in +X at one fixed elevation. Check the loading direction and the plate node pairs before using this notebook for another model.

**Using your calculated project.** Run Notebook 02 on the machine used to calculate the PLAXIS analysis. The notebook extracts the saved plate curve points so you can plot the results elsewhere without transferring the full project.

## 1. Locate the saved project

Once the calculation has finished, save the project and close it in PLAXIS Input and Output. Use a local copy of the project with the following folder structure.

```text
DM2 run/
  01 Inputs/checks/
    DM2.complete.json
    DM2.phases.json
  02 PLAXIS/
    DM2.p3d
    DM2.p3dat/
      data.db
      …
  02_extract_results.ipynb
```

Keep the full `.p3dat` directory beside the `.p3d` file. Use the two JSON records from the same build. They describe the load packages, recording branches and cycle increments.

In JupyterLab run **Locate the project** with the path to your saved project.

```python
from pathlib import Path
from icmage_monopile import results

project = Path("02 PLAXIS/DM2.p3d")
```

For a project outside the working folder, use an absolute path such as `Path("D:/runs/DM2.p3d")`.

## 2. Export the curve points

Run **Export the curve points**.

```python
checks_dir = Path("01 Inputs/checks")
folder = results.extract(project, checks_dir=checks_dir)
print(folder)
```

If the records have moved, change `checks_dir` to their new location. With this argument the reader stops if either record is missing or conflicts with the calculated project. Omitting `checks_dir` makes the reader infer the loading sequence from the project alone.

The default output is `03 Results/DM2`. To keep a second export, replace the extraction line with the following call.

```python
folder = results.extract(project, checks_dir=checks_dir, output="03 Results/Trial 2")
```

For this export, set the [results folder in Notebook 03](04-visualise-results.md#2-read-the-response-in-calculation-order) to `03 Results/Trial 2/DM2`.

<a id="files"></a>

<a id="the-three-files"></a>

### Output files

| Reference file | Contents |
|---|---|
| [checks.json](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/03%20Results/DM2/checks.json) | Project identity, completion status and warnings |
| [response.csv](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/03%20Results/DM2/response.csv) | Displacement, rotation, load and cycle count at each saved step |
| [points.csv](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/03%20Results/DM2/points.csv) | Individual plate node readings used to calculate the response |

The supplied export identifies `DM2.p3d` in `checks.json`. Check that `source` reads `PLAXIS project and original build records`. The calculation has 2,251 saved response rows and 24,761 plate readings.

### Find the start of accumulation in package 2

Open `response.csv` read-only and filter for Phases 30 and 31. At the new average load of 10 kN, the last step of Phase 30 sets the reference for accumulation in package 2. Both `phase_end` and `package_zero` are true on this row.

| Reading | Accumulated cycles in package 2 | From Phase 2 | During accumulation |
|---|---:|---:|---:|
| Phase 30 · step 6 | 0 | 1.0961 mm | 0.0000 mm |
| Phase 31 · step 1 | 0.1 | 1.1042 mm | 0.0081 mm |
| Phase 31 · step 24 | 50 | 1.5726 mm | 0.4765 mm |

The displacement columns are `ground_level_ux_m` and `package_ground_level_ux_m`, converted from metres to millimetres. A blank package value means the reference has yet to be established. Use `package_zero` to locate the reference in a new calculation because the number of steps can vary.

## 3. Verify completion

For a new extraction run **Check the export**. The supplied calculation reports **ok 80 of 80 phases**.

```python
analysis = results.read(folder)
checks = analysis.checks
print(checks["status"], checks["phases_completed"], "of", checks["phases_expected"], "phases")
for warning in checks["warnings"]:
    print(warning)

if checks["status"] != "ok" or checks["phases_completed"] != checks["phases_expected"] or checks["warnings"]:
    raise ValueError("Review checks.json before using these results.")
```

| If extraction stops | Check |
|---|---|
| Project in use | Wait for the solver and both PLAXIS windows to release the project. Leave database side files intact. |
| Missing build records | Point `checks_dir` to both original JSON files from this build. |
| Unexpected phase sequence | Compare the build records with the last phase that completed successfully. |
| Missing ground-level movement | Confirm that both plate nodes were selected before calculation. |

### Count the cycles at each package end

Run **Summarise the four packages**. The cell checks the final accumulation phase and cycle counts against the DM2 schedule. Grouping by `trace_sequence` keeps separate occurrences of a load ID distinct.

```python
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

counts = last[["phase", "N_package", "N_accumulated"]].astype(int)
counts.index = range(1, len(counts) + 1)
counts.index.name = "Package"
counts.insert(2, "Total in package", counts["N_package"] + 1)
counts["Total cycles"] = counts["N_accumulated"] + counts.index
counts = counts.rename(columns={
    "phase": "Last phase",
    "N_package": "Accumulated in package",
    "N_accumulated": 'Cycles counted as "accumulated" cycles',
})
counts
```

The last two columns count across packages. `N_package` counts accumulated cycles within the current package. `N_accumulated` carries this count forward across packages. The total includes one initial irregular cycle per package. The regular recording cycles and the monotonic returns to zero add no cycles.

| Package | Last phase | Accumulated in package | Total in package | Cycles counted as "accumulated" cycles | Total cycles |
|---|---:|---:|---:|---:|---:|
| 1 | 20 | 5,099 | 5,100 | 5,099 | 5,100 |
| 2 | 37 | 3,299 | 3,300 | 8,398 | 8,400 |
| 3 | 56 | 8,099 | 8,100 | 16,497 | 16,500 |
| 4 | 79 | 11,099 | 11,100 | 27,596 | 27,600 |

At the start of each package, the force rises from zero to the average over 0.25 model days. The four ramps add one model day. At the end of Phase 79 the clock reads 27,601 model days for 27,600 cycles. The model time has no physical meaning in this fully drained analysis. Plot the response against cycle count.

For plotting on another machine, copy the complete `03 Results/DM2` folder. Keep `03 Results` beside Notebook 03.

[Next · Plot ground-level movement](04-visualise-results.md)
