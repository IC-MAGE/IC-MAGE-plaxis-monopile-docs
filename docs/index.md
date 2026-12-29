---
layout: default
title: Dunkirk DM2 tutorials
---
# IC-MAGE-plaxis-monopile analysis builder tutorial: Dunkirk DM2 cyclic pile test

Use the IC-MAGE analysis builder to set up a simplified analysis of the lateral cyclic load test on PISA JIP test pile DM2 carried out at Dunkirk. Run the analysis, and use the results extraction tools to compute displacements and rotations at ground level (mudline) from nodal displacements.


[Specify the analysis in Excel](tutorials/01-excel-input.md) or [plot the supplied results](tutorials/04-visualise-results.md) without running PLAXIS.

The [worked example](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/tree/main/tutorials/Dunkirk%20DM2) contains the completed workbook, three notebooks and the extracted results. All three notebooks require the `IC-MAGE-plaxis-monopile` library. The [Windows setup guide](getting-started.md#choose-a-starting-point) explains how to request beta access and install the library.

| Tutorial | Task | Requirements |
|---|---|---|
| [1 · Specify the analysis in Excel](tutorials/01-excel-input.md) | Define the soil profile, pile geometry and loading sequence | Desktop Excel and the blank master workbook |
| [2 · Build the PLAXIS model](tutorials/02-build-analysis.md) | Check the inputs and inspect the model before calculation | Notebook 01, licensed PLAXIS 3D and the model DLL |
| [3 · Extract the results](tutorials/03-extract-results.md) | Export the saved plate readings and verify the cycle counts | Notebook 02, the closed project with its data folder and the matching build records |
| [4 · Plot the response](tutorials/04-visualise-results.md) | Compare total and accumulated movements at ground level | Notebook 03 and the supplied results or your own export |

## Loading sequence

The test comprises four successive packages of one-way lateral loading. The minimum load is zero throughout. The counts below include the initial irregular cycle in each package.

| Package | Average load (kN) | Peak load (kN) | Cycles in package | Total cycles to date |
|---|---:|---:|---:|---:|
| 1 | 5 | 10 | 5,100 | 5,100 |
| 2 | 10 | 20 | 3,300 | 8,400 |
| 3 | 20 | 40 | 8,100 | 16,500 |
| 4 | 40 | 80 | 11,100 | 27,600 |

<a id="scope-of-the-example"></a>

## Comparison with the published analysis

The [Dunkirk paper](https://doi.org/10.1680/jgeot.24.01404) describes the field test and the soil model calibration. Figure 13 shows the finite-element model. Figure 16 compares the calculated response with the field measurements.

| Model detail | Published analysis | Tutorial |
|---|---|---|
| Soil elements | 30,243 | 27,372 |
| Strain recording | Initial recording and intermediate updates | Initial recording only |
| Cycles in package 4 | 11,110 | 11,100 |

The tutorial uses library v0.10.1, PLAXIS 3D 2025.1 and IC-MAGE-M02-HCA v2.0. The sand is fully drained.

[Tutorial releases](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases) · [Authors and funding](licences.md#authors-and-funding)
