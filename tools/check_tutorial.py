"""Check the public DM2 files, verify the rendered site and build a portable ZIP."""

import argparse
import csv
import hashlib
import json
import posixpath
import re
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile

import nbformat
import yaml
from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "tutorials/Dunkirk DM2"
SITE = ROOT / "_site"
ASSET = "Dunkirk-DM2.zip"
REPO = "IC-MAGE/IC-MAGE-plaxis-monopile-docs"
PUBLIC = f"https://github.com/{REPO}"
PREFIX = f"/{REPO.split('/')[-1]}/"
SCHEMA = "icmage_monopile.schema.json"
BOOKS = ["DM2.xlsx"]
NOTEBOOKS = ["01_build_analysis.ipynb", "02_extract_results.ipynb", "03_visualise_results.ipynb"]
RESULTS = ["checks.json", "points.csv", "response.csv"]
LICENCES = ("LICENSE", "LICENSE-DOCUMENTATION")


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def read(path):
    return path.read_text(encoding="utf-8")


def check_text(text, name):
    """Block known machine paths and obsolete links. Screenshots still need human review."""
    forbidden = (
        "file:///", "monopile/tree/dev", "monopile/blob/dev",
        "monopile-docs/tree/dev", "monopile-docs/blob/dev",
    )
    local = re.search(r"(?i)(?:\b[a-z]:[\\/](?:users|code|analysis)[\\/]|dev_\w+[/\\ ]|\bcv-\w+\d+\b)", text)
    require(not local and not any(item in text.lower() for item in forbidden),
            f"Private or obsolete reference in {name}")
    require(not re.search(r"(?:gh[pousr]_[a-zA-Z0-9]{30,}|github_pat_\w+)", text),
            f"Possible credential in {name}")


def check_licences():
    """Catch blank, swapped or incomplete terms before publishing the example."""
    for name in LICENCES:
        path = ROOT / name
        require(not path.is_symlink() and path.is_file(), f"Expected a regular file for {name}")
        check_text(read(path), name)
    bsd = read(ROOT / "LICENSE")
    notice = re.search(r"^Copyright \(c\) \d{4}.*?, Imperial College London$", bsd, re.MULTILINE)
    require(bsd.startswith("BSD 3-Clause License") and notice and "3. Neither" in bsd
            and bsd.rstrip().endswith("SUCH DAMAGE."),
            "Check the BSD-3-Clause notice and terms in LICENSE")
    cc = read(ROOT / "LICENSE-DOCUMENTATION")
    require("Creative Commons Attribution 4.0 International Public License" in cc
            and "Section 8 -- Interpretation." in cc,
            "Check the CC BY 4.0 terms in LICENSE-DOCUMENTATION")


def check_inputs(info):
    """Verify the workbook links against the files packaged with the example."""
    folder = KIT / "01 Inputs"
    data = json.loads(read(folder / SCHEMA))
    require(data["properties"]["format_version"]["const"] == info["json_format"], "JSON format mismatch")
    for name in BOOKS:
        path = folder / name
        with ZipFile(path) as workbook:
            for member in workbook.namelist():
                require(not member.startswith(("xl/vba", "xl/externalLinks/", "xl/embeddings/")),
                        f"Unexpected attachment in {name}")
                if member.endswith((".xml", ".rels")):
                    check_text(workbook.read(member).decode("utf-8"), name)
        book = load_workbook(path)
        main = book["Main"]
        require(main["D1"].value == f"HCA workbook {info['workbook_layout']}", "Workbook layout mismatch")
        require(str(main["B13"].value) == info["library_tag"].removeprefix("v"), "Library version mismatch")
        require(str(main["B14"].value) == info["json_format"], "Workbook format mismatch")
        require(main["C14"].hyperlink and main["C14"].hyperlink.target == SCHEMA,
                f"{name} should link to the adjacent schema")
        book.close()


