---
layout: default
title: Getting started on Windows
---
# Getting started on Windows

[All tutorials](index.md) · [Worked example files](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/tree/main/tutorials/Dunkirk%20DM2)

## Choose a starting point

You can inspect the [completed workbook](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/tree/main/tutorials/Dunkirk%20DM2/01%20Inputs) and [results](tutorials/04-visualise-results.md) in the guides. Running the notebooks requires access to the private IC-MAGE library. Accept the invitation with the GitHub account you will use on this computer.

Extract `Dunkirk-DM2.zip` from [tutorial releases](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases). Each release includes the guide in `guide/index.html` and the tested software versions in `compatibility.yml`. Before the first release, use **Code → Download ZIP** in the [documentation repository](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs). Open `tutorials/Dunkirk DM2` in the extracted copy.

- **Plot the supplied results.** Complete steps 1 and 2. Go to step 4 and run Notebook 03 in **Dunkirk DM2**. This requires no PLAXIS project.
- **Set up a new analysis.** Complete steps 1–4. Use a separate working folder so you can compare your results with the supplied calculation.

## 1. Install the tools once

Install [Anaconda Distribution](https://www.anaconda.com/download) and [Git for Windows](https://git-scm.com/install/windows) if needed. Keep Git Credential Manager enabled for access to the library.

Use desktop Excel to edit the workbook. To build and calculate the model you need licensed PLAXIS 3D 2025 with its Python scripting components. Confirm that PLAXIS lists **IC-MAGE-M02-HCA v2.0** under user-defined soil models. The [model manual](https://doi.org/10.5281/zenodo.24834299) covers the DLL and calculation files.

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
python -m pip install "icmage-plaxis-monopile[plot] @ git+https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile.git@v0.8.0"
python -m pip install jupyterlab ipykernel
python -m pip check
```

The `plot` option installs Matplotlib. If [GitHub asks you to sign in](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git), use the account with access to the library.

Check the active Python environment and library version.

```bat
python -c "import sys, importlib.metadata as m; print(sys.executable); print(m.version('icmage-plaxis-monopile'))"
```

The path should end in `envs\dm2\python.exe`. The library version should be **0.8.0**. Resolve any errors from `pip check` before continuing.

## 3. Prepare a working folder for a new analysis

Keep the extracted **Dunkirk DM2** folder as a reference. Use a new folder for each build. The commands below assume `DM2 run` is available.

```bat
mkdir "%USERPROFILE%\DM2 run"
cd /d "%USERPROFILE%\DM2 run"
python -m icmage_monopile.hca_ui starter "01 Inputs"
```

Copy the three `.ipynb` files from **Dunkirk DM2** into **DM2 run**. The starter creates `01 Inputs` with the blank master and its JSON schema.

![The reference folder holds the completed workbook and results. The working folder contains the blank master and your DM2 workbook. Each has a copy of the schema and the three notebooks.](images/getting-started/folders.png)

For [Tutorial 1](tutorials/01-excel-input.md) open `DM2 run/01 Inputs/Master HCA.xlsx`. Save a copy as `DM2.xlsx` in the same folder. Keep `icmage_monopile.schema.json` beside the workbook for the link on worksheet **Main**.

![The Main tab before the DM2 geometry is entered.](images/excel/blank.png)

To start at Tutorial 2, copy the completed `DM2.xlsx` into the new `01 Inputs` folder. Check for an existing workbook before copying.

## 4. Start JupyterLab

In the activated `(dm2)` environment, change to the folder containing the notebooks. For a new analysis this is **DM2 run**. For the supplied results use **Dunkirk DM2**.

```bat
python -m jupyterlab
```

Open the relevant notebook in [JupyterLab](https://jupyterlab.readthedocs.io/en/latest/getting_started/starting.html). Choose **Python 3 (ipykernel)** in the `dm2` environment. Keep Anaconda Prompt open while you work.

| Notebook | When to use it |
|---|---|
| `01_build_analysis.ipynb` | Check the completed workbook. The third code cell builds the model in PLAXIS. |
| `02_extract_results.ipynb` | Extract the results on the calculation machine once the saved project is closed. |
| `03_visualise_results.ipynb` | Plot ground-level displacement and rotation from `03 Results/DM2`. |

Use **Shift+Enter** to run one cell at a time. In Notebook 01 review the input checks before starting the build.

If the kernel cannot find `icmage_monopile`, run `import sys` and `print(sys.executable)` in a temporary cell. Compare the path with step 2.

## 5. Reopen the working folder

To resume a session in a new Anaconda Prompt, run the following commands.

```bat
conda activate dm2
cd /d "%USERPROFILE%\DM2 run"
python -m jupyterlab
```

[Start Tutorial 1 · Specify the analysis in Excel](tutorials/01-excel-input.md)
