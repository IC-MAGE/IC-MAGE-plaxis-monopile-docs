# Dunkirk DM2 figures

Rebuild the eleven illustrations in the [tutorial](../docs/index.md) from a checkout of this repository. The scripts run without PLAXIS, Excel or the analysis builder. They use the data in the [DM2 example](../tutorials/Dunkirk%20DM2/) and a [table of mesh coordinates](data/dm2_y0_faces.csv).

## Run the scripts

Use Python 3.12 in a clean environment. From the repository root run

```console
python -m pip install -r plots/requirements.txt
python plots/make_all.py --check
```

Open `dist/plots/` to review the results. Each run replaces the generated previews. The [website images](../docs/images/) and the tutorial ZIP stay unchanged. Omit `--check` to draw without comparing pixels. To regenerate one group, run its script directly. For example, `python plots/results.py` draws both response plots.

The check compares dimensions and RGBA values. PNG metadata can differ. The [tested packages](requirements.txt) use Matplotlib’s Agg backend and DejaVu Sans fonts. Font rendering can differ across platforms. Review any differences before copying a changed image to its matching path under `docs/images/`. Keep existing images when the pixels match.

## Figure sources

| Page | Figure | Script | Inputs |
|---|---|---|---|
| Home | [Loading sequence](../docs/images/loading-sequence.png) | [loading.py](loading.py) | Cyclic loads D3:E6 and H3:H6. Horizontal spacing is schematic. |
| Get started | [Reference and working folders](../docs/images/getting-started/folders.png) | [folders.py](folders.py) | Example filenames and [step 3](../docs/getting-started.md). |
| Excel input | [Section and initial pressure](../docs/images/excel/section.png) | [geometry.py](geometry.py) | Main B6:B10 and Borehole C3:H7. The sketch stops at Z = −8 m. |
| Excel input | [Structured mesh rings](../docs/images/excel/rings.png) | [geometry.py](geometry.py) | Pile geometry J4:K4. Equal scales show 0.100 m vertically and 0.0762 m radially. |
| Excel input | [Shaft contact](../docs/images/excel/zero-contact.png) | [interfaces.py](interfaces.py) | Interface settings B3. The drawing exaggerates the 14 mm steel thickness. |
| Excel input | [Shaft strength](../docs/images/excel/shaft-source.png) | [interfaces.py](interfaces.py) | Interface settings B10, Borehole I3:I7 and Soil materials O3:P5. Green shows the DM2 selection. |
| Excel input | [Cycle count](../docs/images/excel/cycle-count.png) | [loading.py](loading.py) | Package 1 phase ends. Phases 7 and 11 both start from Phase 6. |
| Excel input | [Phase sequence](../docs/images/excel/phase-sequence.png) | [loading.py](loading.py) | Phases 2–21 and High-cycle acc settings D3. |
| Build analysis | [Symmetry face and toe detail](../docs/images/plaxis/mesh.png) | [mesh.py](mesh.py) | Saved Phase 1 section at Y = 0 m and pile dimensions from Main. |
| Plot results | [Total movement](../docs/images/visualisation/total-cycles.png) | [results.py](results.py) | Main branch relative to the end of Phase 2. |
| Plot results | [Movement within each package](../docs/images/visualisation/packages.png) | [results.py](results.py) | Ground-level changes from Phases 11, 30, 47 and 66. |

### Workbook and results

The [completed workbook](../tutorials/Dunkirk%20DM2/01%20Inputs/DM2.xlsx) uses library v0.10.2 and layout 14. The scripts read the formula values saved by Excel. If you edit the workbook, recalculate and save it before drawing. The dimensions and labels are specific to DM2. The pressure plot uses a water unit weight of 10 kN/m³. At Z = −8 m the pressure is −26 kPa under the PLAXIS sign convention.

