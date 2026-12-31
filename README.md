# IC-MAGE-plaxis-monopile analysis builder tutorials

Walkthrough the Dunkirk DM2 example to set up a high-cycle accumulation analysis in PLAXIS 3D using the IC-MAGE-plaxis-monopile analysis builder. The four tutorials follow the pile from the definition of the soil profile to the ground-level response after 27,600 cycles.

[**Read the guide**](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/) · [Example files](tutorials/Dunkirk%20DM2/README.md) · [Tutorial releases](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases) · [Compatibility](compatibility.yml)

| Guide | What you can do |
|------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [1 · Excel](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/tutorials/01-excel-input.html) | Specify the pile, ground conditions and four cyclic load packages |
| [2 · Build](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/tutorials/02-build-analysis.html) | Check the workbook and inspect the generated PLAXIS analysis |
| [3 · Extract](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/tutorials/03-extract-results.html) | Export plate readings and verify the cycle counts |
| [4 · Plot](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/tutorials/04-visualise-results.html) | Plot total movement across the four packages and accumulated movement within each package |

The tutorials and example files are public. All three notebooks require the Python library. Contact [Pishun Tantivangphaisal](https://profiles.imperial.ac.uk/pishun.tantivangphaisal20) to request a beta invitation. See [Windows setup](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/getting-started.html). Notebook 03 runs on the supplied results without PLAXIS.

Use desktop Excel for the inputs. The example uses library v0.10.2, PLAXIS 3D 2025.1 and IC-MAGE-M02-HCA v2.0 with fully drained sand. The supplied results were extracted with v0.10.1.

## Downloads

Choose a [tutorial release](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases) and extract `Dunkirk-DM2.zip`. The included README links to the matching guide. The guide loads MathJax from a CDN to display the equations. Each release includes a SHA-256 checksum.

## Licences

- [BSD-3-Clause](LICENSE) covers the notebooks, code examples and supporting code.
- [CC BY 4.0](LICENSE-DOCUMENTATION) covers the tutorial text, original figures, DM2 workbook and example results.

See [licences and attribution](https://ic-mage.github.io/IC-MAGE-plaxis-monopile-docs/licences.html) for the scope and a suggested credit. The licences exclude the private library, its generated schema, model DLLs and third-party material.

## Maintaining the tutorials

[Regenerate the eleven figures](plots/README.md) or find the source screen for each tutorial screenshot.

Review the [publishing instructions](PUBLISHING.md) for branch checks, Pages deployment and versioned downloads. The tutorial and library have separate release tags.

## Authors

[Pishun Tantivangphaisal](https://profiles.imperial.ac.uk/pishun.tantivangphaisal20)

[Shengjie Ma](https://orcid.org/0009-0004-3653-5995)

[David Taborda](https://profiles.imperial.ac.uk/d.taborda)

## Funding

Imperial College London’s Skempton Scholarship supported Pishun Tantivangphaisal’s doctoral research and the initial development of the analysis builder. Imperial’s UKRI Impact Acceleration Account (EPSRC grant EP/X52556X/1) funded further development, testing, interface design and industry engagement.