def check_kit(info):
    """Use an explicit file list and never execute contributed notebooks."""
    expected = {"README.md", *NOTEBOOKS, f"01 Inputs/{SCHEMA}"}
    expected.update(f"01 Inputs/{name}" for name in BOOKS)
    expected.update(f"03 Results/DM2/{name}" for name in RESULTS)
    actual = {path.relative_to(KIT).as_posix() for path in KIT.rglob("*") if path.is_file()}
    require(actual == expected, f"Missing or unapproved DM2 files: {actual ^ expected}")
    check_inputs(info)
    for number, name in enumerate(NOTEBOOKS, 2):
        notebook = nbformat.read(KIT / name, as_version=4)
        nbformat.validate(notebook)
        page, = (ROOT / "docs/tutorials").glob(f"{number:02d}-*.md")
        guide = read(page)
        for cell in notebook.cells:
            if cell.cell_type == "code":
                require(cell.execution_count is None and not cell.outputs, f"Clear outputs in {name}")
                compile(cell.source, name, "exec")
                require(cell.source.strip() in guide, f"Synchronise {name} and {page.name}")
    export = KIT / "03 Results/DM2"
    checks = json.loads(read(export / "checks.json"))
    require(checks["status"] == "ok" and checks["phases_completed"] == checks["phases_expected"] == 80,
            "Incomplete DM2 calculation")
    with (export / "response.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    require(len(rows) == checks["rows"], "Response row count differs from checks.json")
    main = [row for row in rows if row["branch"] == "main"]
    require([int(row["phase"]) for row in main if row["package_zero"] == "True"] == [11, 30, 47, 66],
            "DM2 package references have changed")
    require(float(main[-1]["N_accumulated"]) == 27596, "Check the final DM2 cycle count")
    with (export / "points.csv").open(encoding="utf-8-sig", newline="") as stream:
        points = csv.DictReader(stream)
        require({"location", "ux_m", "uz_m"} <= set(points.fieldnames or []), "Unexpected point columns")
        require(sum(1 for _ in points) == 14729, "Check the DM2 point export")
    return sorted(expected)


class Page(HTMLParser):
    def __init__(self, body):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.tutorial_links = []
        self.in_tutorial_nav = False
        self.feed(body)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "nav":
            self.in_tutorial_nav = attrs.get("class") == "tutorial-nav"
        if tag == "a" and self.in_tutorial_nav:
            self.tutorial_links.append((attrs.get("href"), attrs.get("aria-current")))
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for key in ("src", "href"):
            if attrs.get(key):
                self.links.add(attrs[key])
        if tag == "img":
            require(attrs.get("alt"), f"Missing alternative text for {attrs.get('src')}")

    def handle_endtag(self, tag):
        if tag == "nav":
            self.in_tutorial_nav = False


def check_site(directory, prefix):
    """Check navigation, images and heading links under Pages or in an extracted guide."""
    pages = {file.relative_to(directory).as_posix(): Page(read(file)) for file in directory.rglob("*.html")}
    require({"index.html", "getting-started.html", "licences.html"} <= pages.keys() and len(pages) >= 7,
            "Build the complete Jekyll site before packaging")
    tutorials = sorted(page for page in pages if page.startswith("tutorials/"))
    for page, contents in pages.items():
        if page in tutorials:
            steps = [(prefix + path if prefix else posixpath.basename(path),
                      "page" if path == page else None) for path in tutorials]
            require(contents.tutorial_links == steps, f"Check tutorial links and current step in {page}")
            script = prefix + "tutorial.js" if prefix else "../tutorial.js"
            require(script in contents.links and "sections" in contents.ids, f"Missing section menu in {page}")
        for name in LICENCES:
            target = (f"{PUBLIC}/blob/main/{name}" if prefix else
                      posixpath.relpath(name, posixpath.dirname("guide/" + page)))
            require(target in contents.links, f"Missing {name} link in {page}")
        for link in contents.links:
            uri = urlsplit(link)
            if uri.scheme == "https":
                if link.startswith(PUBLIC + "/"):
                    match = re.match(r"/[^/]+/[^/]+/(?:blob|tree)/main/(.*)", uri.path)
                    if match:
                        require((ROOT / unquote(match[1])).exists(), f"Missing example file: {link}")
                continue
            require(not (uri.scheme or uri.netloc), f"Invalid URL in {page}: {link}")
            target = unquote(uri.path)
            if target.startswith("/"):
                require(prefix and target.startswith(prefix), f"Wrong project prefix in {page}: {link}")
                target = target[len(prefix):] or "index.html"
            elif target:
                target = posixpath.normpath(posixpath.join(posixpath.dirname(page), target))
            else:
                target = page
            path = (directory / target).resolve()
            boundary = directory if prefix else directory.parent
            require(path.is_relative_to(boundary), f"Escapes the guide in {page}: {link}")
            if path.is_dir():
                if not prefix and not path.is_relative_to(directory):
                    continue  # Local links to the extracted kit or results folder.
                target = posixpath.normpath(posixpath.join(target, "index.html"))
            require((directory / target).is_file(), f"Missing target in {page}: {link}")
            if uri.fragment:
                require(target in pages and unquote(uri.fragment) in pages[target].ids,
                        f"Missing heading in {page}: {link}")
    print(f"Checked {len(pages)} rendered pages in {directory.name}.")


def portable_html(page, contents):
    """Resolve site-root links even when readers open the guide from a local drive."""
    def replace(match):
        target = match[2][len(PREFIX):] or "index.html"
        return match[1] + posixpath.relpath(target, posixpath.dirname(page) or ".") + '"'

    local = re.sub(r'((?:href|src)=")(' + re.escape(PREFIX) + r'[^"]*)"', replace, contents)
    for kind in ("blob", "tree"):
        local = local.replace(f"{PUBLIC}/{kind}/main/tutorials/Dunkirk%20DM2",
                              posixpath.relpath(".", posixpath.dirname("guide/" + page)))
    for name in LICENCES:
        relative = posixpath.relpath(name, posixpath.dirname("guide/" + page))
        local = local.replace(f'"{PUBLIC}/blob/main/{name}"', f'"{relative}"')
    return local


def build_archive(info, inputs):
    """Package the reviewed guide, example, compatibility record and licence texts."""
    output = ROOT / "dist"
    output.mkdir(exist_ok=True)
    archive = output / ASSET
    with TemporaryDirectory() as tmp:
        folder = Path(tmp) / KIT.name
        folder.mkdir()
        for name in ("compatibility.yml", *LICENCES):
            (folder / name).write_bytes((ROOT / name).read_bytes())
        for item in inputs:
            src = KIT / item
            dest = folder / item
            dest.parent.mkdir(parents=True, exist_ok=True)
            if item == "README.md":
                text = re.sub(r"\.\./\.\./docs/([^)]+)\.md", r"guide/\1.html", read(src))
                for name in LICENCES:
                    text = text.replace(f"](../../{name})", f"]({name})")
                dest.write_text(text, encoding="utf-8", newline="\n")
            else:
                dest.write_bytes(src.read_bytes())
        for src in SITE.rglob("*"):
            if not src.is_file():
                continue
            rel = src.relative_to(SITE)
            dest = folder / "guide" / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            if src.suffix == ".html":
                body = portable_html(rel.as_posix(), read(src))
                dest.write_text(body, encoding="utf-8", newline="\n")
            else:
                dest.write_bytes(src.read_bytes())
        check_site(folder / "guide", "")
        with ZipFile(archive, "w", ZIP_DEFLATED) as bundle:
            for path in sorted(folder.rglob("*")):
                if path.is_file():
                    bundle.write(path, path.relative_to(folder.parent).as_posix())
    with ZipFile(archive) as bundle:
        require(bundle.testzip() is None, "Damaged archive")
        for name in LICENCES:
            require(bundle.read(f"{KIT.name}/{name}") == (ROOT / name).read_bytes(),
                    f"Archive differs from {name}")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (output / (ASSET + ".sha256")).write_text(f"{digest}  {ASSET}\n", encoding="ascii", newline="\n")
    print(f"Checked {info['tutorial_tag']} against {info['library_tag']}. Created {ASSET} and checksum.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", help="Require this exact release tag")
    args = parser.parse_args()
    info = yaml.safe_load(read(ROOT / "compatibility.yml"))
    tag = info["tutorial_tag"]
    require(re.fullmatch(r"tutorial-v\d+\.\d+\.\d+", tag), f"Invalid tutorial tag {tag}")
    require(args.tag is None or args.tag == tag, "Tag differs from compatibility.yml")
    setup = read(ROOT / "docs/getting-started.md")
    versions = re.findall(r'IC-MAGE-plaxis-monopile\.git@([^"\s]+)', setup)
    require(versions == [info["library_tag"]], "Installation command differs from compatibility.yml")
    for folder in (SITE, ROOT / "docs", ROOT / "tutorials"):
        for path in folder.rglob("*"):
            require(not path.is_symlink(), f"Unexpected symlink: {path}")
            if path.is_file() and path.suffix not in {".png", ".xlsx"}:
                check_text(read(path), path.name)
    for file in ("README.md", "PUBLISHING.md", "compatibility.yml"):
        check_text(read(ROOT / file), file)
    for path in [ROOT / "README.md", ROOT / "PUBLISHING.md", KIT / "README.md"]:
        for link in re.findall(r"\]\(([^)]+)\)", read(path)):
            if link.startswith("https://"):
                continue
            target = (path.parent / unquote(urlsplit(link).path)).resolve()
            require(target.is_relative_to(ROOT) and target.exists(), f"Broken link in {path}: {link}")
    # Reject files outside the intended guide, including accidentally copied private records.
    expected_site = {
        (path.with_suffix(".html") if path.suffix == ".md" else path).relative_to(ROOT / "docs")
        for path in (ROOT / "docs").rglob("*")
        if path.is_file() and path.suffix in {".md", ".css", ".png"}
    }
    expected_site.add(Path("tutorial.js"))
    actual_site = {p.relative_to(SITE) for p in SITE.rglob("*") if p.is_file()}
    require(expected_site == actual_site, f"Unexpected site files: {actual_site ^ expected_site}")
    check_licences()
    inputs = check_kit(info)
    check_site(SITE, PREFIX)
    build_archive(info, inputs)


if __name__ == "__main__":
    main()