The [response table](../tutorials/Dunkirk%20DM2/03%20Results/DM2/response.csv) and [run checks](../tutorials/Dunkirk%20DM2/03%20Results/DM2/checks.json) come from the v0.10.1 calculation. See [compatibility](../compatibility.yml). Each package adds one physical irregular cycle. The recording branch adds none. The four packages give 27,596 accumulation cycles and 27,600 physical cycles.

Keep the result plots aligned with [Notebook 03](../tutorials/Dunkirk%20DM2/03_visualise_results.ipynb). Compare the ground-level displacement in mm and rotation in degrees. Retain the positive fractional cycles on the log axis. Circles identify package ends on the total plot and accumulation phase ends on the package plots.

### Mesh coordinates

The [CSV](data/dm2_y0_faces.csv) holds the three X–Z corner pairs of each triangle in metres. The source was the Phase 1 soil mesh of the DM2 reference calculation. For each ten-node tetrahedron, take its four corner nodes. Keep faces with all three corners within 10⁻⁸ m of Y = 0. Round each coordinate to eight decimal places. Keep the saved element order to reproduce the line joins.

The 2,083 triangles have 3,159 distinct edges. They cover 1,828.8 m² from X = −22.86 to +22.86 m and Z = 0 to −40 m. Both views use the same triangles. The orange lines show the embedded shaft. A change to the pile geometry or mesh requires a new export.

## Screenshot sources

The other 51 images are original screen captures. Use the states below to reproduce them. For blank worksheets use the v0.10.2 master. For intermediate steps work on a copy. Check for names, credentials and local paths before replacing a screenshot. See [licences and attribution](../docs/licences.md) for third-party content.

### Get started

| Screenshot | Source view |
|---|---|
| [credential-helper.png](../docs/images/getting-started/credential-helper.png) | Git Credential Manager selection. Show the manager option. |
| [browser-sign-in.png](../docs/images/getting-started/browser-sign-in.png) | GitHub sign-in dialog. Show the browser sign-in tab. |
| [organisation-access.png](../docs/images/getting-started/organisation-access.png) | Organisation access status. Retain only the reviewed example. |

### Excel input

