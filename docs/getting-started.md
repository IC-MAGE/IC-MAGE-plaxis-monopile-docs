---
layout: default
title: Getting started on Windows
---
# Getting started on Windows

[All tutorials](index.md) · [Worked example files](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/tree/main/tutorials/Dunkirk%20DM2)

## Choose a starting point

You can inspect the [completed workbook](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01%20Inputs/DM2.xlsx) and [ground-level response](tutorials/04-visualise-results.md#5-compare-the-final-readings) before installing the library.

All three notebooks require the IC-MAGE Python library. Contact [Pishun Tantivangphaisal](https://profiles.imperial.ac.uk/pishun.tantivangphaisal20) to request a beta invitation. Accept it with the GitHub account you will use on this computer.

Use the workbook, notebooks and results from the same edition. If you [download a ZIP](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases), extract it first. The README links to the matching guide.

| Edition | Library | Excel layout | JSON format |
|---|---|---:|---|
| [Current DM2 files](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/tree/main/tutorials/Dunkirk%20DM2) | v0.10.1 | 13 | 1.5 |
| [Earlier tutorial v0.1.1](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases/tag/tutorial-v0.1.1) | v0.8.0 | 12 | 1.4 |

Transfer older inputs to a fresh layout 13 workbook before starting a new calculation.

- **Plot the supplied results.** Complete steps 1 and 2. [Start JupyterLab](#4-start-jupyterlab) and run [Notebook 03](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/03_visualise_results.ipynb) in **Dunkirk DM2**. This requires no PLAXIS project.
- **Set up a new analysis.** Complete steps 1–4. Use a [separate working folder](#3-prepare-a-working-folder-for-a-new-analysis) to compare your results with the supplied calculation.

<a id="1-install-the-tools-once"></a>

## 1. Install Anaconda and Git

Install [Anaconda Distribution](https://www.anaconda.com/download) and [Git for Windows](https://git-scm.com/install/windows) if needed. Keep Git Credential Manager enabled for access to the library.

Use desktop Excel to edit the workbook. To build and calculate the model you need licensed PLAXIS 3D 2025.1 with its Python scripting components. Confirm that PLAXIS lists **IC-MAGE-M02-HCA v2.0** under user-defined soil models. The [model manual](https://doi.org/10.5281/zenodo.24834299) covers the DLL and calculation files.

Open **Anaconda Prompt** from the Windows Start menu and check that both commands report a version.

```bat
conda --version
git --version
```

## 2. Create an environment for DM2

In **Anaconda Prompt** run each command separately. Confirm the proposed packages when Conda prompts you.

```bat
conda create -n dm2 python=3.12 pip
conda activate dm2
python -m pip install "icmage-plaxis-monopile[plot] @ git+https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile.git@v0.10.1"
python -m pip install jupyterlab ipykernel
python -m pip check
```

The `plot` option installs Matplotlib. If [GitHub asks you to sign in](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git), use the account with access to the library.

Check the active Python environment and library version.

```bat
python -c "import sys, importlib.metadata as m; print(sys.executable); print(m.version('icmage-plaxis-monopile'))"
```

The path should end in `envs\dm2\python.exe`. The library version should be **0.10.1**. Resolve any errors from `pip check` before continuing.

## 3. Prepare a working folder for a new analysis

Keep the extracted **Dunkirk DM2** folder as a reference. Use a new folder for each build. The commands below assume `DM2 run` is available.

```bat
mkdir "%USERPROFILE%\DM2 run"
cd /d "%USERPROFILE%\DM2 run"
python -m icmage_monopile.hca_ui starter "01 Inputs"
```

Copy the three `.ipynb` files from **Dunkirk DM2** into **DM2 run**. The starter creates `01 Inputs` with the blank master and its JSON schema.

![The reference folder holds the completed workbook and results. The working folder contains the blank master and your DM2 workbook. Each has a copy of the schema and the three notebooks.](images/getting-started/folders.png)

To [enter the inputs in Excel](tutorials/01-excel-input.md), open `DM2 run/01 Inputs/Master HCA.xlsx`. Save a copy as `DM2.xlsx` in the same folder. Keep `icmage_monopile.schema.json` beside the workbook for the link on worksheet **Main**.

![The Main tab before the DM2 geometry is entered.](images/excel/blank.png)

To [build from the completed workbook](tutorials/02-build-analysis.md), copy [DM2.xlsx](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01%20Inputs/DM2.xlsx) into the new `01 Inputs` folder. Check for an existing workbook before copying.

## 4. Start JupyterLab

In the activated `(dm2)` environment, change to the folder containing the notebooks. For a new analysis this is **DM2 run**. For the supplied results use **Dunkirk DM2**.

```bat
python -m jupyterlab
```

Open the relevant notebook in [JupyterLab](https://jupyterlab.readthedocs.io/en/latest/getting_started/starting.html). Choose **Python 3 (ipykernel)** in the `dm2` environment. Keep Anaconda Prompt open while you work.

| Notebook | When to use it |
|---|---|
| [01_build_analysis.ipynb](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01_build_analysis.ipynb) | Check the completed workbook. The third code cell builds the model in PLAXIS. |
| [02_extract_results.ipynb](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/02_extract_results.ipynb) | Extract the results on the calculation machine once the saved project is closed. |
| [03_visualise_results.ipynb](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/03_visualise_results.ipynb) | Plot ground-level displacement and rotation from `03 Results/DM2`. |

Use **Shift+Enter** to run one cell at a time. In Notebook 01 review the input checks before starting the build.

If the kernel cannot find `icmage_monopile`, run `import sys` and `print(sys.executable)` in a temporary cell. Compare the path with [the DM2 environment](#2-create-an-environment-for-dm2).

## 5. Reopen the working folder

To resume a session in a new Anaconda Prompt, run the following commands.

```bat
conda activate dm2
cd /d "%USERPROFILE%\DM2 run"
python -m jupyterlab
```

[Start Tutorial 1 · Specify the analysis in Excel](tutorials/01-excel-input.md)
