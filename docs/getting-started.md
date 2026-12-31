---
layout: default
title: Getting started on Windows
---
# Getting started on Windows

[All tutorials](index.md) · [Worked example files](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/tree/main/tutorials/Dunkirk%20DM2)

## Choose a starting point

You can inspect the [completed workbook](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01%20Inputs/DM2.xlsx) and [ground-level response](tutorials/04-visualise-results.md#5-compare-the-final-readings) before installing the library.

All three notebooks require the [IC-MAGE-plaxis-monopile](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile) Python library. Contact [Pishun Tantivangphaisal](https://profiles.imperial.ac.uk/pishun.tantivangphaisal20) to request a beta invitation. Accept it with the GitHub account you will use on this computer.

Use the workbook, notebooks and results from the same edition. If you [download a ZIP](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases), extract it first. The README links to the matching guide.

| Edition | Library | Excel layout | JSON format |
|---|---|---:|---|
| [Current DM2 tutorial v0.3.0](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/tree/main/tutorials/Dunkirk%20DM2) | v0.10.2 | 14 | 1.5 |
| [Earlier tutorial v0.2.0](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases/tag/tutorial-v0.2.0) | v0.10.1 | 13 | 1.5 |
| [Earlier tutorial v0.1.1](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/releases/tag/tutorial-v0.1.1) | v0.8.0 | 12 | 1.4 |

The supplied results were extracted with v0.10.1.

Use layout 14 for this tutorial. Library v0.10.2 also accepts layout 13 and applies the same checks. If you have layout 12, transfer your inputs by heading to a fresh layout 14 workbook.

- **Plot the supplied results.** Complete steps 1 and 2. Skip the PLAXIS installation check. [Start JupyterLab](#4-start-jupyterlab) and run [Notebook 03](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/03_visualise_results.ipynb) in **Dunkirk DM2**. This requires no PLAXIS project.
- **Set up a new analysis.** Complete steps 1–4. Use a [separate working folder](#3-prepare-a-working-folder-for-a-new-analysis) to compare your results with the supplied calculation.

<a id="1-install-the-tools-once"></a>

## 1. Install Anaconda and Git

Install [Anaconda Distribution](https://www.anaconda.com/download) and [Git for Windows](https://git-scm.com/install/windows) if needed. Keep Git Credential Manager enabled for access to the library.

In desktop Excel select **File → Options → Formulas**. Under **Workbook Calculation** select **Automatic** and click **OK**. Keep this setting throughout Tutorial 1 so linked cells update as you type.

To build and calculate DM2 you need licensed PLAXIS 3D 2025.1 with its Python scripting components.

Open **Anaconda Prompt** from the Windows Start menu. Use Windows Command Prompt (cmd.exe) syntax throughout this guide. Check that both commands report a version.

**Anaconda Prompt (cmd.exe)**

```bat
conda --version
git --version
```

<a id="2-create-an-environment-for-dm2"></a>

## 2. Create the Python environment

### 2.1 Create the environment once

A Conda environment keeps the packages for DM2 separate from your other projects. If you already have a working `plaxis_analysis_builder` environment, skip to **Activate**.

Run the creation command on its own.

**Anaconda Prompt (cmd.exe)**

```bat
conda create -n plaxis_analysis_builder python=3.12 pip
```

At `Proceed ([y]/n)?` type `y` and press **Enter**. Wait for the transaction to finish and the normal prompt to return. If you enter another command too early, Conda may report **Invalid choice**. Type `y` at the repeated prompt.

**Activate** the environment each time you open a new Anaconda Prompt.

**Anaconda Prompt (cmd.exe)**

```bat
conda activate plaxis_analysis_builder
```

### 2.2 Install the library

Copy the whole command, including the quotation marks and the final `@v0.10.2`. It is one command even if it wraps on screen. The `plot` option installs Matplotlib.

**Anaconda Prompt (cmd.exe)**

```bat
python -m pip install "icmage-plaxis-monopile[plot] @ git+https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile.git@v0.10.2"
```

### 2.3 Sign in to GitHub if prompted

Keep Anaconda Prompt open. Git fetches the library from a private repository. If you have [saved credentials](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git), some or all of these windows may be skipped. If the installation finishes, [continue to step 2.4](#24-verify-the-installation).

**A. Choose a credential helper**

If **Select a credential helper** appears, choose **manager** and click **Select**. This selects Git Credential Manager. **Always use this from now on** remembers the choice of helper. You can leave it unticked.

[![Select a credential helper with manager selected and Always use this from now on unticked.](images/getting-started/credential-helper.png)](images/getting-started/credential-helper.png)

**B. Sign in with your browser**

In **Connect to GitHub** select **Browser/Device**. Click **Sign in with your browser**. Use the account that accepted the IC-MAGE invitation. Complete two-factor authentication if requested.

[![Connect to GitHub. Sign in with your browser is on the Browser/Device tab.](images/getting-started/browser-sign-in.png)](images/getting-started/browser-sign-in.png)

**C. Review access**

If GitHub asks for authorisation, check that the browser address is on `github.com`. Confirm the account, application and publisher. This example shows **Git Credential Manager** by **Git Ecosystem**. Look for **IC-MAGE** under **Organization access** if shown.

Read the [permissions requested by the application](https://docs.github.com/en/apps/oauth-apps/using-oauth-apps/authorizing-oauth-apps). They can include write access and extend to other repositories. If anything is unexpected, click **Cancel** and check with your administrator. If you recognise the application and agree to the permissions, choose **Authorize git-ecosystem**.

[![Example of the lower part of GitHub’s authorisation page. IC-MAGE has a green tick under Organization access.](images/getting-started/organisation-access.png)](images/getting-started/organisation-access.png)

### 2.4 Verify the installation

Return to Anaconda Prompt. Wait for the command to finish. On a fresh installation look for `Successfully installed` and `icmage-plaxis-monopile-0.10.2`. You may see a different message if the package was already installed.

Install JupyterLab and check the dependencies.

**Anaconda Prompt (cmd.exe)**

```bat
python -m pip install jupyterlab ipykernel
python -m pip check
```

Check the active Python environment and library version.

**Anaconda Prompt (cmd.exe)**

```bat
python -c "import sys, importlib.metadata as m; print(sys.executable); print(m.version('icmage-plaxis-monopile'))"
```

With the default Anaconda setup the path ends in `envs\plaxis_analysis_builder\python.exe`. The library version for this tutorial is **0.10.2**. Resolve any errors from `pip check` before continuing.

| If you see | What to check |
|---|---|
| Repository not found | Sign in to GitHub with the invited account. Check that you can open the [library repository](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile). |
| IC-MAGE access requires approval | Ask the organisation administrator to review the request. |
| A different package version | Activate `plaxis_analysis_builder`. Check the version at the end of the installation command and repeat steps 2.2–2.4. |

### Check the PLAXIS installation for a new build

1. Find `Plaxis3DInput.exe` in File Explorer. The default installation folder is `C:\Program Files\Seequent\PLAXIS 3D 2025`. Use the folder for the version you intend to run.
2. Close PLAXIS. Open the `udsm` subfolder next to `Plaxis3DInput.exe`. Copy the supplied `ic_mage_m02-hca_64.dll` there. If a copy already exists, check its version before replacing it.
3. Start PLAXIS from that installation. In the soil material editor choose **User-defined**. Check that the available models include **IC-MAGE-M02-HCA v2.0**. See the [model manual](https://doi.org/10.5281/zenodo.24834299) for the calculation files.

If you use another installation folder, [set `PLAXIS_3D_HOME` in Notebook 01](tutorials/02-build-analysis.md#1-select-the-workbook) before importing the library. Point it to the folder containing `Plaxis3DInput.exe`. Restart the kernel first if you have already imported the library.

The workbook check runs without PLAXIS. The builder checks for the DLL file and reports [Error 25](tutorials/errors-and-warnings.md#error-25) if it is missing. Confirm the model version in PLAXIS itself.

## 3. Prepare a working folder for a new analysis

Keep the extracted **Dunkirk DM2** folder as a reference. Use a new folder for each build. The commands below assume `DM2 run` is available.

**Anaconda Prompt (cmd.exe)**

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

For a new analysis, start JupyterLab in **DM2 run**. To plot the supplied results, replace the path in quotes with the full path to the extracted **Dunkirk DM2** folder. Use the address bar in File Explorer to copy the path.

**Anaconda Prompt (cmd.exe)**

```bat
conda activate plaxis_analysis_builder
cd /d "%USERPROFILE%\DM2 run"
python -m jupyterlab
```

In the JupyterLab file browser you should see `01_build_analysis.ipynb` beside the `01 Inputs` folder.

Open the relevant notebook in [JupyterLab](https://jupyterlab.readthedocs.io/en/latest/getting_started/starting.html). Choose **Python 3 (ipykernel)** in the `plaxis_analysis_builder` environment. Keep Anaconda Prompt open while you work.

| Notebook | When to use it |
|---|---|
| [01_build_analysis.ipynb](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/01_build_analysis.ipynb) | Check the completed workbook. The third code cell builds the model in PLAXIS. |
| [02_extract_results.ipynb](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/02_extract_results.ipynb) | Extract the results on the machine used to calculate the PLAXIS analysis once the saved project is closed. |
| [03_visualise_results.ipynb](https://github.com/IC-MAGE/IC-MAGE-plaxis-monopile-docs/blob/main/tutorials/Dunkirk%20DM2/03_visualise_results.ipynb) | Plot ground-level displacement and rotation from `03 Results/DM2`. |

Use **Shift+Enter** to run one cell at a time. In Notebook 01 review the input checks before starting the build.

If the kernel cannot find `icmage_monopile`, run `import sys` and `print(sys.executable)` in a temporary cell. Compare the path with [the active Python environment](#2-create-the-python-environment).

## 5. Reopen the working folder

Open a new Anaconda Prompt and return to your working folder.

**Anaconda Prompt (cmd.exe)**

```bat
conda activate plaxis_analysis_builder
cd /d "%USERPROFILE%\DM2 run"
python -m jupyterlab
```

[Start Tutorial 1 · Specify the analysis in Excel](tutorials/01-excel-input.md)
