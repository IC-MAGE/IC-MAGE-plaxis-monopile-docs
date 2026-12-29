---
layout: default
title: 1 · Specify the analysis in Excel
math: true
---
# 1 · Specify a high-cycle monopile analysis in Excel

[Windows setup](../getting-started.md) · [Completed workbook](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01%20Inputs/DM2.xlsx)

Use the 21 visible worksheets in `Master HCA.xlsx` to specify the Dunkirk DM2 analysis. This example uses library v0.10.1 and workbook layout 13.

## Pile geometry and loading

DM2 is a 0.762 m diameter steel pile with an embedded length of 4 m. A horizontal force acts in the positive X direction at the top of the pile, 10 m above ground level.

The pile undergoes four successive packages of one-way cyclic loading. The maximum loads are 10, 20, 40 and 80 kN. The minimum load is zero throughout. Each package starts from the stress state and pile displacement left by the preceding loading.

![Longitudinal sketch of DM2 with the positive X load, 10 m stickup, 4 m embedment, fill, sand and water table.](../images/excel/section.png)

*Elevations are relative to ground level. The sketch exaggerates the pile diameter and shows the upper part of the soil domain.*

Each cyclic load package starts at a different **average load**. PLAXIS computes an initial irregular load cycle to establish the response at the new load level. A separate regular recording cycle provides the strain path at each Gauss point. The high-cycle accumulation (HCA) model then predicts the strain accumulated over the specified number of cycles at the average load.

> **Drainage conditions.** DM2 uses IC-MAGE-M02-HCA under fully drained conditions. Leave hydromechanical coupling off for all four packages.

