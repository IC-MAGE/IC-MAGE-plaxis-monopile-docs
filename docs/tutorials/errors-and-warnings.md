---
layout: default
title: List of errors and warnings
---
# List of errors and warnings

Use this list with the DM2 workbook and Notebook 01. For checker messages, open `01 Inputs/checks/DM2.check.log`. During calculation, read the PLAXIS reports. The log uses short codes. For example, `E51` means **Error 51** and `W34` means **Warning 34**. A worksheet address such as **Borehole <span class="cell">G3</span>** identifies a cell.

After correcting an input, save and close the workbook. [Read it again and repeat the check](02-build-analysis.md#1-select-the-workbook) before building.

## Errors

An error stops the check or build. Read the message to identify the affected row or material.

### Error 13 · Cohesion
{: #error-13 }

The drained cohesion would be negative at Z = 0 m. In [Optional interface materials](01-excel-input.md#10-optional-interface-materials), check the reference elevation, cohesion and gradient together. DM2 uses no entries on this sheet.

### Error 23 · Layer elevations
{: #error-23 }

Each layer must extend downwards. In [Borehole](01-excel-input.md#4-borehole), check that each top in **C** is above its base in **D**. The base must equal the next top. For example, **D3**{: .cell} must equal **C4**{: .cell}.

### Error 25 · Soil model
{: #error-25 }

The builder cannot find the selected model or its DLL. Check the model name in **Soil materials**. For DM2, look for `ic_mage_m02-hca_64.dll` in the `udsm` folder of the PLAXIS installation you are using. If you [change the installation path](02-build-analysis.md#1-select-the-workbook), restart the notebook kernel and rerun the first two cells.

### Error 30 · Missing reset row
{: #error-30 }

Find the package ID in **Cyclic loads A**. It needs a row with the same ID in [High-cycle acc settings A](01-excel-input.md#15-high-cycle-acc-settings). Set the counter reset in **B** on that row, even if the package uses another row for its increments.

### Error 31 · Cyclic load type
{: #error-31 }

The package points to a prescribed displacement. Match **Cyclic loads B** to the ID in [Boundary conditions A](01-excel-input.md#12-boundary-conditions). Select **Line load** in **D** for cyclic loading.

### Error 44 · Shaft strength
{: #error-44 }

Check the strength source and the assigned shaft layers. For DM2, select **Use borehole assignments** in [Interface settings B10](01-excel-input.md#8-interface-settings) and `soil_tab` in **Borehole <span class="cell">I3:I7</span>**. The automatic strength calculation requires eligible IC-MAGE-M06-HCA clay layers.

### Error 46 · Soil model parameters
{: #error-46 }

The parameter set or model settings are incompatible with the HCA model. If the message identifies the initial void ratio, check [Soil parameters](01-excel-input.md#3-soil-parameters). **E7**{: .cell} must match **Soil materials <span class="cell">I3</span>**. **F7**{: .cell} must match both **I4**{: .cell} and **I5**{: .cell}. For a reversal setting error in DM2, check that **E45**{: .cell} and **F45**{: .cell} both contain `22`.

### Error 49 · Coupling and frequency
{: #error-49 }

Check the analysis type, coupling, real frequency and directional permeabilities. For drained DM2, leave [Cyclic loads G3:G6](01-excel-input.md#14-cyclic-loads) blank and set **J3:J6**{: .cell} to `FALSE`. A real frequency of zero is invalid. Use the same coupling setting for all active packages. Coupled packages require a common positive frequency and positive physical permeabilities in the flow layers.

### Error 50 · Accumulation count
{: #error-50 }

Add every Direct increment in [High-cycle acc settings D](01-excel-input.md#15-high-cycle-acc-settings) on the row selected by **Cyclic loads I**. The sum must equal **Cyclic loads H**. Exclude the initial irregular cycle and the recording branch. For DM2 package 1, enter `5099` in **H3**{: .cell}.

### Error 51 · Pore pressure
{: #error-51 }

A required pressure is missing in [Borehole](01-excel-input.md#4-borehole). Enter both endpoints in **G** and **H** for **User-defined**. Enter the top pressure in **G** for **Hydrostatic**. A zero pressure needs an explicit `0`, as in **G7**{: .cell}.

### Error 52 · Loading direction
{: #error-52 }

The load or displacement acts outside the symmetry plane. In a half model, set the angle in [Boundary conditions C](01-excel-input.md#12-boundary-conditions) to 0° or 180°. DM2 uses 0° for loading in +X.

### Error 53 · Load units
{: #error-53 }

Check each boundary condition ID in [Monotonic loads B](01-excel-input.md#13-monotonic-loads). In **C**, select `kN` for **Line load** or `m` for **Line displacement**. Check the targets in **D** too. Changing the unit leaves the numbers unchanged.

## Warnings

A checker warning allows the check to continue. Confirm the affected inputs before building.

### Warning 16 · Different resets
{: #warning-16 }

The rows selected by **Cyclic loads A** and **I** specify different resets. The package ID in **A** determines the reset. The ID in **I** selects the increments. Compare the two rows in [High-cycle acc settings](01-excel-input.md#15-high-cycle-acc-settings). DM2 uses the same ID in both columns.

### Warning 24 · Unused frequency
{: #warning-24 }

Coupling is off, so the builder ignores the positive real frequency. For DM2, clear [Cyclic loads G3:G6](01-excel-input.md#14-cyclic-loads). Keep the formulas in **F**.

### Warning 34 · Missing separators
{: #warning-34 }

A single load target or cycle increment has at least 16 digits before the decimal point. Excel may have removed the commas. Check column **D** in [Monotonic loads](01-excel-input.md#13-monotonic-loads) or [High-cycle acc settings](01-excel-input.md#15-high-cycle-acc-settings). If you intended a list, format the cell as **Text** and re-enter the original values with commas. Check the phase count again.

## During calculation

### Warning 51 · Missing strain record
{: #warning-51 }

IC-MAGE-M02-HCA reports this warning if initialisation starts without recorded cycles. Stop and preserve the reports. Check the recording directory and [calculation order](02-build-analysis.md#complete-recording-before-initialisation) before restarting. [Error 51](#error-51) concerns borehole pressures.

## Information

### Information 5 · Defaults
{: #information-5 }

The checker lists the values it supplied automatically. In DM2 these include the analysis name, optional soil parameters and parameter positions from the model definitions. Check them in [the input summary and log](02-build-analysis.md#2-check-the-inputs).

[Return to the Excel checklist](01-excel-input.md#before-building-the-model) · [Check and build the analysis](02-build-analysis.md)
