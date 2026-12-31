# Publishing the DM2 tutorials

Use the public documentation repository for editorial changes. Keep the private library, its credentials and the native PLAXIS projects separate. The public workflows validate the files without installing the library or executing a notebook.

## First setup

1. Enable Actions in the repository and select **Settings → Pages → Build and deployment → Source → GitHub Actions**. The project path in `docs/_config.yml` assumes `IC-MAGE/IC-MAGE-plaxis-monopile-docs`. See [GitHub Pages setup](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
2. Restrict deployments in **Settings → Environments → github-pages** to `main`. Limit who may create or change `tutorial-v*` tags to maintainers. Use GitHub-hosted runners.
3. Review the first public change locally before pushing. Check data and image permissions, workbook metadata, schema links, screenshots and outputs. Confirm the copyright holder and years in [LICENSE](LICENSE). Check the [licence scope](docs/licences.md) against collaborator and funder terms. Public pull request branches are visible to everyone.

## Revise a guide

Create a short branch, edit `docs/` and open a pull request. For a notebook change, update its Markdown code blocks too. Keep saved notebooks free of outputs and credentials. Keep experimental work outside this repository.

The **Check and publish Pages** workflow builds Jekyll with the project prefix, validates the example and checks a trial ZIP. Only reviewed changes on `main` can deploy. Use **Actions → Check and publish Pages → Run workflow** on `main` to redeploy after changing settings. A wording correction can be published without a new tutorial tag.

For local checks with Python 3.12 and a Jekyll installation matching [GitHub Pages](https://pages.github.com/versions/), run these commands at the repository root.

```sh
python -m pip install -r tools/requirements.txt
python tools/check_tutorial.py --prepare-pages
jekyll build --source docs --destination _site
python tools/check_tutorial.py
```

The preparation step reads the tutorial and library tags from `compatibility.yml`. It identifies each page by a hash of its Markdown. Run it again after editing a page. The generated `docs/_data/comments.json` contains no reader comments.

The online comment panel uses the public web app address in `docs/_config.yml`. Set `comments: false` and rebuild to remove the panel. Keep Sheet access details and moderation records private. The download excludes the panel and its service address.

Open the generated `dist/Dunkirk-DM2.zip` and inspect `Dunkirk DM2/guide/index.html`. The archive also contains the workbook, schema, clean notebooks, reference export, compatibility record and both licence files. Open the footer links in the extracted guide to check the local copies. MathJax loads from a CDN.

Use direct Pages links for notebook instructions. Readers often copy a notebook to another machine. Keep the equivalent section links in the example README. Packaging converts those links to the local edition. Check both destinations after changing a heading.

## Release a versioned download

1. Test changed inputs or notebooks with the specified private library on an authorised machine. Keep PLAXIS verification records private. If the intended export changes, review the reference checks in `tools/check_tutorial.py`.
2. Choose a new `tutorial-vX.Y.Z` value in [compatibility.yml](compatibility.yml) when changing the downloaded example or its licensing terms. Set `library_tag` to the version tested with the notebooks. Set `reference_library_tag` to the version in the supplied `checks.json`. Record the workbook layout, input format, PLAXIS version and soil model. The tutorial version need not equal the library version.
3. Merge the reviewed change into `main`. In [GitHub Desktop → History](https://docs.github.com/en/desktop/managing-commits/managing-tags-in-github-desktop), create the matching tag on that commit and push the tag. Never reuse a released tag.
4. **Release DM2 tutorial** checks tag ancestry, matches the compatibility record and rebuilds from the tagged revision. The release job verifies the checksum and publishes the ZIP and SHA-256 file. The Pages workflow then rebuilds the current `main` and offers the matching release when both assets exist and the example directory, compatibility record, licences and attribution page still match `main`. Until then, its download link opens the example directory.
5. Open the site signed out. Verify the download, extract it into an empty directory and follow the included guide. In PowerShell, compare `Get-FileHash .\Dunkirk-DM2.zip -Algorithm SHA256` with the downloaded checksum. Check the notebook paths with an invited account.

If a release fails, inspect the failed job before retrying. Keep earlier releases intact. For an already published error, correct the files and create a new version.
