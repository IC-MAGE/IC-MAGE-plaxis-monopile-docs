# IC-MAGE PLAXIS monopile tutorials

Use the Dunkirk DM2 example to set up a high-cycle accumulation analysis in PLAXIS 3D. The four tutorials follow the pile from the definition of the soil profile to the ground-level response after 27,600 cycles.

**[Read the guide](docs/index.md)** · [Example files](tutorials/Dunkirk%20DM2/README.md) · [Tutorial releases](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases) · [Compatibility](compatibility.yml)

| Guide | What you can do |
|---|---|
| [1 · Excel](docs/tutorials/01-excel-input.md) | Specify the pile, ground conditions and four cyclic load packages |
| [2 · Build](docs/tutorials/02-build-analysis.md) | Check the workbook and inspect the generated PLAXIS analysis |
| [3 · Extract](docs/tutorials/03-extract-results.md) | Export plate readings and verify the cycle counts |
| [4 · Plot](docs/tutorials/04-visualise-results.md) | Plot total movement across the four packages and accumulated movement within each package |

The guides include the worked example and results. To run the notebooks you need access to the private IC-MAGE library. See [Windows setup](docs/getting-started.md). Notebook 03 runs on the supplied results without PLAXIS.

Use desktop Excel for the inputs. The model requires licensed PLAXIS 3D and IC-MAGE-M02-HCA. DM2 uses fully drained sand. The builder supports fully drained or fully undrained analyses only.

## Downloads

Extract `Dunkirk-DM2.zip` and open `guide/index.html`. The guide loads MathJax from a CDN to display the equations. Each release includes a SHA-256 checksum.

Before the first release, use **Code → Download ZIP** and open `tutorials/Dunkirk DM2` in the extracted copy.

## Licences

- [BSD-3-Clause](LICENSE) covers the notebooks, code examples and supporting code.
- [CC BY 4.0](LICENSE-DOCUMENTATION) covers the tutorial text, original figures, DM2 workbook and example results.

See [licences and attribution](docs/licences.md) for the scope and a suggested credit. The licences exclude the private library, its generated schema, model DLLs and third-party material.

## Maintaining the tutorials

Review the [publishing instructions](PUBLISHING.md) for branch checks, Pages deployment and versioned downloads. The tutorial and library have separate release tags.
