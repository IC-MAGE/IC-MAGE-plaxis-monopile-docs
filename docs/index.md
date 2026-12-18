---
layout: default
title: Dunkirk DM2 tutorials
---
# A laterally loaded monopile at Dunkirk

The Dunkirk DM2 analysis covers 27,600 cycles in four successive packages of one-way lateral loading. The average load increases from 5 to 40 kN. The maximum load increases from 10 to 80 kN.

Start with the [Excel walkthrough](tutorials/01-excel-input.md) to reproduce the analysis. To examine the calculated response, go to [ground-level displacement and rotation](tutorials/04-visualise-results.md). The first figure covers the complete loading history. The second isolates accumulation within each cyclic load package.

The [worked example](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/tree/main/tutorials/Dunkirk%20DM2) includes the completed workbook, three notebooks and the extracted results. To run the notebooks you need access to the private IC-MAGE library. Follow the [Windows setup guide](getting-started.md).

| Tutorial | Task | Requirements |
|---|---|---|
| [1 · Specify the analysis in Excel](tutorials/01-excel-input.md) | Define the ground conditions, pile geometry and loading sequence | Desktop Excel and the blank master |
| [2 · Build the PLAXIS model](tutorials/02-build-analysis.md) | Check the inputs and inspect the model before calculation | Notebook 01. The build requires licensed PLAXIS 3D and the model DLL. |
| [3 · Extract the results](tutorials/03-extract-results.md) | Export the saved plate readings and verify the cycle counts | Notebook 02 and the calculated project with its data folder |
| [4 · Plot the response](tutorials/04-visualise-results.md) | Compare total and accumulated movements at ground level | Notebook 03 and the supplied results or your own export |

## Scope of the example

DM2 uses fully drained sand with IC-MAGE-M02-HCA v2.0. The reference calculation used PLAXIS 3D 2025.1. The analysis builder in library v0.8.0 supports fully drained or fully undrained conditions only.

The [Dunkirk paper](https://doi.org/10.1680/jgeot.24.01404) describes the field test and model calibration. The supplied calculation differs in the number of cycles in the final package and the frequency of strain recordings. [Tutorial 1](tutorials/01-excel-input.md) gives the settings used here.

[Tutorial releases](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases)