| Screenshot | Source view |
|---|---|
| [blank.png](../docs/images/excel/blank.png) | §1 Main before entering geometry. Also displayed on Get started. |
| [main.png](../docs/images/excel/main.png) | §1 Main after entry. Show calculated elevations and navigation. |
| [soil.png](../docs/images/excel/soil.png) | §2 Soil materials. Three sand materials and two parameter set IDs. |
| [permeability.png](../docs/images/excel/permeability.png) | §2 Soil materials L:N. Blank for this drained example. |
| [strength-first.png](../docs/images/excel/strength-first.png) | §2 Soil materials O:U. State before entering HCA properties. |
| [blank-sets.png](../docs/images/excel/blank-sets.png) | §3 Soil parameters. Empty set headings. |
| [sets.png](../docs/images/excel/sets.png) | §3 Soil parameters. Two mechanical parameter sets. |
| [hca-slots.png](../docs/images/excel/hca-slots.png) | §3 Soil parameters. HCA inputs and numerical parameters. |
| [blank-borehole.png](../docs/images/excel/blank-borehole.png) | §4 Borehole. Empty input rows. |
| [borehole.png](../docs/images/excel/borehole.png) | §4 Borehole. Five layers with pressures and shaft assignments. |
| [profiles.png](../docs/images/excel/profiles.png) | §5 Optional profiles with depth. Two unused tables. |
| [steel.png](../docs/images/excel/steel.png) | §6 Pile materials. Elastic steel row. |
| [blank-segments.png](../docs/images/excel/blank-segments.png) | §7 Pile geometry. Empty segment table. |
| [segments.png](../docs/images/excel/segments.png) | §7 Pile geometry. Two segments and ring controls. |
| [interface.png](../docs/images/excel/interface.png) | §8 Interface settings. Shaft and base treatment, open gaps. |
| [switch.png](../docs/images/excel/switch.png) | §8 Interface settings. Creation and switching of HCA materials. |
| [su.png](../docs/images/excel/su.png) | §9 Interface Su. Linked layers with unused strength fields. |
| [custom.png](../docs/images/excel/custom.png) | §10 Optional interface materials A:I. Illustrative incomplete choices. |
| [custom-stiffness.png](../docs/images/excel/custom-stiffness.png) | §10 Optional interface materials J:O. Stiffness fields for the illustration. |
| [blank-hca.png](../docs/images/excel/blank-hca.png) | §11 HCA interface properties. Before entering stiffness values. |
| [hca.png](../docs/images/excel/hca.png) | §11 HCA interface properties. Three completed rows. |
| [strength.png](../docs/images/excel/strength.png) | §11 Return to Soil materials T3:T5. Linked from the text after the HCA entries. |
| [bc.png](../docs/images/excel/bc.png) | §12 Boundary conditions. One horizontal line load. |
| [mono.png](../docs/images/excel/mono.png) | §13 Monotonic loads. Zero-force target between packages. |
| [blank-cyclic.png](../docs/images/excel/blank-cyclic.png) | §14 Cyclic loads. Starting columns A:G. |
| [cyclic.png](../docs/images/excel/cyclic.png) | §14 Cyclic loads. Four packages and model frequency. |
| [cycle-limits.png](../docs/images/excel/cycle-limits.png) | §14 Cyclic loads. Load limits before linking the HCA settings. |
| [blank-high.png](../docs/images/excel/blank-high.png) | §15 High-cycle acc settings. Empty increment table. |
| [high-cycle.png](../docs/images/excel/high-cycle.png) | §15 High-cycle acc settings. Four direct increment lists. |
| [cyclic-controls.png](../docs/images/excel/cyclic-controls.png) | §15 Return to Cyclic loads H:M. Completed links, coupling and period. |
| [blank-phases.png](../docs/images/excel/blank-phases.png) | §16 Analysis phases. Starting row IDs. |
| [phases.png](../docs/images/excel/phases.png) | §16 Analysis phases. Seven load entries. |
| [points.png](../docs/images/excel/points.png) | §17 Curve points. Above-ground and embedded shaft levels. |
| [mesh.png](../docs/images/excel/mesh.png) | §18 Mesh settings worksheet. Show the target count. |
| [target.png](../docs/images/excel/target.png) | §19 Mesh refinement volumes. Target count and automatic cylinders. |
| [volumes.png](../docs/images/excel/volumes.png) | §19 Mesh refinement volumes. Unused manual table. |
| [planes.png](../docs/images/excel/planes.png) | §20 Mesh refinement planes. Unused plane table. |
| [blank-numeric.png](../docs/images/excel/blank-numeric.png) | §21 Numerical settings. High-cyclic selected, ten saved steps. |
| [numeric.png](../docs/images/excel/numeric.png) | §21 Numerical settings. DM2 overrides the saved step counts to one. |

### Build analysis

| Screenshot | Source view |
|---|---|
| [quick-start.png](../docs/images/plaxis/quick-start.png) | PLAXIS Input quick start. Start a new project. |
| [empty-project.png](../docs/images/plaxis/empty-project.png) | Project properties. Blank project title. |
| [expert-menu.png](../docs/images/plaxis/expert-menu.png) | Expert menu. Configure the scripting server. |
| [toolbar.png](../docs/images/plaxis/toolbar.png) | Input toolbar. Show the mode tabs. |
| [model-2.png](../docs/images/plaxis/model-2.png) | Model tree in Phase 2 after pile activation. |
| [model-11.png](../docs/images/plaxis/model-11.png) | Model tree in Phase 11 during initialisation. |
| [branch-6.png](../docs/images/plaxis/branch-6.png) | Phases explorer at the end of the first irregular cycle. |
| [branch-11.png](../docs/images/plaxis/branch-11.png) | Phases explorer at initialisation on the main branch. |
| [branch-20.png](../docs/images/plaxis/branch-20.png) | Phases explorer at the last accumulation phase of package 1. |
