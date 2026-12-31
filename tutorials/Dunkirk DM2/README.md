# Dunkirk DM2 worked example

[Four tutorials](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/) · [Windows setup](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/getting-started.html)

**Plot the supplied results.** Open [Notebook 03](03_visualise_results.ipynb) in this folder. The two figures show the total ground-level response and the movement accumulated within each cyclic load package. The notebooks require access to IC-MAGE library v0.10.2.

**Reproduce the analysis.** Copy the notebooks to a fresh working folder. Use desktop Excel to specify the inputs. DM2 uses fully drained sand in PLAXIS 3D 2025.1 with IC-MAGE-M02-HCA v2.0.

| File | How to use it |
|---|---|
| [Completed DM2.xlsx](01%20Inputs/DM2.xlsx) | Reference for [Tutorial 1](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/tutorials/01-excel-input.html). Keep [the schema](01%20Inputs/icmage_monopile.schema.json) beside the workbook. |
| [01_build_analysis.ipynb](01_build_analysis.ipynb) | Run in your own folder beside `01 Inputs`. Stop after the checks if PLAXIS is unavailable. Otherwise follow [Calculate in PLAXIS](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/tutorials/02-build-analysis.html#8-calculate-in-plaxis). |
| [02_extract_results.ipynb](02_extract_results.ipynb) | Close the calculated project. Run beside `02 PLAXIS` and `01 Inputs` on the machine used to calculate the PLAXIS analysis. See [Export the curve points](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/tutorials/03-extract-results.html#2-export-the-curve-points). |
| [03_visualise_results.ipynb](03_visualise_results.ipynb) | Run here or in your working folder. [Compare the final readings](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/tutorials/04-visualise-results.html#5-compare-the-final-readings). |
| [Reference export](03%20Results/DM2/) | Extracted with v0.10.1. Keep `response.csv`, `points.csv` and `checks.json` together. |

Keep `DM2.complete.json` and `DM2.phases.json` in `01 Inputs/checks` with each new build. Notebook 02 uses them to identify the cyclic loading sequence. The download includes the extracted curve points. The native PLAXIS project and model DLL are excluded.

## Reuse

The notebooks use [BSD-3-Clause](../../LICENSE). The guide text, original figures, DM2 workbook and example results use [CC BY 4.0](../../LICENSE-DOCUMENTATION). See [licences and attribution](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/licences.html) for exclusions and a suggested credit.