The [Dunkirk paper](https://doi.org/10.1680/jgeot.24.01404) describes the calibration. Figure 13 shows the finite-element model. Figure 16 compares the calculated response with the field measurements. The supplied calculation uses 11,100 cycles in package 4. The paper reports 11,110 and includes intermediate updates of the strain path. Here the model records the strain path once per package.

### Prepare the workbook

1. [Prepare a working folder](../getting-started.md#3-prepare-a-working-folder-for-a-new-analysis) and create the blank master and schema in `01 Inputs`.
2. Open the master in desktop Excel. Save a copy as `DM2.xlsx` beside `icmage_monopile.schema.json`.
3. Set Excel calculation to **Automatic**. Retain the formulas in calculated cells. Leave optional inputs blank where indicated. Entering zero can override a default.

The worksheet order follows the workbook. Two dropdowns require IDs from a later worksheet. The instructions indicate when to enter these IDs.

| Section | Worksheets | Model definition |
|---|---|---|
| [Ground and material](#ground) | 1–5 | Soil parameters, initial stresses and pore water pressures |
| [Pile and contact](#pile) | 6–11 | Shaft strength and stiffness for each loading stage |
| [Loading and readings](#loads) | 12–17 | Four cyclic packages and three returns to zero force |
| [Mesh and numerical settings](#mesh) | 18–21 | Local refinement and saved curve readings |

<a id="ground"></a>

## 1. Main

![Blank Main worksheet with the input range B4 to B10 outlined.](../images/excel/blank.png)

In worksheet **Main**, enter the values below. The pile centre is at X = Y = 0. The X–Z plane is a plane of symmetry for this loading direction. Select **Half space** and specify the total applied force for the pile.

| Cell | Enter or keep | Meaning |
|---|---|---|
| B3 | Leave blank | Use the workbook filename as the analysis name |
| B4, B5 | `High-cyclic`, `Half space` | Loading type and domain |
| B6, B7 | `0`, `-5.4` | Ground and groundwater elevations in m |
| B8, B9, B10 | `0.762`, `4`, `10` | Diameter D, embedded length L and stickup h in m |
| B11, B12 | Keep formulas | Lateral extents of 30D and 20D |
| B13, B14 | Keep `0.10.1` and `1.5` | Builder release and JSON format for this example |
| B15 | `2` | Global coarseness for this mesh |
| B16 | Optional | Note on the source of the load sequence |

To reproduce the worked example, copy the following note into cell **B16**. The term “start-up cycle” refers to the initial irregular load cycle.

> Appendix D.2. Whole-pile forces. One start-up cycle per package plus the listed jumps. Initial recording only. One model day per cycle.

![Completed Main worksheet showing a toe at −4 m and a structure top at +10 m.](../images/excel/main.png)

The calculated toe and top elevations in cells **B18** and **B19** are −4 m and +10 m. The lateral limits are X = ±22.86 m and Y = 0 to 15.24 m. For DM2 the base elevation in worksheet **Borehole**, cell **D7** overrides the suggestion in **Main**, cell **B20**.

## 2. Soil materials

In worksheet **Soil parameters**, enter `1` in cell **E1** and `2` in **F1**. These IDs populate the dropdown in worksheet **Soil materials**, column **K**.

Use three material definitions. The sand above and below the water table has the same constitutive parameters but different unit weights. Assign parameter set 2 to both sand materials.

![Soil materials with the three names, model, drainage condition, weights, void ratios and parameter links.](../images/excel/soil.png)

In worksheet **Soil materials**, apply the following settings to rows **3–5**.

| Column | Value for all three rows |
|---|---|
| C · Type | `User-defined` |
| D · DLL | `ic_mage_m02-hca_64.dll` |
| E · Model | `IC-MAGE-M02-HCA` |
| F · Drainage | `Drained` |

Under drained conditions the initial pore water pressure still affects the effective stress. Specify the pressure profile in worksheet **Borehole**.

| Row | A · ID | B · name | G · γ unsat. (kN/m³) | H · γ sat. (kN/m³) | I · e₀ | J · K₀ | K · set |
|---:|---:|---|---:|---:|---:|---:|---:|
| 3 | 1 | Fill | 17.1 | 17.1 | 0.54 | 0.4 | 1 |
| 4 | 2 | Sand above water table | 17.1 | 17.1 | 0.628 | 0.4 | 2 |
| 5 | 3 | Sand below water table | 19.9 | 19.9 | 0.628 | 0.4 | 2 |

K₀ is the initial ratio of horizontal to vertical effective stress. The limiting void ratios are 0.91 and 0.54. The initial void ratio of 0.628 corresponds to a relative density of about 76% for the sand. The fill starts at the dense limit.

### Set the default contact properties

**1. Check the permeability columns.** Leave **L3:N5** blank for the three drained materials. These cells hold the physical permeabilities in the X, Y and Z directions for coupled analyses.

![Blank permeability cells L3 to N5 between the parameter set ID and the default cohesion.](../images/excel/permeability.png)

**2. Set the contact properties.** Enter `0.1` kPa in **O3:O5** and `33.9` degrees in **P3:P5**. These are the default cohesion and friction angle for the zero-thickness interface. The soil itself has zero cohesion in parameter P14 on worksheet **Soil parameters**, cells **E19:F19**.

- Select **Initial Gmax** in **Q3:Q5**. The builder derives the low-cycle stiffness from the initial maximum shear modulus. Leave **R3:S5** blank.
- Keep the formulas in **T3:T5**. They initially show **Keep ordinary stiffness**. Set **U3:U5** to `TRUE`.

![Soil materials O to U showing the default strength, initial stiffness and HCA selection before entering the high-cycle properties.](../images/excel/strength-first.png)

## 3. Soil parameters

In worksheet **Soil parameters**, column **E** defines the fill and column **F** defines the Dunkirk sand. Column **B** lists the parameter numbers. Parameter P01 occupies row 6.

![Top of Soil parameters before adding the two sets, including the ID and model fields.](../images/excel/blank-sets.png)

1. Keep the set IDs in **E1:F1**. Enter `Fill` in **E2** and `Dunkirk sand` in **F2**. Select `IC-MAGE-M02-HCA` in **E3:F3**.
2. Leave **E6:F6** blank. P01 defaults to 0 for this explicit calibration. The IDs in row 1 identify the two workbook columns.
3. Copy the tab-separated values below. Select cell **E7** and use **Paste Special → Values**. The data should occupy **E7:F45** for P02–P40. If Excel fills only one column, split the text on tabs. Use the decimal separator for your region.

```text
0.54	0.628
100	100
94400	94400
0.515	0.515
0.18	0.18
9.25e-05	9.25e-05
0.765	0.765
0.104	0.104
0.91	0.91
0.135	0.135
0.179	0.179
33.9	33.9
0	0
2.34	2.34
3.91	3.91
0	0
0	0
1.52	1.52
0.168	0.168
0.91	0.91
0.222	0.222
1.49	1.49
0.000229	0.000229
0.167	0.167
33.9	33.9
26.8	26.8
91200	91200
0.32	0.32
2.17	2.17
1000	1000
0	0
50	50
0	0
25	25
0	0
1000	1000
0	0
0.001	0.001
22	22
```

4. Enter `4` in **E54:F54** for P49 OutputControl. Leave **E46:F53** and **E55:F55** blank.
5. Check the pasted range. P02 in **E7:F7** must agree with the initial void ratios in worksheet **Soil materials**, cells **I3:I5**. Both entries for P40 in **E45:F45** should be 22.

![Two completed mechanical parameter sets with separate initial void ratios.](../images/excel/sets.png)

![HCA coefficient rows, stiffness and numerical choices in the two parameter sets.](../images/excel/hca-slots.png)

### What the parameter groups control

Continue to [worksheet 4 · Borehole](#borehole-input) for the layer inputs. The equations below describe the DM2 calibration following pages 15–22 of the [IC-MAGE-M02-HCA v2.0 manual](https://doi.org/10.5281/zenodo.24834299), revision 2.0.2026-12-16.0001. Confinement is positive and expressed in kPa. Strain is dimensionless.

| Parameters | Role in the calculation |
|---|---|
| P02–P06 | Initial void ratio, reference pressure and very-small-strain response |
| P07–P09 | Degradation of shear stiffness within an explicit load cycle |
| P10–P18 | Critical state line, strength and dilation of the sand |
| P19–P27 | Size and direction of the accumulated strain increment |
| P28–P29 | Stress change associated with the high-cycle strain components |
| P30–P40 | Stiffness and strength limits, algorithm settings, amplitude limits and reversal mode |
| P41–P50 | Alternative stiffness options, initialisation, output and energy controls |

<a id="the-explicitly-modelled-cycle"></a>

### Initial and recording cycles

During the initial irregular cycle and the regular recording cycle, the maximum shear modulus at each Gauss point depends on void ratio e and mean effective stress p′. For DM2 the reference pressure is 100 kPa and the coefficient P04 is 94,400 kPa.

$$
G_{\max}=94\,400\,\frac{(2.17-e)^2}{1+e}
\left(\frac{p'}{100}\right)^{0.515}\quad\mathrm{kPa}
$$

For e = 0.628 and p′ = 100 kPa the maximum shear modulus is approximately **137,875 kPa**. The tangent shear modulus decreases as the deviatoric strain measure E* increases.

$$
\frac{G_{\mathrm{tan}}}{G_{\max}} =
0.104+\frac{1-0.104}{1+\left(E^*/(n\,0.0000925)\right)^{0.765}}
$$

P40 = 22 selects reversal detection with Masing scaling. At a load reversal the model resets the strain measure and uses n = 2 for the subsequent loading path.

The difference between the current and critical state void ratios affects dilation and mobilised strength. This allows the fill and sand to respond differently despite sharing the same coefficients.

<a id="high-cycle-average-strain-accumulation-with-n"></a>

### High cycle strain accumulation

The model calculates how the average strain changes with cycle number N.

The **load amplitude** in worksheet **Cyclic loads**, column **E** is a force in kN. The **strain amplitude** A is local to each Gauss point. The model records six strain components during the regular recording cycle. It derives A from the radii of the strain loop in successive strain directions.

For a constant recorded amplitude after a full reset, the amplitude factor and cyclic history are given by

$$
f_{\mathrm{ampl}}=\left(\frac{\min(A,0.001)}{0.0001}\right)^{1.52},
\qquad
g_{\mathrm{cyc}}(N)=f_{\mathrm{ampl}}\,0.000229\left[(1+N)^{0.167}-1\right]
$$

P38 = 0 selects a reference strain of 0.0001. P39 limits A to 0.001. Doubling A from 0.0001 to 0.0002 increases the amplitude factor from 1 to about 2.87. The exponent of 0.167 gives a decreasing rate of accumulation with N at a fixed soil state.

The cyclic history and three state factors determine the magnitude of the accumulated strain increment. The unit vector **m** gives its direction.

$$
\frac{\partial\boldsymbol{\varepsilon}_{\mathrm{acc}}}{\partial N}
=\mathbf m\,\frac{\partial g_{\mathrm{cyc}}}{\partial N}\,f_e\, f_p\, f_Y
$$

- **Void ratio.** The model limits 1 − 0.168(0.91 − e) to the range 0 to 1. For e = 0.628 this factor is about 0.953.
- **Mean stress.** The factor exp[−0.222(p′ₐᵥ / 100 − 1)] equals 1 at the reference confinement.
- **Stress ratio.** The factor increases with J / [p′ g(θ)]. J is the square root of the second deviatoric stress invariant. The current low-cycle strength limits J. The strength function g depends on the Lode angle θ. The magnitude calculation uses P23 = 1.49 and P26 = 33.9°.

**Accumulation direction.** Two points with the same strain amplitude can develop different proportions of volumetric and shear strain. The model determines the direction from a modified Cam Clay surface through the current stress point. For this calculation g uses **P27 = 26.8°**.

$$
P=\left[\frac{J}{p' g(\theta)}\right]^2-\left(\frac{p'_0}{p'}-1\right)=0
$$

The model selects p′₀ to satisfy P = 0. It normalises the stress gradient of P to obtain **m** and sets the derivative with respect to θ to zero in this step.

<a id="high-cycle-average-stress-strain-changes-coupling"></a>

### Coupling average stress and strain changes during accumulation

The pile and neighbouring soil constrain the total strain. The HCA stiffness matrix relates the effective stress change to the part of the total strain change remaining after plastic strain and accumulated strain are deducted.

$$
\frac{\partial\boldsymbol{\sigma}'}{\partial N} =
\mathbf D_{\mathrm{HCA}}
\left(\frac{\partial\boldsymbol{\varepsilon}_{\mathrm{tot}}}{\partial N}
-\frac{\partial\boldsymbol{\varepsilon}_{\mathrm{pl}}}{\partial N}
-\frac{\partial\boldsymbol{\varepsilon}_{\mathrm{acc}}}{\partial N}\right)
$$

P28 is the reference bulk modulus coefficient of 91,200 kPa. P29 sets Poisson’s ratio ν to 0.32. Before applying limits or phase scaling, the model uses

$$
K_{\mathrm{HCA}}=91\,200\,\frac{(1.63-e)^2}{1+e}
\left(\frac{p'}{100}\right)^{0.5},
\qquad
G_{\mathrm{HCA}}=\frac{3 K_{\mathrm{HCA}}(1-2\nu)}{2(1+\nu)}
$$

For e = 0.628 and p′ = 100 kPa the resulting moduli are **K ≈ 56,244 kPa** and **G ≈ 23,009 kPa**. The formula in worksheet **HCA interface properties**, column **C** uses the coefficient of 91,200 kPa.

This **mechanical coupling** relates stress and strain changes in the sand. Hydromechanical coupling governs the interaction between soil deformation and pore water flow. It is off for DM2.

### Numerical details

The HCA stiffness calculation caps e at P21 = 0.91. P31 limits the minimum shear modulus to 1,000 kPa. The model adjusts K consistently. P32–P35 bound the friction and dilation angles.

P36–P37 control the soil model algorithm. Worksheet **Numerical settings** controls the equilibrium iterations for the full model.

<a id="borehole-input"></a>

## 4. Borehole

The five layers represent three materials. The additional boundaries define the change in suction and the pile toe.

![Blank borehole showing the layer, pressure and shaft selection columns.](../images/excel/blank-borehole.png)

In worksheet **Borehole**, enter **A3:E7** using Z elevations in metres. The base of each layer must coincide with the top of the next. Only the last layer can use the suggested base elevation. For DM2 enter `-40` in **D7**.

| Row | A | B · layer | C · top (m) | D · base (m) | E · soil material |
|---:|---:|---|---:|---:|---|
| 3 | 1 | Top unsat layer | 0 | -2 | Fill |
| 4 | 2 | Linear suction 1 | -2 | -3 | Fill |
| 5 | 3 | Linear suction 2 | -3 | -4 | Sand above water table |
| 6 | 4 | Unsat to GWT | -4 | -5.4 | Sand above water table |
| 7 | 5 | Below GWT | -5.4 | -40 | Sand below water table |

Set **I3:I7** to `soil_tab` to use the strength specified in worksheet **Soil materials**. Complete columns **F:H** and **J** as shown below.

| Row | F · pressure | G · top (kPa) | H · base (kPa) | J · during HCA |
|---:|---|---:|---:|---|
| 3 | User-defined | 10 | 13.5 | Use HCA copy |
| 4 | Interpolate | blank | blank | Use HCA copy |
| 5 | Interpolate | blank | blank | Use HCA copy |
| 6 | User-defined | 13.5 | 0 | Keep original |
| 7 | Hydrostatic | 0 | blank | Keep original |

![The five layers with the pressure transitions and the three embedded HCA assignments.](../images/excel/borehole.png)

**Pore water pressure.** Positive entries above the water table represent suction in the PLAXIS sign convention. Interpolation between −2 and −4 m gives a constant suction of 13.5 kPa across the material boundary at −3 m. Suction reduces to zero at the water table at −5.4 m. The pressure below this level is hydrostatic.

**Shaft assignment.** Select **Use HCA copy** in **J3:J5** for the three layers in contact with the pile. The remaining layers lie below the toe.

## 5. Optional profiles with depth

![The empty curve definition table on the left and its point table on the right.](../images/excel/profiles.png)

Leave both tables in worksheet **Optional profiles with depth** empty. These tables link depth-dependent values to a curve ID. DM2 uses K₀ = 0.4 throughout and the pore water pressure profile specified in worksheet **Borehole**.

<a id="pile"></a>

## 6. Pile materials

In worksheet **Pile materials**, define one elastic plate material in cells **A3:G3** for both pile segments. Enter the 14 mm thickness in metres and the 200 GPa Young’s modulus in kPa.

| A · ID | B · name | C · type | D · weight (kN/m³) | E · thickness (m) | F · E (kPa) | G · ν |
|---:|---|---|---:|---:|---:|---:|
| 1 | monopile | Elastic | 0 | 0.014 | 200000000 | 0.3 |

![Elastic pile material with thickness in metres and Young’s modulus in kPa.](../images/excel/steel.png)

The pile is **wished in place** in Phase 2. Activating the plates in the existing soil omits the change in sand density due to pile driving. The zero unit weight excludes pile self-weight.

## 7. Pile geometry

![Blank segment list showing the calculated dimensions and editable mesh controls.](../images/excel/blank-segments.png)

In worksheet **Pile geometry**, enter segment IDs `1` and `2` in **A3:A4**. Select `monopile` in **F3:F4**. For DM2 the upper segment extends from the point of load application to ground level. The lower segment extends to the toe.

| Row | Expected top → base (m) | G · surface factor | H · embedded | I · structured rings |
|---:|---|---:|---|---|
| 3 | +10 → 0 | 0.05 | FALSE | FALSE |
| 4 | 0 → −4 | 0.03125 | TRUE | TRUE |

Retain the formulas in **B3:E4** and **J3:K4**. Enter the surface coarseness factors in **G3:G4** as shown. In **Target count** mode the builder calculates the effective factors and ring dimensions from the target in worksheet **Mesh refinement volumes**.

![Two segments with helper rings on the embedded part and the linked dimensions.](../images/excel/segments.png)

For a target of 30,000 elements the nominal vertical spacing is L/40 = **0.100 m**. The radial offset is 0.1D = **0.0762 m**. Omitting a ring close to a soil boundary avoids a very thin mesh layer. The pile toe remains at −4 m.

## 8. Interface settings

A zero-thickness interface allows slip between the steel and the soil. For DM2, specify contact along the outside shaft only. Enter the following values in worksheet **Interface settings**.

![Controls for the outside shaft, base treatment and water in open gaps.](../images/excel/interface.png)

| Cells | Choice | What this does for DM2 |
|---|---|---|
| B3 | Outside shaft | Places a zero-thickness interface along the exterior only |
| B4, B5 | No extension, 0 | Stops the contact at the toe |
| B6, B7 | Retain formula, leave manual value blank | The linked ring offset does not create an extension when B4 is No extension |
| B8, B9 | FALSE, blank | Applies no separate open-gap water override |
| B10 | Use borehole assignments | Keeps the source defined by layer |
| B11:B15 | Leave blank | These additional undrained strength controls are unused for the sand |

The horizontal surface spanning the pile interior at the toe carries no zero-thickness interface. The water pressure setting for an open gap is independent of the pore water pressure profile in worksheet **Borehole**.

![Switches for creating HCA materials and changing the shaft assignment in high-cycle phases.](../images/excel/switch.png)

Set cells **B16:B17** to `TRUE`. The first option creates the HCA materials. The second assigns them to the shaft intervals marked **Use HCA copy** in worksheet **Borehole**. Set **B18:B21** to `FALSE`.

## 9. Interface Su

![Layer-linked undrained strength table with no user-entered strengths.](../images/excel/su.png)

Leave worksheet **Interface Su**, cells **F3:G7** blank. The five intervals follow the borehole layering. For this sand profile the shaft strength comes from the cohesion and friction angle specified in worksheet **Soil materials**.

## 10. Optional interface materials

DM2 uses the zero-thickness interface properties defined in **Soil materials**. Leave this worksheet empty.

**1. Strength and stiffness.** Make no entries in columns A to J. Keep the formulas in F.

![The first ten columns of Optional interface materials identify a separate material and define its strength and reference stiffness.](../images/excel/custom.png)

**2. Remaining properties.** Leave columns K to O blank. They apply to the same optional material.

![The remaining five columns for the stiffness gradient, Poisson’s ratio and stiffness inputs.](../images/excel/custom-stiffness.png)

## 11. HCA interface properties

![The starting HCA property table with soil IDs and stiffness inputs.](../images/excel/blank-hca.png)

In worksheet **HCA interface properties**, define one row for each soil material. The soil model and its zero-thickness interface can have different stiffnesses. DM2 uses the HCA bulk modulus formulation for the shaft during high-cycle initialisation and accumulation.

| Column | Rows 3–5 | Meaning |
|---|---|---|
| A | 1, 2, 3 in order | Soil material ID from column A on Soil materials |
| B | Bulk modulus values | Define stiffness using K and ν |
| C | Keep formula | P28 reference bulk modulus coefficient in kPa |
| D | 0.5 | Exponent on the effective pressure ratio |
| E | 100 | Reference pressure in kPa |
| F | 0.32 | Poisson’s ratio corresponding to P29 |
| G | TRUE | Include the void ratio factor |
| H | 2 | Use (c − e)² / (1 + e) |
| I | 1.63 | Constant c for this function |

Cells **C3:C5** should each return 91,200 kPa. If a cell is blank, follow the soil material ID to worksheet **Soil materials**, column **K**. Check parameter P28 in the corresponding column of worksheet **Soil parameters**, row **33**.

![The three completed rows using the pressure and void ratio dependent bulk modulus.](../images/excel/hca.png)

Return to **Soil materials**. Check that [cells T3:T5](../images/excel/strength.png) now show **Bulk modulus values**.

**Example at Z = −3.5 m.** Worksheet **Borehole**, cell **E5** assigns *Sand above water table*. This is soil material 2 with an initial void ratio of 0.628.

The zero-thickness interface uses **Initial Gmax** during the regular recording cycle. During accumulation the builder assigns `HCAintf_Sand above water table`. Its stiffness depends on the initial void ratio and effective pressure. The friction angle remains 33.9°.

<a id="loads"></a>

## 12. Boundary conditions

![One horizontal line load at the calculated elevation of the structure top.](../images/excel/bc.png)

In worksheet **Boundary conditions**, enter ID `1` in cell **A3**. Keep the formula in **B3** linking the elevation to the top of the pile at +10 m. Set **C3** to `0` degrees for loading in +X. Select **Line load** in **D3**.

## 13. Monotonic loads

![The single zero-force target used between the cyclic packages.](../images/excel/mono.png)

In worksheet **Monotonic loads**, enter `1` in cell **A3** for the load ID and `1` in **B3** for the boundary condition. Select `kN` in **C3** and enter `0` in **D3**.

Each cyclic load package ends at its average load. The three intervening monotonic phases unload the pile to zero force. Any residual displacement carries forward to the next package.

## 14. Cyclic loads

First enter IDs `1` to `4` in **High-cycle acc settings A3:A6**. This populates the dropdown in **Cyclic loads I3:I6**.

<a id="specify-the-first-cyclic-load-package"></a>

### 1. Define the load and frequency

![Cyclic loads A to G before entering the loads. The outline covers the five inputs in A3 to E3.](../images/excel/blank-cyclic.png)

The first load ranges from 0 to 10 kN. Its average is 5 kN. Its amplitude is half the range, also 5 kN.

1. In **Cyclic loads**, enter `1` in **A3** for the load ID and `1` in **B3** for the boundary condition. Select **Pseudo-static** in **C3**.
2. Enter `5` in **D3** and **E3**. These are forces for the whole pile.
3. Keep the formula in **F3**. One cycle takes one PLAXIS model day. Excel displays the frequency as `1.157E-05` Hz.
4. Leave **G3** blank. The real frequency applies to hydromechanically coupled analyses.

Copy **B3:C3** to rows 4–6. Use the load IDs, averages and amplitudes shown below. Keep the formulas in F. Leave **G4:G6** blank.

![Four load packages with equal average loads and amplitudes of 5, 10, 20 and 40 kN. Excel calculates column F.](../images/excel/cyclic.png)

<a id="specify-the-remaining-packages"></a>

### 2. Set the cycle counts and check the limits

Once you enter the loads, Excel displays the limits in K and L. The period in M is one model day.

![After entering A to E, the inputs H to J remain blank. The calculated load limits and period are visible in K to M.](../images/excel/cycle-limits.png)

1. Enter `5099` in **H3**. The heading **Total cycles** refers to cycles assigned to accumulation. The initial irregular cycle brings the package total to 5,100. The recording cycle adds no cycles to the loading programme.
2. Select settings ID `1` in **I3**. Set **J3** to `FALSE` to turn off hydromechanical coupling. Copy **J3** down to row 6. Cells **G3:G6** turn grey. These cells remain editable, so check that all four are blank.
3. Complete H and I for the remaining packages. Keep the formulas in **K3:M6**. Check the load limits and the model period.

| Row | A · ID | D · Average (kN) | E · Amplitude (kN) | H · Accumulated cycles | I · Settings ID | K–L · Range (kN) |
|---:|---:|---:|---:|---:|---:|---|
| 3 | 1 | 5 | 5 | 5099 | 1 | 0–10 |
| 4 | 2 | 10 | 10 | 3299 | 2 | 0–20 |
| 5 | 3 | 20 | 20 | 8099 | 3 | 0–40 |
| 6 | 4 | 40 | 40 | 11099 | 4 | 0–80 |

![With coupling set to FALSE in J, the four blank frequency cells in G appear grey. Each PLAXIS period is 1.000 model day.](../images/excel/cyclic-controls.png)

**Model time.** During accumulation the model advances one day per cycle. The irregular and regular recording cycles each advance the clock on their own branch. The monotonic returns to zero take no model time. Only the accumulation phases advance the accumulated cycle count.

## 15. High-cycle acc settings

![Empty accumulation settings with an ID, counter reset and a field for direct increments.](../images/excel/blank-high.png)

Small initial increments ΔN resolve the higher rate of strain accumulation at low cycle numbers. Larger increments later in the package reduce the number of calculation phases.

In worksheet **High-cycle acc settings**, select **Direct** in cells **C3:C6**. Enter each list in column **D** as a single text value. If Excel interprets the commas as thousands separators, format **D3:D6** as Text before entering the lists.

| Row | A · ID | B · cycle counter reset | D · direct cycle increments | Sum |
|---:|---:|---|---|---:|
| 3 | 1 | None | `100,300,600,1500,2599` | 5,099 |
| 4 | 2 | Full | `50,250,800,2199` | 3,299 |
| 5 | 3 | Full | `20,180,800,2500,4599` | 8,099 |
| 6 | 4 | Full | `10,90,400,800,1200,2500,6099` | 11,099 |

- Select **None** in **B3** and **Full** in **B4:B6**. A full reset starts a new cyclic history while retaining the current soil stresses and pile displacement.
- Leave **E3:F6** blank. The direct lists specify each increment.
- Enter `999` in **G3:G6**. This exceeds the number of increments in each package and prevents intermediate updates of the strain path.
- Set **H3:H6** to `FALSE` to omit additional stiffness check cycles. Keep the formulas in **I3:K6**.

![The four increment lists in column D. Columns I to K show the first two increments and their sum.](../images/excel/high-cycle.png)

<a id="read-the-second-package-across-its-four-increments"></a>

### Check the four cycle increments in package 2

The initial irregular cycle finishes in Phase 25. The four increments in **High-cycle acc settings D4** must add up to the value in **Cyclic loads H4**. For package 2 this gives 3,299 accumulated cycles.

| Package 2 | Phase 31 | Phase 33 | Phase 35 | Phase 37 |
|---|---:|---:|---:|---:|
| Cycle increment ΔN | 50 | 250 | 800 | 2,199 |
| Accumulated cycles | 50 | 300 | 1,100 | 3,299 |
| Total cycles including the initial irregular cycle | 51 | 301 | 1,101 | 3,300 |

## 16. Analysis phases

![The empty sequence table with generated IDs in column A.](../images/excel/blank-phases.png)

In worksheet **Analysis phases**, complete cells **B3:C9**. The phase type in column **B** determines whether the load ID in **C** refers to **Cyclic loads** or **Monotonic loads**. Keep the sequence IDs in column **A**.

| Row | B · phase type | C · load ID | Meaning |
|---:|---|---:|---|
| 3 | Cyclic | 1 | Peak 10 kN |
| 4 | Monotonic | 1 | Return to zero |
| 5 | Cyclic | 2 | Peak 20 kN |
| 6 | Monotonic | 1 | Return to zero |
| 7 | Cyclic | 3 | Peak 40 kN |
| 8 | Monotonic | 1 | Return to zero |
| 9 | Cyclic | 4 | Peak 80 kN |

![Completed seven-row sequence alternating four cyclic loads and three returns to zero.](../images/excel/phases.png)

The analysis ends at the average load of 40 kN in package 4. Leave row **10** empty. The builder expands the seven entries into 80 PLAXIS phases including InitialPhase.

## 17. Curve points

In worksheet **Curve points**, complete cells **A3:D4** before building the model. PLAXIS stores the displacement history at these plate nodes during calculation.

| Row | A · ID | B · pile segment | C · angle spacing | D · depth spacing |
|---:|---:|---:|---:|---:|
| 3 | 1 | 1 | 180° | 1 m |
| 4 | 2 | 2 | 180° | 0.2 m |

![Curve point rows for the structure above ground and the embedded shaft.](../images/excel/points.png)

An angular spacing of 180° selects opposite sides of the pile in the plane of loading. The nodes on opposite sides at ground level provide the horizontal and vertical displacements needed to calculate translation and rotation. The embedded segment also has points at 0.2 m intervals.

<a id="mesh"></a>

## 18. Mesh settings

![Mesh settings with swept meshing off, an empty optional shaft ID and the calculated target below it.](../images/excel/mesh.png)

In worksheet **Mesh settings**, set cell **B3** to `FALSE` to disable swept meshing. Leave **B4** blank. In automatic mode the builder assigns cylinder 2 around the shaft. Cell **B5** links to the target specified in the next worksheet.

## 19. Mesh refinement volumes

![Automatic mesh control with target count selected.](../images/excel/target.png)

1. In worksheet **Mesh refinement volumes**, select **Target count** in cell **G3** and enter `30000` in **G4**. Leave **G5** blank. It applies to the alternative near-pile element size in metres.
2. Leave the manual volume table in columns **A:D** unchanged.
3. The calculated cylinders appear in **F8:I13**. The table below gives their dimensions before Excel display formatting.

| Cylinder | Diameter (m) | Base Z (m) | Reference factor |
|---:|---:|---:|---:|
| 1 | 0.762 | −4.000 | 0.075 |
| 2 | 0.9144 | −4.0762 | 0.050 |
| 3 | 2.286 | −4.381 | 0.075 |
| 4 | 3.810 | −5.0668 | 0.100 |
| 5 | 7.620 | −5.524 | 0.200 |
| 6 | 11.430 | −5.524 | 0.300 |

![The manual volume table remains empty when using automatic sizing.](../images/excel/volumes.png)

A smaller coarseness factor gives finer elements. Cylinder 2 extends one radial offset beyond the pile on each side. The outer cylinders extend 2D below the toe to Z = −5.524 m. The soil domain extends to −40 m.

Check the vertical spacing and radial offset in worksheet **Pile geometry**, cells **J4** and **K4**. The builder estimates the element count from the model geometry. The target band of ±20% corresponds to 24,000–36,000 soil elements for DM2.

## 20. Mesh refinement planes

![Empty refinement plane table.](../images/excel/planes.png)

Leave worksheet **Mesh refinement planes** empty. The refinement cylinders and shaft rings control the local mesh. Adding a plane close to a layer boundary can produce thin elements.

## 21. Numerical settings

Selecting **High-cyclic** in **Main B4** sets the default maximum load fraction in **Numerical settings B5** to `0.020`. Keep this formula. It limits each step to 2% of the phase load change where this control applies.

![Starting DM2 settings after selecting High-cyclic. B3 and B10 each show ten saved steps.](../images/excel/blank-numeric.png)

Change **B3** and **B10** from `10` to `1`. Keep the remaining defaults.

| Control | Load phases | Accumulation phases |
|---|---|---|
| Saved complete states per phase | B3 = 1 | B10 = 1 |
| Upper limit on calculation steps | B4 = 10000 | B11 = 10000 |
| Maximum load fraction per step | B5 = 0.020 | B12 = 0.05 |
| Lower target for equilibrium iterations | B6 = 5 | B13 = 5 |
| Upper target for equilibrium iterations | B7 = 15 | B14 = 15 |
| Maximum equilibrium iterations per step | B8 = 60 | B15 = 60 |
| Error tolerance | B9 = 0.01 | B16 = 0.01 |

![Completed numerical settings with one saved step for both phase groups and different maximum load fractions.](../images/excel/numeric.png)

PLAXIS saves one complete field state per phase and retains intermediate readings at the selected curve points. Some cyclic phases have their own load fraction limits.

## Before building the model

| Item | Expected DM2 input |
|---|---|
| Geometry | Ground 0 m. Top +10 m. Toe −4 m. Base −40 m. |
| Soil | Water table −5.4 m. Three drained materials share two parameter sets. |
| Shaft | Outside only. All three embedded intervals use the HCA copy. |
| Loading | Four packages and three returns to zero. Final average load 40 kN. |
| Cyclic loads | Real frequency blank in G3:G6. Coupling set to FALSE in J3:J6. |
| Counts | 27,596 accumulated cycles. Four initial irregular cycles bring the total to 27,600. |
| Results | A pair of plate points at ground level. One full state per phase. |

Save and close `DM2.xlsx`. Use the [completed workbook](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01%20Inputs/DM2.xlsx) for comparison.

[Next · Check the workbook and build the PLAXIS analysis](02-build-analysis.md)
