---
layout: default
title: Dunkirk DM2 tutorials
---
# IC-MAGE-plaxis-monopile analysis builder tutorial: Dunkirk DM2 cyclic pile test

Dunkirk medium-diameter pile 2 (DM2) was tested as part of the Pile Soil Analysis (PISA) project. The pile was 0.762 m in diameter and embedded 4 m in sand. The test applied tens of thousands of lateral load cycles at a height of 10 m above ground level. [Byrne et al. (2020)](https://research.tudelft.nl/en/publications/cyclic-laterally-loaded-medium-scale-field-pile-testing-for-the-p/) describe the cyclic field tests in their ISFOG paper.

Use the IC-MAGE analysis builder to model a simplified version of this pile load test in PLAXIS 3D with the IC-MAGE-M02-HCA constitutive model. Extract the nodal displacements to calculate horizontal movement and rotation at ground level.

[Specify the analysis in Excel](tutorials/01-excel-input.md) or [plot the supplied results](tutorials/04-visualise-results.md) without running PLAXIS.

The [worked example](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/tree/main/tutorials/Dunkirk%20DM2) contains the completed workbook, three notebooks and the extracted results. All three notebooks require the `IC-MAGE-plaxis-monopile` library. The [Windows setup guide](getting-started.md#choose-a-starting-point) explains how to request beta access and install the library.

| Tutorial | Task | Requirements |
|---|---|---|
| [1 · Specify the analysis in Excel](tutorials/01-excel-input.md) | Define the soil profile, pile geometry and loading sequence | Desktop Excel and the blank master workbook |
| [2 · Build the PLAXIS model](tutorials/02-build-analysis.md) | Check the inputs and inspect the model before calculation | Notebook 01, licensed PLAXIS 3D and the model DLL |
| [3 · Extract the results](tutorials/03-extract-results.md) | Export the saved plate readings and verify the cycle counts | Notebook 02, the closed project with its data folder and the matching build records |
| [4 · Plot the response](tutorials/04-visualise-results.md) | Compare total and accumulated movements at ground level | Notebook 03 and the supplied results or your own export |

## Loading sequence

The tutorial uses four successive packages of one-way lateral loading. Each cycle starts at the average load. The force rises to the peak, falls to zero and returns to the average.

[![The irregular cycle and recorded regular cycle reach the same peak in each package. The four peaks are 10, 20, 40 and 80 kN. Accumulation takes place at the average force.](images/loading-sequence.png)](images/loading-sequence.png)

*Each package shows the initial irregular cycle and the first recorded regular cycle. The dashed line shows accumulation at the average force. The initial irregular cycle counts towards the total. Recording adds no physical cycles.*

| Package | Average load (kN) | Peak load (kN) | Cycles in package | Total cycles applied to pile |
|---|---:|---:|---:|---:|
| 1 | 5 | 10 | 5,100 | 5,100 |
| 2 | 10 | 20 | 3,300 | 8,400 |
| 3 | 20 | 40 | 8,100 | 16,500 |
| 4 | 40 | 80 | 11,100 | 27,600 |

<a id="scope-of-the-example"></a>

<a id="comparison-with-the-published-analysis"></a>

## Differences compared with analyses published previously

[Tantivangphaisal et al. (2025)](https://doi.org/10.1680/jgeot.24.01404) describe the field test and the soil model calibration. Figure 13 shows the finite-element model. Figure 16 compares the calculated response with the field measurements.

| Model detail | Published analysis | Tutorial |
|---|---|---|
| Soil elements | 30,243 | 27,372 |
| Strain recording | Initial recording and intermediate updates | Initial recording cycle only |
| Cycles in package 4 | 11,110 | 11,100 |

The tutorial uses library v0.10.2, PLAXIS 3D 2025.1 and IC-MAGE-M02-HCA v2.0. The sand is modelled as fully drained. The supplied results were extracted with v0.10.1.

[Tutorial releases](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases) · [Authors and funding](licences.md#authors-and-funding)
