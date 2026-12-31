---
layout: default
title: 1 · Specify the analysis in Excel
math: true
---
# 1 · Specify a high-cycle monopile analysis in Excel

[Windows setup](../getting-started.md) · [Completed workbook](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01%20Inputs/DM2.xlsx)

DM2 is Dunkirk medium-diameter pile 2. Use the 21 visible worksheets in `Master HCA.xlsx` to specify its lateral cyclic load test. This example uses library v0.10.2 and workbook layout 14.

## Pile geometry and loading

The steel pile has diameter **D = 0.762 m** and embedded length **L = 4 m**. The horizontal force acts in the positive X direction at the top of the pile. Its height above ground is **h = 10 m**.

The pile undergoes four successive packages of one-way cyclic loading. The maximum loads are 10, 20, 40 and 80 kN. The minimum load is zero throughout. Each package starts from the stress state and pile displacement left by the preceding loading.

[![DM2 drawn to scale with D = 0.762 m, L = 4 m and h = 10 m beside the initial pore water pressure profile. Suction reaches 13.5 kPa between −2 and −4 m. The water table is at −5.4 m.](../images/excel/section.png)](../images/excel/section.png)

*The pile section uses the same scale horizontally and vertically. The soil domain continues to −40 m. The [Borehole inputs](#4-borehole) define the pressure profile. PLAXIS takes tension as positive and compression as negative. Positive pore water pressure therefore indicates suction.*

Each cyclic load package starts at a different **average load**. PLAXIS computes an initial irregular load cycle to establish the response at the new load level. A separate regular recording cycle provides the strain path at each Gauss point. The high-cycle accumulation (HCA) model then predicts the strain accumulated over the specified number of cycles at the average load.

> **Drainage conditions.** DM2 uses IC-MAGE-M02-HCA under fully drained conditions. Leave hydromechanical coupling off for all four packages.

The [Dunkirk paper](https://doi.org/10.1680/jgeot.24.01404) describes the calibration. Figure 13 shows the finite-element model. Figure 16 compares the calculated response with the field measurements. The supplied calculation uses 11,100 cycles in package 4. The paper reports 11,110 and includes intermediate updates of the strain path. Here the model records the strain path once per package.

### Prepare the workbook

1. [Prepare a working folder](../getting-started.md#3-prepare-a-working-folder-for-a-new-analysis) and create the blank master and schema in `01 Inputs`.
2. Open the master in desktop Excel. Save a copy as `DM2.xlsx` beside `icmage_monopile.schema.json`.
3. In Excel choose **Formulas → Calculation Options → Automatic**. Keep the formulas shown in the guide. A typed zero can override a default.

Select a worksheet image to open it at full size. The worksheet order follows the workbook. Some lists depend on entries in later worksheets. Follow the instructions to create the IDs before selecting them.

| Section | Worksheets | Model definition |
|---|---|---|
| [Ground and material](#ground) | 1–5 | Soil parameters, initial stresses and pore water pressures |
| [Pile and contact](#pile) | 6–11 | Shaft strength and stiffness for each loading stage |
| [Loading and readings](#loads) | 12–17 | Four cyclic packages and three returns to zero force |
| [Mesh and numerical settings](#mesh) | 18–21 | Local refinement and saved curve readings |

<a id="ground"></a>

## 1. Main

[![Blank Main worksheet with the input range B4 to B10 outlined.](../images/excel/blank.png)](../images/excel/blank.png)

Use the colour key in **E1:E9**{: .cell}. On each active row complete the purple cells that apply. A blank green cell uses the stated default. A blank yellow cell omits an optional input. Grey marks a formula, a fixed value or an inactive input. Check orange highlights before running the Python check.

**Worksheet navigation.** The links in **A22:A41**{: .cell} follow sections 2–21 in order. Select the worksheet name to open it.

The pile centre is at X = Y = 0. The X–Z plane is a symmetry plane for this load. Choose **Half space**. Enter forces for the whole pile.

The soil domain extends to X = ±22.86 m and from Y = 0 to 15.24 m. The vertical faces restrain movement normal to each face. The base restrains all three translations. These mechanical restraints are separate from the water conditions.

| Cell | Enter or keep | Meaning |
|---|---|---|
| <span class="cell">B3</span> | Leave blank | Use the workbook filename as the analysis name |
| <span class="cell">B4</span>, <span class="cell">B5</span> | `High-cyclic`, `Half space` | Loading type and domain |
| <span class="cell">B6</span>, <span class="cell">B7</span> | `0`, `-5.4` | Ground elevation and groundwater head in m. Enter both values. A blank defaults to zero in either cell. |
| <span class="cell">B8</span>, <span class="cell">B9</span>, <span class="cell">B10</span> | `0.762`, `4`, `10` | Diameter D, embedded length L and stickup h in m. See the [section sketch](#pile-geometry-and-loading). |
| <span class="cell">B11</span>, <span class="cell">B12</span> | Keep formulas | Lateral extents of 30D and 20D |
| <span class="cell">B13</span>, <span class="cell">B14</span> | Keep `0.10.2` and `1.5` | Builder release and JSON format for this example |
| <span class="cell">B15</span> | `2` | Global coarseness for this mesh |
| <span class="cell">B16</span> | Optional | Note on the source of the load sequence |

Leave **B16**{: .cell} blank or use it to record the source of the loading sequence. The note in the completed workbook refers to Appendix D.2. It has no effect on the calculation.

[![Main shows a toe at −4 m and a structure top at +10 m. Worksheet navigation starts at row 21.](../images/excel/main.png)](../images/excel/main.png)

Excel calculates **B18:B20**{: .cell}. Leave the formulas in place. Check the pile toe at −4 m and the top at +10 m. **B20**{: .cell} suggests a soil domain base of about −13.5 m. You will set the actual base when you define the last soil layer.

## 2. Soil materials

**Create the parameter sets first.** Open **Soil parameters**. Type `1` in **E1**{: .cell} and `2` in **F1**{: .cell}. Return to **Soil materials**.

**Enter three materials.** The sand above and below the water table shares one calibration but has different unit weights. Define the two sand materials separately and assign set 2 to both. The hydraulic fill uses set 1. You will assign these three materials to five layers later.

[![Soil materials with the three names, model, drainage condition, weights, void ratios and parameter links.](../images/excel/soil.png)](../images/excel/soil.png)

Type the material IDs and names in **A3:B5**{: .cell}. Use the dropdowns in **C, D, E, F, K, Q** and **U**. Choose the following values in **C3:F5**{: .cell}.

| Column | Value for all three rows |
|---|---|
| C · Type | `User-defined` |
| D · DLL | `ic_mage_m02-hca_64.dll` |
| E · Model | `IC-MAGE-M02-HCA` |
| F · Drainage | `Drained` |

Enter the unit weights, initial void ratios and K₀ in **G:J**. In **K** select or type an existing parameter set ID. The material ID in **A** identifies the soil. The set ID in **K** links it to its calibration.

| Row | A · ID | B · name | G · γ unsat. (kN/m³) | H · γ sat. (kN/m³) | I · e₀ | J · K₀ | K · set |
|---:|---:|---|---:|---:|---:|---:|---:|
| 3 | 1 | Fill | 17.1 | 17.1 | 0.54 | 0.4 | 1 |
| 4 | 2 | Sand above water table | 17.1 | 17.1 | 0.628 | 0.4 | 2 |
| 5 | 3 | Sand below water table | 19.9 | 19.9 | 0.628 | 0.4 | 2 |

**If Excel rejects a value in K**, click **Cancel**. Check **Soil parameters <span class="cell">E1:F1</span>**. Until you create the set IDs there, the list is empty and Excel also rejects typed IDs. Check that [automatic calculation](../getting-started.md#1-install-anaconda-and-git) is on. Select **K3**{: .cell} and open the arrow beside the cell. You should see `1` and `2`. The arrow in the heading filters rows.

K₀ is the initial ratio of horizontal to vertical effective stress. The limiting void ratios are 0.91 and 0.54. The initial void ratio of 0.628 corresponds to a relative density of approximately 75% for the sand.

### Set the default contact properties

**1. Check the permeability columns.** Leave **L3:N5**{: .cell} blank for the three drained materials. These cells hold the physical permeabilities in the X, Y and Z directions for coupled analyses.

[![Blank permeability cells L3 to N5 between the parameter set ID and the default cohesion.](../images/excel/permeability.png)](../images/excel/permeability.png)

**2. Set the contact properties.** Enter `0.1` kPa in **O3:O5**{: .cell} and `33.9` degrees in **P3:P5**{: .cell}. The small cohesion intercept improves numerical stability at the zero-thickness interface. The default friction angle is the critical state angle of shearing resistance for Dunkirk sand.

The parameter numbers in the [IC-MAGE-M02-HCA v2.0 manual](https://doi.org/10.5281/zenodo.24834299) identify inputs to the constitutive model. Use revision 2.0.2026-12-16.0001. **P01** means parameter 1 on row 6 of **Soil parameters**. Each subsequent row holds the next parameter. **P14** sets the cohesion of the soil itself. Enter zero for P14 in **Soil parameters <span class="cell">E19:F19</span>** in the next step.

- Select **Initial Gmax** in **Q3:Q5**{: .cell}. The builder derives the low-cycle stiffness from the initial maximum shear modulus. Leave **R3:S5**{: .cell} blank.
- Set **U3:U5**{: .cell} to `TRUE`. Excel calculates **T3:T5**{: .cell}. Leave the formulas in place. **Keep ordinary stiffness** changes to **Bulk modulus values** when you complete section 11.

[![Soil materials O to U showing the default strength, initial stiffness and HCA selection before entering the high-cycle properties.](../images/excel/strength-first.png)](../images/excel/strength-first.png)

## 3. Soil parameters

Column **E** defines the fill. Column **F** defines the Dunkirk sand. The workbook reader matches the set ID in row 1 to **Soil materials K**. It also checks that the model in row 3 matches **Soil materials E**. The label in row 2 can differ from the material name.

[![Top of Soil parameters before adding the two sets, including the ID and model fields.](../images/excel/blank-sets.png)](../images/excel/blank-sets.png)

1. Keep the IDs you typed in **E1:F1**{: .cell}. Type `Fill` in **E2**{: .cell} and `Dunkirk sand` in **F2**{: .cell}. Choose `IC-MAGE-M02-HCA` from the dropdowns in **E3:F3**{: .cell}.
2. Leave **E6:F6**{: .cell} blank. Parameter 1 (**P01**, MaterialID) defaults to `0`. This tells IC-MAGE-M02-HCA to use your calibration. Selecting `1`, `2` or `3` from the row 6 dropdown would replace some values with a preset. The workbook set IDs in row 1 are independent of P01.
3. Copy the tab-separated values below. Select cell **E7**{: .cell} and use **Paste Special → Values**. The data should occupy **E7:F45**{: .cell} for P02–P40. If Excel fills only one column, split the text on tabs. Use the decimal separator for your region.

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

4. Enter `4` in **E54:F54**{: .cell} for P49 OutputControl. Leave **E46:F53**{: .cell} and **E55:F55**{: .cell} blank.
5. Check **P02**. PLAXIS reads the initial void ratio from **Soil materials I**. IC-MAGE-M02-HCA uses the same value in P02. Match **E7**{: .cell} to **I3**{: .cell} and **F7**{: .cell} to both **I4**{: .cell} and **I5**{: .cell}. Excel highlights a mismatch in column **I**. Neither entry takes precedence. Correct the discrepancy on both sheets before building. A mismatch gives [Error 46](errors-and-warnings.md#error-46).
6. Check that **E45**{: .cell} and **F45**{: .cell} both contain `22`. Parameter 40 (**P40**, RevMode) controls load reversals. The cyclic check requires `22` for IC-MAGE-M02-HCA. This setting detects reversals and applies Masing scaling with a factor of two.

[![Two completed mechanical parameter sets with separate initial void ratios.](../images/excel/sets.png)](../images/excel/sets.png)

[![HCA coefficient rows, stiffness and numerical choices in the two parameter sets.](../images/excel/hca-slots.png)](../images/excel/hca-slots.png)

### What the parameter groups control

The equations below explain the DM2 calibration. No further entries are needed on this worksheet. See pages 15–22 of the [IC-MAGE-M02-HCA manual](https://doi.org/10.5281/zenodo.24834299). In these equations p′ is the magnitude of the mean effective compressive stress in kPa. Strain is dimensionless.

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

During the initial irregular cycle and the regular recording cycle the maximum shear modulus at each Gauss point depends on the void ratio e and mean effective stress p′.

$$
G_{\max}=G_{\mathrm{ref}}\,\frac{(a_{G\max}-e)^2}{1+e}
\left(\frac{p'}{p_{\mathrm{ref}}}\right)^{m_G}
$$

**P03** sets the reference pressure p<sub>ref</sub>. **P04** is the reference very-small-strain shear modulus coefficient G<sub>ref</sub> in kPa. The worksheet labels it `VSS G_ref`. **P05** sets the pressure exponent m<sub>G</sub> and **P30** sets the void ratio constant a<sub>Gmax</sub>. For e = 0.628 and p′ = 100 kPa the DM2 calibration gives **G<sub>max</sub> ≈ 137,875 kPa**.

The tangent shear modulus decreases as the deviatoric strain measure E\* increases.

$$
\frac{G_{\mathrm{tan}}}{G_{\max}} =
RG_{\min}+\frac{1-RG_{\min}}{1+\left(\frac{E^*}{n\,a}\right)^b}
$$

**P07** sets the strain scale a. **P08** sets the exponent b. **P09** sets the lower limit RG<sub>min</sub> on the stiffness ratio. **P40** = 22 selects reversal detection with Masing scaling. At a load reversal the model resets the strain measure and uses n = 2 for the subsequent loading path.

The difference between the current and critical state void ratios affects dilation and mobilised strength. This allows the fill and sand to respond differently despite sharing the same coefficients.

<a id="high-cycle-average-strain-accumulation-with-n"></a>

### High cycle strain accumulation

The model calculates how the average strain changes with cycle number N.

The **load amplitude** in worksheet **Cyclic loads**, column **E** is a force in kN. The **strain amplitude** A is local to each Gauss point. The model records six strain components during the regular recording cycle. It derives A from the radii of the strain loop in successive strain directions.

For a constant recorded amplitude after a full counter reset, the amplitude factor and cyclic history are

$$
\begin{aligned}
f_{\mathrm{ampl}}&=\left(\frac{\min(A,\varepsilon_{\mathrm{limit}})}{\varepsilon_{\mathrm{ref}}}\right)^{C_{\mathrm{ampl}}},\\
g_{\mathrm{cyc}}(N)&=f_{\mathrm{ampl}}\,C_{N1}\left[(1+N)^{C_{N2}}-1\right].
\end{aligned}
$$

**P38** = 0 selects the default reference strain ε<sub>ref</sub> = 0.0001. Use this strain in the denominator. **P39** sets the amplitude limit ε<sub>limit</sub> = 0.001.

**P19** sets the exponent C<sub>ampl</sub>. For DM2, doubling A from 0.0001 to 0.0002 increases the amplitude factor from 1 to about 2.87. **P24** sets the scale C<sub>N1</sub> of the cyclic history. **P25** sets the exponent C<sub>N2</sub>. Its value of 0.167 gives a decreasing accumulation rate as N increases at a fixed soil state.

The cyclic history and three state factors determine the magnitude of the accumulated strain increment. The unit vector **m** gives its direction.

$$
\frac{\partial\boldsymbol{\varepsilon}_{\mathrm{acc}}}{\partial N}
=\mathbf m\,\frac{\partial g_{\mathrm{cyc}}}{\partial N}\,f_e\, f_p\, f_Y
$$

- **Void ratio.** The model limits 1 − C<sub>e</sub>(e<sub>ref</sub> − e) to the range 0 to 1. **P20** and **P21** supply C<sub>e</sub> and e<sub>ref</sub>. For e = 0.628 this factor is about 0.953.
- **Mean stress.** The factor exp[−C<sub>p</sub>(p′<sub>av</sub> / p<sub>ref</sub> − 1)] equals 1 at the reference confinement. **P22** supplies C<sub>p</sub>.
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

**P28** sets the HCA reference bulk modulus K<sub>ref,HCA</sub> = 91,200 kPa. **P29** sets Poisson’s ratio ν<sub>HCA</sub> = 0.32. The local bulk and shear moduli before stiffness limits and phase scaling are

$$
\begin{aligned}
K_{\mathrm{HCA}}&=K_{\mathrm{ref,HCA}}\,\frac{(c-e)^2}{1+e}
\left(\frac{p'}{p_{\mathrm{ref}}}\right)^{m_K},\\
G_{\mathrm{HCA}}&=\frac{3 K_{\mathrm{HCA}}(1-2\nu_{\mathrm{HCA}})}
{2(1+\nu_{\mathrm{HCA}})}.
\end{aligned}
$$

For this calibration the void ratio constant c is 1.63 and the pressure exponent m<sub>K</sub> is 0.5. At e = 0.628 and p′ = 100 kPa the local values are **K<sub>HCA</sub> ≈ 56,244 kPa** and **G<sub>HCA</sub> ≈ 23,009 kPa**. The formula in [HCA interface properties C](#11-hca-interface-properties) uses the reference value of 91,200 kPa.

This **mechanical coupling** relates stress and strain changes in the sand. Hydromechanical coupling governs the interaction between soil deformation and pore water flow. It is off for DM2.

### Numerical details

The HCA stiffness calculation caps e at P21 = 0.91. P31 limits the minimum shear modulus to 1,000 kPa. The model adjusts K<sub>HCA</sub> to maintain ν<sub>HCA</sub>. P32–P35 bound the friction and dilation angles.

P36–P37 control the soil model algorithm. Worksheet **Numerical settings** controls the equilibrium iterations for the full model.

<a id="borehole-input"></a>

## 4. Borehole

The five layers represent three materials. The additional boundaries define the change in suction and the pile toe.

> After inserting, deleting, reordering or changing layers, recheck all manually entered quantities for those layers. Include zero-thickness interface strengths where applicable.

[![Blank borehole showing the layer, pressure and shaft selection columns.](../images/excel/blank-borehole.png)](../images/excel/blank-borehole.png)

In **Borehole** enter the layer IDs, names and Z elevations in **A:D**. Select the material by name in **E**.

| Row | A | B · layer | C · top (m) | D · base (m) | E · soil material |
|---:|---:|---|---:|---:|---|
| 3 | 1 | Top unsat layer | 0 | -2 | Fill |
| 4 | 2 | Linear suction 1 | -2 | -3 | Fill |
| 5 | 3 | Linear suction 2 | -3 | -4 | Sand above water table |
| 6 | 4 | Unsat to GWT | -4 | -5.4 | Sand above water table |
| 7 | 5 | Below GWT | -5.4 | -40 | Sand below water table |

Enter all four intermediate base elevations in **D3:D6**{: .cell}. Excel does not fill these from the next layer. Each base must match the next top. Check **<span class="cell">D3</span> = <span class="cell">C4</span>**, **<span class="cell">D4</span> = <span class="cell">C5</span>**, **<span class="cell">D5</span> = <span class="cell">C6</span>** and **<span class="cell">D6</span> = <span class="cell">C7</span>**. Excel highlights discrepancies in **D**. The Python check reports [Error 23](errors-and-warnings.md#error-23) for a gap or overlap.

**Set the domain base.** Only the last layer can have a blank base. Leaving **D7**{: .cell} blank uses the suggestion of about −13.5 m in **Main <span class="cell">B20</span>**. For DM2 enter **−40 m in <span class="cell">D7</span>**. This sets the lower boundary without changing **B20**{: .cell}.

The 40 m domain depth follows [Taborda et al. (2020), Fig. 8](https://research-information.bris.ac.uk/ws/portalfiles/portal/352756351/jgeot.18.pisa.006.pdf#page=8). The mesh in [Tantivangphaisal et al. (2025), Fig. 13](https://research-information.bris.ac.uk/ws/portalfiles/portal/469452792/Tantivangphaisal_et_al._2025_G_otechnique.pdf#page=23) extends to 30 m depth.

Complete **F:H** and **J** as shown below. Select `soil_tab` in **I3:I7**{: .cell}.

| Row | F · pressure | G · top (kPa) | H · base (kPa) | J · during HCA |
|---:|---|---:|---:|---|
| 3 | User-defined | 10 | 13.5 | Use HCA copy |
| 4 | Interpolate | blank | blank | Use HCA copy |
| 5 | Interpolate | blank | blank | Use HCA copy |
| 6 | User-defined | 13.5 | 0 | Keep original |
| 7 | Hydrostatic | 0 | blank | Keep original |

[![The five layers with the pressure transitions and the three embedded HCA assignments.](../images/excel/borehole.png)](../images/excel/borehole.png)

**Pore water pressure.** Initial pressure affects effective stress even under drained conditions. The [pressure diagram](#pile-geometry-and-loading) uses positive values for suction. The values of 10 and 13.5 kPa follow [Taborda et al. (2020), Fig. 9](https://research-information.bris.ac.uk/ws/portalfiles/portal/352756351/jgeot.18.pisa.006.pdf#page=9). See also [Tantivangphaisal et al. (2025), §5.1](https://research-information.bris.ac.uk/ws/portalfiles/portal/469452792/Tantivangphaisal_et_al._2025_G_otechnique.pdf#page=22).

- **User-defined** requires both endpoints. Suction rises from 10 to 13.5 kPa over the first 2 m. From −4 m it falls to zero at the water table.
- **Interpolate** joins **H3**{: .cell} to **G6**{: .cell}. Both are 13.5 kPa. Leave **G4:H5**{: .cell} blank.
- **Hydrostatic** requires the pressure at the top of the layer. Enter `0` in **G7**{: .cell} because this layer starts at the water table. **Main <span class="cell">B7</span>** sets the groundwater head. It does not supply **G7**{: .cell}. Leave **H7**{: .cell} blank. Pressure increases in compression with depth.

A missing required pressure gives [Error 51](errors-and-warnings.md#error-51).

**Shaft assignment.** Column **I** selects the strength source. For DM2 use `soil_tab` to take cohesion and friction angle from **Soil materials**. The alternative `su_profile` uses a separate undrained shear strength profile.

Column **J** controls stiffness during high-cycle accumulation. **Use HCA copy** switches the zero-thickness interface to its high-cycle material. **Keep original** retains the existing material. Only rows 3–5 touch the embedded shaft. Rows 6–7 lie below the toe.

## 5. Optional profiles with depth

[![The empty curve definition table on the left and its point table on the right.](../images/excel/profiles.png)](../images/excel/profiles.png)

Leave both tables empty. DM2 uses K₀ = 0.4 throughout. Its pore water pressure profile belongs on **Borehole**.

For a different analysis these tables can supply initial conditions that vary with elevation.

1. **Define the curve on the left from row 4.** Give it a unique ID in **A**. Enter its file number in **B**. Choose **Stress initialisation** for K₀ and leave **D** blank. For overconsolidation ratio (OCR) or undrained shear strength (Su) select **Material initialisation** and choose the quantity code in **D**. Use **Z** in **F**.
2. **Enter the points on the right from row 3.** Put the elevation in **I** and the value in **J**. Repeat the curve ID from **A** in **K** for each point.
3. **Link the file to the soil model.** Match the file number in **B** to P47 for K₀ in IC-MAGE-M02-HCA. IC-MAGE-M06-HCA uses P41 for K₀ and P02 for OCR or Su. Set **E** to `TRUE` to write the file. `FALSE` retains the curve in Excel and JSON but skips the file. The checker flags a required file that would be missing.

<a id="pile"></a>

## 6. Pile materials

In worksheet **Pile materials**, define one elastic plate material in cells **A3:G3**{: .cell} for both pile segments. Enter the 14 mm thickness in metres and the 200 GPa Young’s modulus in kPa.

| A · ID | B · name | C · type | D · weight (kN/m³) | E · thickness (m) | F · E (kPa) | G · ν |
|---:|---|---|---:|---:|---:|---:|
| 1 | monopile | Elastic | 0 | 0.014 | 200000000 | 0.3 |

[![Elastic pile material with thickness in metres and Young’s modulus in kPa.](../images/excel/steel.png)](../images/excel/steel.png)

Phase 2 activates the pile in the existing soil. This **wished-in-place** idealisation follows the two [Dunkirk studies](#borehole-input). It omits changes in sand density due to driving. The example isolates the lateral response. Entering zero in **D3**{: .cell} avoids applying the pile’s own weight as a vertical load when the plates are activated. The elastic modulus and thickness still determine the plate stiffness.

## 7. Pile geometry

[![Blank segment list showing the calculated dimensions and editable mesh controls.](../images/excel/blank-segments.png)](../images/excel/blank-segments.png)

In worksheet **Pile geometry**, enter segment IDs `1` and `2` in **A3:A4**{: .cell}. Select `monopile` in **F3:F4**{: .cell}. For DM2 the upper segment extends from the point of load application to ground level. The lower segment extends to the toe.

| Row | Expected top → base (m) | G · surface factor | H · embedded | I · structured rings |
|---:|---|---:|---|---|
| 3 | +10 → 0 | 0.05 | FALSE | FALSE |
| 4 | 0 → −4 | 0.03125 | TRUE | TRUE |

Retain the formulas in **B3:E4**{: .cell} and **J3:K4**{: .cell}. Enter the surface coarseness factors in **G3:G4**{: .cell} as shown. In **Target count** mode the builder calculates the effective factors and ring dimensions from the target in worksheet **Mesh refinement volumes**.

[![Two segments with helper rings on the embedded part and the linked dimensions.](../images/excel/segments.png)](../images/excel/segments.png)

**Structured mesh rings.** At each selected elevation the builder draws two semicircles in the half-space model. One follows the pile surface. The other lies **K4**{: .cell} metres outside it. These lines guide the mesh near the shaft. They add no steel. The builder omits rings close to a layer boundary to avoid thin layers.

**Check the spacing after sections 18 and 19.** **J4**{: .cell} depends on **Mesh settings <span class="cell">B5</span>**. This cell reads the target count from **Mesh refinement volumes <span class="cell">G4</span>**. At 30,000 elements the nominal vertical spacing is L/40 = **0.100 m**. The radial offset **K4**{: .cell} is 0.1D = **0.0762 m**. The toe stays at −4 m.

[![Shaft detail to scale. The radial offset is 0.0762 m. Adjacent rings are 0.100 m apart vertically.](../images/excel/rings.png)](../images/excel/rings.png)

## 8. Interface settings

A zero-thickness interface allows slip between the pile and the soil. For DM2 select **Outside shaft** in **B3**{: .cell}. **Outside and inside shaft** would also allow the soil plug to slip against the inner face.

[![Plan sections. DM2 has a zero-thickness interface on the outer face. The alternative adds one on the inner face. The plate stiffness accounts for the steel thickness. The model has no solid steel region.](../images/excel/zero-contact.png)](../images/excel/zero-contact.png)

[![Controls for the outside shaft, base treatment and water in open gaps.](../images/excel/interface.png)](../images/excel/interface.png)

A green cell has a default. Read column **C** before leaving it blank. A yellow cell applies only if you use that option. For example, **B11**{: .cell} extends a strength profile below its last point. Leaving it blank ends the profile there.

| Cells | DM2 input | Effect |
|---|---|---|
| <span class="cell">B4</span>, <span class="cell">B5</span> | No extension, 0 | Contact stops at the pile toe. <span class="cell">B5</span> is inactive. |
| <span class="cell">B6</span>, <span class="cell">B7</span> | Keep the formula, leave <span class="cell">B7</span> blank | <span class="cell">B6</span> shows 0.0762 m. **No extension** makes this distance inactive. |
| <span class="cell">B8</span>, <span class="cell">B9</span> | FALSE, blank | No separate water pressure is applied in an open gap. Initial pore pressures still follow Borehole. |
| <span class="cell">B10</span> | Use borehole assignments | Each layer takes its strength source from Borehole I. A blank <span class="cell">B10</span> has the same effect. |
| <span class="cell">B11:B15</span> | Leave blank | DM2 uses no separate undrained strength profile. |

**When does <span class="cell">B6</span> apply?** <span class="cell">B4</span> must include a radial extension. If the lowest pile segment has structured rings, automatic sizing uses 0.1D. Manual sizing uses **Pile geometry K** for that segment or 0.1D if blank. Without rings on that segment, enter the radial extension in **B7**{: .cell}. The disc across the pile interior never carries a zero-thickness interface.

### Choose the shaft strength source

[![B10 selects borehole assignments or an automatic fit for eligible IC-MAGE-M06-HCA layers. The three layer choices are soil_tab, su_profile and a named material.](../images/excel/shaft-source.png)](../images/excel/shaft-source.png)

With **Use borehole assignments**, enter one of the following in [Borehole I](#4-borehole).

| Entry | Source of shaft strength |
|---|---|
| `soil_tab` · all five DM2 layers | Default cohesion and friction angle from [Soil materials O:P](#2-soil-materials). |
| `su_profile` | Undrained shear strength for IC-MAGE-M06-HCA clay. Use [Interface Su](#using-a-clay-strength-profile) or [Profile point](#independent-profile). Choose one table. |
| A material name | The named material in [Optional interface materials](#named-material). |

A blank **Borehole I** defaults to `soil_tab` for IC-MAGE-M02-HCA. For IC-MAGE-M06-HCA it uses `su_profile` if a profile is supplied and `soil_tab` otherwise.

The other **B10**{: .cell} option calculates strength from the initial stress state and Lode angle of eligible IC-MAGE-M06-HCA shaft layers. It overrides their layer requests. Selecting this option for the all-sand DM2 model gives [Error 44](errors-and-warnings.md#error-44).

### Set the high-cycle switches

[![Switches for creating HCA materials and changing the shaft assignment in high-cycle phases.](../images/excel/switch.png)](../images/excel/switch.png)

Set **B16:B17**{: .cell} to `TRUE`. **B16**{: .cell} creates the HCA material copies. **B17**{: .cell} assigns them to shaft intervals marked **Use HCA copy** in **Borehole J** during initialisation and accumulation. For DM2 this changes the [stiffness law](#11-hca-interface-properties). The cohesion and friction angle stay the same.

Set **B18:B21**{: .cell} to `FALSE`. In this sand model **B18**{: .cell} and **B20**{: .cell} would default to `TRUE`. These switches control material changes and flow at the toe. **B19**{: .cell} copies shaft strength to the toe. With **No extension** there is no toe contact to act on. Entering `FALSE` makes this choice explicit. **B21**{: .cell} concerns clay materials on a mixed shaft.

## 9. Interface Su

For DM2 leave **F3:G7**{: .cell} blank. Keep the formulas in **A3:E7**{: .cell} and **H3:I7**{: .cell}. All five layers use `soil_tab`.

<details markdown="1" class="reference">
<summary>Reference for IC-MAGE-M06-HCA clay · Specify the shaft strength by layer</summary>

This worksheet defines a piecewise linear profile of undrained shear strength along the shaft. Enter the **final** strength of the zero-thickness interface. For example, a soil strength of 50 kPa and an adhesion factor of 0.8 give 40 kPa. The builder applies no further adhesion factor.

[![Layer-linked undrained strength table with no user-entered strengths.](../images/excel/su.png)](../images/excel/su.png)

### Using a clay strength profile

1. Define the layers on **Borehole** first. **Interface Su A:E** follows the corresponding rows.
2. Select **Use borehole assignments** in **Interface settings <span class="cell">B10</span>** and `su_profile` in **Borehole I** for the relevant layers.
3. Enter non-negative strengths at the top and base in **F:G**. Cover each assigned shaft layer down to its base, even if the pile toe lies within it. Complete both cells on every row across the fitted interval. Leave both blank outside it.

> **Recheck F:G after editing Borehole.** The linked columns update automatically. Manually entered strengths stay in their original cells.

Column **H** gives the increase in strength per metre of depth. Elevation z is positive upwards. A positive gradient k means strength increases with depth.

$$
k=\frac{s_{u,\mathrm{base}}-s_{u,\mathrm{top}}}{z_{\mathrm{top}}-z_{\mathrm{base}}},\qquad
s_u(z)=s_{u,\mathrm{top}}+k(z_{\mathrm{top}}-z).
$$

Adjacent layers may have different strengths at their common boundary.

### Check the assigned strength

**Interface Su I** shows the request from **Borehole I**. This example assumes an eligible IC-MAGE-M06-HCA shaft layer with a valid profile. The last two columns compare the choices in **Interface settings <span class="cell">B10</span>**.

| Borehole I | Interface Su I | Use borehole assignments | Calculate from initial state |
|---|---|---|---|
| `soil_tab` | `soil_tab` | Soil material defaults | Calculated strength |
| `su_profile` | `su_profile` | Supplied profile | Calculated strength |
| Blank | Default | Supplied profile | Calculated strength |
| `Su_intf_1` | `Su_intf_1` | Named material | Calculated strength |

After building, check the assigned material and its strength in the completed input file (`.complete.json`) and in PLAXIS. A generated name alone cannot distinguish a fitted strength from a supplied one.

</details>

## 10. Optional interface materials

For DM2 leave the inputs blank and keep the formulas.

<details markdown="1" class="reference">
<summary>Reference for other analyses · Profile points and named materials</summary>

Choose **Profile point** in **B** to define a strength profile at independent elevations. For a named material select its type in **B** and assign its name in **Borehole I**. Keep **Use borehole assignments** in **Interface settings <span class="cell">B10</span>** to use these entries.

The two views below show how the colours change after you choose a type. These four rows illustrate the choices. Leave them empty for DM2.

Use the key in row 1. Complete the purple cells. Green cells have defaults. Yellow cells are optional. Grey cells are calculated or unused. Orange highlights entries to check.

[![Columns A to I after selecting each of the four types. Orange shows missing entries in this illustration.](../images/excel/custom.png)](../images/excel/custom.png)

| Type in B | Strength in E at elevation G | Friction angle H | Tension cut-off I |
|---|---|---|---|
| Profile point | Undrained shear strength | Blank | Blank |
| Tresca | Undrained shear strength | Blank | TRUE or FALSE |
| Mohr-Coulomb | Effective cohesion | Required | TRUE or FALSE |
| Mohr-Coulomb (Undrained A) | Equivalent cohesion c′ = Su | Blank or zero | TRUE |

### Independent profile

Leave **Interface Su F:G** empty. Use consecutive **Profile point** rows. Enter strengths in **E** and elevations in **G** from the top down. Retain the formula in **F**. If you previously typed a gradient there, use a fresh row or copy F from an unused row with **Paste Special → Formulas**. Leave **A**, **C:D** and **H:O** blank. Select `su_profile` in **Borehole I** for the relevant clay layers.

- **Interface settings <span class="cell">B11</span>** controls the gradient below the last point. Leave it blank to end the profile. Enter zero to hold the last strength constant.
- With **B13**{: .cell} blank or `FALSE`, place each internal profile point at a layer boundary. Setting it to `TRUE` allows the builder to split eligible layers at these points.

### Named material

Enter **A**, **B**, **D:G** and **I:L**. Follow the table for **H**. The reference soil in **D** supplies the saturated and unsaturated unit weights. Leave **C** blank to generate the name or enter the exact name. Tresca ID 1 gives `Su_intf_1`. Either Mohr–Coulomb type with ID 2 gives `MC_intf_2`. Enter that name in **Borehole I** to assign the material.

PLAXIS uses Mohr–Coulomb with Undrained C for **Tresca**. The plain **Mohr-Coulomb** option is drained. **Mohr-Coulomb (Undrained A)** uses zero friction and dilation angles.

For a named material replace the formula in **F** with the strength increase per metre of depth. Enter zero for constant strength. **G** is the reference elevation.

**Why can a positive cohesion fail the check?** The standard drained conversion refers cohesion to Z = 0 m. A cohesion of 20 kPa at −5 m increasing at 2 kPa/m gives 20 − 2 × 5 = 10 kPa at zero. At 5 kPa/m it gives −5 kPa. This triggers [Error 13](errors-and-warnings.md#error-13) even if cohesion is positive along the assigned interval.

[![Columns J to O for the reference modulus, its gradient, Poisson’s ratio and spring stiffnesses.](../images/excel/custom-stiffness.png)](../images/excel/custom-stiffness.png)

Enter Young’s modulus in **J**, its increase per metre of depth in **K** and Poisson’s ratio in **L**. Enter zero in K for constant stiffness. For drained Mohr–Coulomb enter the modulus at z = 0 m in **J**. The builder converts cohesion to this elevation. It sends **J** and **K** unchanged. Changing the strength reference in **G** does not move the modulus reference.

Leaving **M:O** blank uses Direct stiffness. Both springs default to 100,000 kN/m³. These spring stiffnesses are separate from Young’s modulus.

</details>

## 11. HCA interface properties

[![The starting HCA property table with soil IDs and stiffness inputs.](../images/excel/blank-hca.png)](../images/excel/blank-hca.png)

In worksheet **HCA interface properties**, define one row for each soil material. The soil model and its zero-thickness interface can have different stiffnesses. DM2 uses the HCA bulk modulus formulation for the shaft during high-cycle initialisation and accumulation.

| Column | Rows 3–5 | Meaning |
|---|---|---|
| A | 1, 2, 3 in order | Soil material ID from column A on Soil materials |
| B | Bulk modulus values | Calculate stiffness using K<sub>HCA</sub> and ν<sub>HCA</sub> |
| C | Keep formula | HCA reference bulk modulus K<sub>ref,HCA</sub> in kPa from P28 |
| D | 0.5 | Pressure exponent m<sub>K</sub> |
| E | 100 | Reference pressure p<sub>ref</sub> in kPa |
| F | 0.32 | Poisson’s ratio ν<sub>HCA</sub> corresponding to P29 |
| G | TRUE | Include the void ratio factor |
| H | 2 | Use (c − e)² / (1 + e) |
| I | 1.63 | Constant c for this function |

Check **C3:C5**{: .cell} for 91,200 kPa. The formula follows the material ID through **Soil materials K** to P28 on **Soil parameters** row **33**. **Enter 0.32 in <span class="cell">F3:F5</span>**. Compare it with P29 on row **34**. F has no automatic lookup. Recheck F after changing the soil parameter set.

With **G** set to TRUE, choose the void ratio function in **H**. Option 1 needs no constant. Only option 2 requires a numerical constant in **I**. In rows 3–14 Excel highlights a required constant if the cell is blank or contains text. For DM2 use **TRUE**, **2** and **1.63** in **G:I**.

[![Column C shows the HCA reference bulk modulus of 91,200 kPa for all three materials. Column F shows the HCA Poisson’s ratio of 0.32.](../images/excel/hca.png)](../images/excel/hca.png)

Return to **Soil materials**. Check that [cells T3:T5](../images/excel/strength.png) now show **Bulk modulus values**.

**Check the assignment at Z = −3.5 m.** **Borehole <span class="cell">E5</span>** selects *Sand above water table*. **I5**{: .cell} selects `soil_tab`. Follow this to **Soil materials** row **4**. Material 2 has an initial void ratio of 0.628. **O4:P4**{: .cell} give 0.1 kPa and 33.9°.

The zero-thickness interface uses **Initial Gmax** during recording. **Borehole <span class="cell">J5</span>** and **Interface settings <span class="cell">B16:B17</span>** switch the shaft to `HCAintf_Sand above water table` during accumulation. The [local bulk modulus K<sub>HCA</sub>](#coupling-average-stress-and-strain-changes-during-accumulation) now depends on void ratio and effective pressure. Both strength parameters stay the same.

<a id="loads"></a>

## 12. Boundary conditions

### Pile loading and prescribed displacements

This worksheet defines the elevation, direction and type of loading applied to the pile. Give each boundary condition a unique **BC ID**. Use the same ID in [Monotonic loads](#13-monotonic-loads) or [Cyclic loads](#14-cyclic-loads) to specify the magnitude.

[![One horizontal line load at the calculated elevation of the structure top.](../images/excel/bc.png)](../images/excel/bc.png)

For DM2 enter `1` in **A3**{: .cell}. Keep the formula in **B3**{: .cell} for the load application point at +10 m. Set **C3**{: .cell} to `0` degrees for +X. Select **Line load** in **D3**{: .cell}.

| Type | Input | Applicable loading |
|---|---|---|
| Line load | Total force on the whole pile in kN | Monotonic and cyclic |
| Line displacement | Uniform horizontal displacement in m | Monotonic only |

**Line load.** Enter the whole-pile force F even for half symmetry. The builder spreads it uniformly over the circumference at the loading elevation. For DM2 a 10 kN force gives [line intensity](02-build-analysis.md#check-the-line-load-in-package-2) q = F/(πD) = 10/(π × 0.762) = 4.177 kN/m. The semicircle in the half model carries 5 kN. Package 1 reaches this peak with an average load of 5 kN and an amplitude of 5 kN.

**Line displacement.** The builder resolves the prescribed movement into X and Y components using the angle in **C**. Both components are prescribed. Vertical movement remains free. The same displacement applies in a half model. A cyclic package requires **Line load**. Choosing a displacement BC for cyclic loading gives [Error 31](errors-and-warnings.md#error-31).

**Direction and symmetry.** In a half model, loads and displacements must lie in the X–Z symmetry plane. Use 0° or 180° for horizontal loading. A transverse component gives [Error 52](errors-and-warnings.md#error-52). A full model allows other horizontal directions. The [DM2 extraction procedure](03-extract-results.md) requires the half model, a fixed loading elevation and 0°.

Only one BC of each type can occupy a given elevation. Two line loads at +10 m are invalid even with different IDs and angles. For the [soil domain](#1-main), each vertical face restrains movement normal to it. The base restrains all three translations.

## 13. Monotonic loads

[![The single zero-force target used between the cyclic packages.](../images/excel/mono.png)](../images/excel/mono.png)

For DM2 enter load ID `1` in **A3**{: .cell} and BC ID `1` in **B3**{: .cell}. Select `kN` in **C3**{: .cell} and enter `0` in **D3**{: .cell}. This single target returns the pile to zero force between successive packages. Residual displacement carries into the next package.

**C** must match the boundary condition. Use `kN` for **Line load** and `m` for **Line displacement**. A mismatch stops the check with [Error 53](errors-and-warnings.md#error-53). Check both the unit and the values. Changing the unit does not convert the values.

### Specifying several monotonic phases

Column **D** contains total targets at the end of each phase. Each target generates one phase. For example, starting from zero force, `10,30,50,70` gives the following sequence.

| Loading step | Phase-end force (kN) | Change in force (kN) |
|---|---:|---:|
| 1 | 10 | +10 |
| 2 | 30 | +20 |
| 3 | 50 | +20 |
| 4 | 70 | +20 |

Format **D** as Text before entering a list. If [Warning 34](errors-and-warnings.md#warning-34) appears, check whether Excel removed the commas. For DM2 keep **D3**{: .cell} at `0`.

## 14. Cyclic loads

Leave **I3:I6**{: .cell} blank for now. Once you enter a load ID in A, its empty cell in I turns orange. Select the settings IDs at the end of [step 15](#15-high-cycle-acc-settings).

<a id="specify-the-first-cyclic-load-package"></a>

### 1. Define the load and frequency

[![Cyclic loads A to G before entering the loads. The outline covers the five inputs in A3 to E3.](../images/excel/blank-cyclic.png)](../images/excel/blank-cyclic.png)

Enter the amplitude in **E** as a non-negative half-range. The maximum load is the average plus the amplitude. The minimum is the average minus the amplitude.

- **One-way loading.** The force stays in one direction. DM2 has equal average load and amplitude. The minimum is zero in every package.
- **Two-way loading.** The force reverses when the amplitude exceeds the magnitude of the average load. With a zero average the positive and negative peaks have equal magnitude.

1. Enter `1` in **A3**{: .cell} for the load ID and `1` in **B3**{: .cell} for the boundary condition. Select **Pseudo-static** in **C3**{: .cell}.
2. Enter `5` in **D3**{: .cell} and **E3**{: .cell}. The force on the whole pile ranges from 0 to 10 kN.
3. Keep the formula in **F3**{: .cell}. The PLAXIS frequency is 1/86,400 Hz. Excel displays `1.157E-05`. One cycle takes one model day.
4. Leave **G3**{: .cell} blank. DM2 uses fully drained sand. The physical frequency of the test is unnecessary here.

Copy **B3:C3**{: .cell} to rows 4–6. Enter the remaining load IDs, average loads and amplitudes as shown below. Keep the formulas in F. Leave **G4:G6**{: .cell} blank.

[![Four load packages with equal average loads and amplitudes of 5, 10, 20 and 40 kN. Excel calculates column F.](../images/excel/cyclic.png)](../images/excel/cyclic.png)

<a id="specify-the-remaining-packages"></a>

### 2. Set the cycle counts and check the limits

The initial irregular cycle establishes the stress and displacement from which accumulation starts. In package 1 the load first rises to the average of 5 kN in Phase 3. This ramp takes 0.25 model days. One cycle then follows the path **5 → 10 → 0 → 5 kN**.

[![Package 1. The initial cycle ends at 5 kN in Phase 6. The dashed recording branch adds no cycles. The main branch represents 5,099 cycles at 5 kN.](../images/excel/cycle-count.png)](../images/excel/cycle-count.png)

PLAXIS records a regular cycle on a separate branch to obtain the strain path. The recording cycle adds no physical cycle to the loading history. The [phase diagram in step 16](#16-analysis-phases) shows how the initialisation phase uses the recording.

**Column H counts accumulation alone.** Package 1 has 5,100 physical cycles. Subtract the initial irregular cycle to give **5,099**. Each accumulation phase takes one model day per cycle. The returns to zero between packages take no model time.

[![After entering A to E, the settings IDs in I are blank and orange. The calculated load limits and period are visible in K to M.](../images/excel/cycle-limits.png)](../images/excel/cycle-limits.png)

1. Enter the accumulation counts in **H3:H6**{: .cell}. Leave **I3:I6**{: .cell} blank until step 15.
2. Set **J3:J6**{: .cell} to `FALSE` to turn off hydromechanical coupling. Check that **G3:G6**{: .cell} are grey and empty.
3. Keep the formulas in **K3:M6**{: .cell}. Check the load limits in K and L. The period in M should be one model day.

| Row | A · ID | D · Average (kN) | E · Amplitude (kN) | H · Accumulation cycles | K–L · Range (kN) | Physical cycles |
|---:|---:|---:|---:|---:|---|---:|
| 3 | 1 | 5 | 5 | 5099 | 0–10 | 5,100 |
| 4 | 2 | 10 | 10 | 3299 | 0–20 | 3,300 |
| 5 | 3 | 20 | 20 | 8099 | 0–40 | 8,100 |
| 6 | 4 | 40 | 40 | 11099 | 0–80 | 11,100 |

**Real frequency and coupling.** With coupling off, leave G blank. The checker ignores a positive value and reports [Warning 24](errors-and-warnings.md#warning-24). A zero or negative value gives [Error 49](errors-and-warnings.md#error-49). Coupling is experimental in this version. When enabled, all active packages must use the same positive real frequency in G. Keep the physical permeabilities in **Soil materials**. The builder scales the values passed to PLAXIS for the one-day model period.

## 15. High-cycle acc settings

Enter IDs `1` to `4` in **High-cycle acc settings <span class="cell">A3:A6</span>**. For DM2 these match the cyclic load IDs in [step 14](#14-cyclic-loads).

[![Blank settings table with columns for ID, counter reset and direct increments.](../images/excel/blank-high.png)](../images/excel/blank-high.png)

Each increment ΔN specifies how many cycles to add in one accumulation phase. Small increments at first capture the higher rate of strain accumulation. Larger increments later reduce the number of phases.

| Specification in C | Enter | Leave blank | How PLAXIS phases are assigned |
|---|---|---|---|
| **Direct** | D · list of increments | E and F | Each increment gives one accumulation phase. For example, `10,90,900` gives cumulative counts of 10, 100 and 1,000. |
| **Simple** | E · first increment and F · number of accumulation phases | D | The builder spaces cumulative counts approximately evenly on a logarithmic scale. The total comes from **Cyclic loads H**. |

For **Simple**, one phase applies the entire count. With several phases the builder converts intermediate counts to integers. The last step takes the remaining cycles. If two counts coincide, the check stops before building. For example, with 1,000 cycles, E = 1 and F = 15, the second increment is zero. Use fewer phases or increase the first increment.

### Enter the DM2 settings

1. Select **None** in **B3**{: .cell} and **Full** in **B4:B6**{: .cell}. A full reset starts a new cyclic history. The soil stresses and pile displacement carry forward.
2. Select **Direct** in **C3:C6**{: .cell}. Enter each list in D as a single text value. If Excel treats commas as thousands separators, format **D3:D6**{: .cell} as Text before entering the lists.
3. Leave **E3:F6**{: .cell} blank. Enter `999` in **G3:G6**{: .cell}. This exceeds the number of increments in every package and prevents intermediate updates of the strain path.
4. Set **H3:H6**{: .cell} to `FALSE` to omit additional stiffness check cycles. Keep the formulas in **I3:K6**{: .cell}. Column K shows the sum of the **first two increments only**.

| Row | A · ID | B · Cycle counter reset | D · Direct cycle increments | Sum of all increments |
|---:|---:|---|---|---:|
| 3 | 1 | None | `100,300,600,1500,2599` | 5,099 |
| 4 | 2 | Full | `50,250,800,2199` | 3,299 |
| 5 | 3 | Full | `20,180,800,2500,4599` | 8,099 |
| 6 | 4 | Full | `10,90,400,800,1200,2500,6099` | 11,099 |

[![The four increment lists in column D. Columns I to K show the first two increments and their sum.](../images/excel/high-cycle.png)](../images/excel/high-cycle.png)

<a id="read-the-second-package-across-its-four-increments"></a>

### Check the four cycle increments in package 2

The initial irregular cycle finishes in Phase 25. Read the four increments in **D4**{: .cell} from left to right.

| Package 2 | Phase 31 | Phase 33 | Phase 35 | Phase 37 |
|---|---:|---:|---:|---:|
| Cycle increment ΔN | 50 | 250 | 800 | 2,199 |
| Accumulated cycles | 50 | 300 | 1,100 | 3,299 |
| Physical cycles including the initial irregular cycle | 51 | 301 | 1,101 | 3,300 |

### Return to Cyclic loads

Select settings IDs `1`, `2`, `3` and `4` in **Cyclic loads <span class="cell">I3:I6</span>** respectively. If Excel rejects an ID, check that it exists in **High-cycle acc settings <span class="cell">A3:A6</span>**. The orange fill should clear.

[![The completed H to M columns show settings IDs 1 to 4 in I, coupling off in J and a period of one model day in M.](../images/excel/cyclic-controls.png)](../images/excel/cyclic-controls.png)

Check each accumulation count in H against the sum of **all** Direct increments in the linked row. For package 2 both values are 3,299. A mismatch stops checks and builds with [Error 50](errors-and-warnings.md#error-50). Verify the intended loading before changing H or the list in D. If an earlier workbook included the initial irregular cycle in H, subtract one from that count.

**Which ID controls the reset?** The package ID in A selects the row for the counter reset. The settings ID in I selects the increments, update interval and stiffness checks. A shared increment list still requires a reset row for each package ID. [Error 30](errors-and-warnings.md#error-30) means the package has no matching reset row. [Warning 16](errors-and-warnings.md#warning-16) appears when the two rows specify different resets.

## 16. Analysis phases

Each row in **Analysis phases** is one entry in the loading sequence. One entry can generate several PLAXIS phases.

[![The empty sequence table with generated IDs in column A.](../images/excel/blank-phases.png)](../images/excel/blank-phases.png)

Complete **B3:C9**{: .cell}. Keep the sequence IDs in A. Choose the phase type in B before selecting the load ID in C. The type tells Excel which load worksheet to use.

| Excel row | A · Sequence ID | B · Phase type | C · Load ID | PLAXIS phases | Count |
|---:|---:|---|---:|---|---:|
| — | — | Initial conditions, Nil and Build | — | InitialPhase–2 | 3 |
| 3 | 1 | Cyclic | 1 | 3–20 | 18 |
| 4 | 2 | Monotonic | 1 | 21 | 1 |
| 5 | 3 | Cyclic | 2 | 22–37 | 16 |
| 6 | 4 | Monotonic | 1 | 38 | 1 |
| 7 | 5 | Cyclic | 3 | 39–56 | 18 |
| 8 | 6 | Monotonic | 1 | 57 | 1 |
| 9 | 7 | Cyclic | 4 | 58–79 | 22 |
| | | **Total** | | | **80** |

[![Completed seven-row sequence alternating four cyclic loads and three returns to zero.](../images/excel/phases.png)](../images/excel/phases.png)

Each monotonic entry returns the load to zero in one phase. Leave row **10** empty. The analysis ends at the average load of 40 kN in package 4.

**After changing the phase type, select the load ID again.** A blank or unknown ID turns orange. Both load sheets contain ID 1. Changing **B4**{: .cell} to **Cyclic** while leaving **C4**{: .cell} at 1 repeats package 1. This is a valid entry but changes the total from 80 to 97 phases.

In the [Notebook 01 preview](02-build-analysis.md#2-check-the-inputs) check all seven entries. Compare each cyclic load range and count with [step 14](#14-cyclic-loads). Check the three returns to zero. For entry 2 check **Monotonic**, load ID **1**, Phase **21** and an end target of **0 kN**.

### How PLAXIS phases follow from the first two entries

For DM2 each package uses four initial loading phases and four recording phases. Each increment adds two phases. The first initialises the high-cycle state variables. The second applies the increment. Package 1 has five increments, giving **4 + 4 + 2 × 5 = 18 phases**. This count assumes no intermediate updates or extra stiffness checks.

[![InitialPhase and Phases 1–2 set up the model. Phases 3–6 reach the mean and complete the first cycle. Phases 7–10 record a regular cycle. Phase 11 starts from Phase 6 after recording. Phases 12, 14, 16, 18 and 20 add 100, 300, 600, 1,500 and 2,599 cycles respectively. Phase 21 unloads the pile.](../images/excel/phase-sequence.png)](../images/excel/phase-sequence.png)

The solid arrows show which phase supplies the starting stresses and displacements. The dashed arrow shows the recorded strain path. Phases 6 and 10 both end at 5 kN. **Phase 11 starts from Phase 6** and uses the strain path recorded in Phases 7–10. Complete Phase 10 before starting Phase 11.

| Phase | Operation | Branch | Force at each phase end (kN) | Accumulated cycles |
|---|---|---|---|---:|
| 2 | Activate pile | Main | 0 | 0 |
| 3 | Ramp to average | Main | 5 | 0 |
| 4–6 | Initial irregular cycle | Main | 10 → 0 → 5 | 0 |
| 7–9 | Regular recording cycle | Recording | 10 → 0 → 5 | 0 |
| 10 | Finish recording | Recording | 5 | 0 |
| 11 | Initialise accumulation | Main | 5 | 0 |
| 12 | Add 100 cycles | Main | 5 | 100 |
| 13–14 | Initialise and add 300 cycles | Main | 5 | 400 |
| 15–16 | Initialise and add 600 cycles | Main | 5 | 1,000 |
| 17–18 | Initialise and add 1,500 cycles | Main | 5 | 2,500 |
| 19–20 | Initialise and add 2,599 cycles | Main | 5 | 5,099 |
| 21 | Unload | Main | 0 | 5,099 |

Count the initial irregular cycle once. Phase 12 ends at **101 physical cycles** and Phase 20 ends at **5,100**. Unloading adds no cycles. [Check both branches for all four packages](02-build-analysis.md#7-check-the-recording-and-accumulation-branches) before [calculating in order](02-build-analysis.md#complete-recording-before-initialisation).

## 17. Curve points

In worksheet **Curve points**, complete cells **A3:D4**{: .cell} before building the model. PLAXIS stores the displacement history at these plate nodes during calculation.

| Row | A · ID | B · pile segment | C · angle spacing | D · depth spacing |
|---:|---:|---:|---:|---:|
| 3 | 1 | 1 | 180° | 1 m |
| 4 | 2 | 2 | 180° | 0.2 m |

[![Curve point rows for the structure above ground and the embedded shaft.](../images/excel/points.png)](../images/excel/points.png)

An angular spacing of 180° selects opposite sides of the pile in the plane of loading. The nodes on opposite sides at ground level provide the horizontal and vertical displacements needed to calculate translation and rotation. The embedded segment also has points at 0.2 m intervals.

<a id="mesh"></a>

## 18. Mesh settings

[![Mesh settings with swept meshing off, an empty optional shaft ID and the calculated target below it.](../images/excel/mesh.png)](../images/excel/mesh.png)

Set **B3**{: .cell} to `FALSE` to disable swept meshing. Leave **B4**{: .cell} blank for DM2. Keep the formula in **B5**{: .cell}. It reads the target from **Mesh refinement volumes** in [step 19](#19-mesh-refinement-volumes).

## 19. Mesh refinement volumes

[![Automatic mesh control with target count selected.](../images/excel/target.png)](../images/excel/target.png)

1. In worksheet **Mesh refinement volumes**, select **Target count** in cell **G3**{: .cell} and enter `30000` in **G4**{: .cell}. Leave **G5**{: .cell} blank. It applies to the alternative near-pile element size in metres.
2. Leave the manual volume table in columns **A:D** unchanged.
3. The calculated cylinders appear in **F8:I13**{: .cell}. The table below gives their dimensions before Excel display formatting.

| Cylinder | Diameter (m) | Base Z (m) | Reference factor |
|---:|---:|---:|---:|
| 1 | 0.762 | −4.000 | 0.075 |
| 2 | 0.9144 | −4.0762 | 0.050 |
| 3 | 2.286 | −4.381 | 0.075 |
| 4 | 3.810 | −5.0668 | 0.100 |
| 5 | 7.620 | −5.524 | 0.200 |
| 6 | 11.430 | −5.524 | 0.300 |

[![The manual volume table remains empty when using automatic sizing.](../images/excel/volumes.png)](../images/excel/volumes.png)

A smaller coarseness factor gives finer elements. Cylinder 2 extends one radial offset beyond the pile on each side. The outer cylinders extend 2D below the toe to Z = −5.524 m. The soil domain extends to −40 m.

Return to **Mesh settings** and check that **B5**{: .cell} shows 30,000. In automatic mode the builder assigns cylinder 2 around the shaft. Keep **B4**{: .cell} blank. For **Manual** mode, define the volumes first. Then select the shaft volume ID in **B4**{: .cell} if required.

Check **Pile geometry <span class="cell">J4</span>** and **K4**{: .cell}. The target band of ±20% corresponds to 24,000–36,000 soil elements.

## 20. Mesh refinement planes

[![Empty refinement plane table.](../images/excel/planes.png)](../images/excel/planes.png)

Leave worksheet **Mesh refinement planes** empty. The refinement cylinders and shaft rings control the local mesh. Adding a plane close to a layer boundary can produce thin elements.

## 21. Numerical settings

Keep the formula in **Numerical settings <span class="cell">B5</span>**. Selecting **High-cyclic** in **Main <span class="cell">B4</span>** sets the maximum load fraction to `0.02`. This limits each step to 2% of the phase load change. DM2 uses this value for the irregular cycle, the load changes during recording and all three monotonic returns to zero (Phases 21, 38 and 57).

For another analysis you can replace the formula in **B5**{: .cell} with a smaller value. This reduces the maximum load change per step.

[![Starting DM2 settings after selecting High-cyclic. B3 and B10 each show ten saved steps.](../images/excel/blank-numeric.png)](../images/excel/blank-numeric.png)

Change **B3**{: .cell} and **B10**{: .cell} from `10` to `1`. Keep the remaining defaults.

| Control | Load phases | Accumulation phases |
|---|---|---|
| Saved complete states per phase | <span class="cell">B3</span> = 1 | <span class="cell">B10</span> = 1 |
| Upper limit on calculation steps | <span class="cell">B4</span> = 10000 | <span class="cell">B11</span> = 10000 |
| Maximum load fraction per step | <span class="cell">B5</span> = 0.02 | <span class="cell">B12</span> = 0.05 |
| Lower target for equilibrium iterations | <span class="cell">B6</span> = 5 | <span class="cell">B13</span> = 5 |
| Upper target for equilibrium iterations | <span class="cell">B7</span> = 15 | <span class="cell">B14</span> = 15 |
| Maximum equilibrium iterations per step | <span class="cell">B8</span> = 60 | <span class="cell">B15</span> = 60 |
| Error tolerance | <span class="cell">B9</span> = 0.01 | <span class="cell">B16</span> = 0.01 |

[![Completed numerical settings with one saved step for both phase groups and different maximum load fractions.](../images/excel/numeric.png)](../images/excel/numeric.png)

For each loading and accumulation phase PLAXIS saves one complete field state. It retains intermediate readings at the selected curve points. PLAXIS uses a separate limit of `0.2` for [recording closure and high-cycle initialisation](02-build-analysis.md#7-check-the-recording-and-accumulation-branches).

<a id="before-building-the-model"></a>

## Simplified final checklist prior to building the model

| Item | Expected DM2 input |
|---|---|
| Geometry | Ground 0 m. Top +10 m. Toe −4 m. Base −40 m. |
| Soil | Water table −5.4 m. Three drained materials share two parameter sets. |
| Shaft | Outside only. All three embedded intervals use the HCA copy. |
| Loading | Four packages and three returns to zero. Final average load 40 kN. |
| Cyclic loads | Real frequency blank in <span class="cell">G3:G6</span>. Coupling set to FALSE in <span class="cell">J3:J6</span>. |
| Counts | 27,596 accumulated cycles. Four initial irregular cycles bring the total to 27,600. |
| Results | A pair of plate points at ground level. One full state per loading and accumulation phase. |

Save and close `DM2.xlsx`. Use the [completed workbook](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01%20Inputs/DM2.xlsx) for comparison.

[List of errors and warnings](errors-and-warnings.md)

[Next · Check the workbook and build the PLAXIS analysis](02-build-analysis.md)
