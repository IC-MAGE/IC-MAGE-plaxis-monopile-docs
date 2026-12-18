# Dunkirk DM2 worked example

[Four tutorials](../../docs/index.md) · [Windows setup](../../docs/getting-started.md)

**Plot the supplied results.** Open `03_visualise_results.ipynb` in this folder. The two figures show the total ground-level response and the movement accumulated within each cyclic load package. The notebooks require access to IC-MAGE library v0.8.0.

**Reproduce the analysis.** Copy the notebooks to a new working folder. Use desktop Excel for the inputs. The build requires licensed PLAXIS 3D and IC-MAGE-M02-HCA. DM2 uses fully drained sand. The builder supports fully drained or fully undrained conditions only.

| File | How to use it |
|---|---|
| [Completed DM2.xlsx](01%20Inputs/DM2.xlsx) | Reference for [Tutorial 1](../../docs/tutorials/01-excel-input.md). Keep [the schema](01%20Inputs/icmage_monopile.schema.json) beside the workbook. |
| [01_build_analysis.ipynb](01_build_analysis.ipynb) | Run in your own folder beside `01 Inputs`. Stop after the checks if PLAXIS is unavailable. |
| [02_extract_results.ipynb](02_extract_results.ipynb) | Run beside `02 PLAXIS` on the calculation machine after saving and closing the project. |
| [03_visualise_results.ipynb](03_visualise_results.ipynb) | Run here to plot the supplied results, or in your run folder to plot your export. |
| [Reference export](03%20Results/DM2/) | Keep `response.csv`, `points.csv` and `checks.json` together. |

The reference export identifies the completed project as **009 Dunkirk DM2**. A build from `DM2.xlsx` takes the name **DM2**. The download includes the curve-point results. The native PLAXIS project and model DLL are excluded.

## Reuse

The notebooks use [BSD-3-Clause](../../LICENSE). The guide text, original figures, DM2 workbook and example results use [CC BY 4.0](../../LICENSE-DOCUMENTATION). See [licences and attribution](../../docs/licences.md) for exclusions and a suggested credit.
