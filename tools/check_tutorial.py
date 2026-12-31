"""Check the public DM2 files, verify the rendered site and build a portable ZIP."""

import argparse
import csv
import hashlib
import json
import os
import posixpath
import re
from collections import Counter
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
WEB_ONLY = {"comments.js", "comments.css"}
REPO = "IC-MAGE/IC-MAGE-plaxis-monopile-docs"
PUBLIC = f"https://github.com/{REPO}"
PREFIX = f"/{REPO.split('/')[-1]}/"
PAGES = "https://ic-mage.github.io" + PREFIX
SCHEMA = "icmage_monopile.schema.json"
BOOKS = ["DM2.xlsx"]
NOTEBOOKS = ["01_build_analysis.ipynb", "02_extract_results.ipynb", "03_visualise_results.ipynb"]
RESULTS = ["checks.json", "points.csv", "response.csv"]
LICENCES = ("LICENSE", "LICENSE-DOCUMENTATION")
# First initialisation, last accumulation phase, package cycles and accumulated cycles.
PACKAGES = [(11, 20, 5099, 5099), (30, 37, 3299, 8398),
            (47, 56, 8099, 16497), (66, 79, 11099, 27596)]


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
    package_fields = data["$defs"]["CyclicPackage"]["properties"]
    require({"frequency_Hz", "real_frequency_Hz", "hydromechanical_coupling"} <= package_fields.keys(),
            "Check cyclic loading fields in the supplied schema")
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
        numerical = book["Numerical settings"]
        require(main["B4"].value == "High-cyclic"
                and numerical["B5"].value in (0.02, '=IF(Main!$B$4="High-cyclic",0.02,0.05)')
                and numerical["B12"].value == 0.05,
                "Match the calculated DM2 project (loading and monotonic returns 0.02, accumulation 0.05)")
        loads = book["Cyclic loads"]
        require([cell.value for cell in loads["F2:J2"][0]] == [
            "PLAXIS frequency [Hz]", "Real frequency [Hz]", "Accumulation cycles",
            "High-cycle acc ID", "Hydromechanical coupling",
        ], "Check the Cyclic loads columns")
        for i, (_, _, cycles, _) in enumerate(PACKAGES, start=3):
            require(loads[f"G{i}"].value is None and loads[f"H{i}"].value == cycles
                    and loads[f"J{i}"].value is False, f"Check drained DM2 inputs in Cyclic loads row {i}")
            settings = book["High-cycle acc settings"]
            require(loads[f"I{i}"].value == settings[f"A{i}"].value == loads[f"A{i}"].value,
                    f"Check the DM2 package and settings IDs in row {i}")
            require(settings[f"C{i}"].value == "Direct"
                    and sum(int(n) for n in settings[f"D{i}"].value.split(",")) == cycles,
                    f"Check the Direct increments against Cyclic loads H{i}")
        for i in range(3, 6):
            require(book["HCA interface properties"][f"F{i}"].value == 0.32,
                    f"Enter the DM2 HCA Poisson's ratio explicitly in F{i}")
        book.close()


def check_kit(info, pages):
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
            if cell.cell_type == "markdown":
                check_links(cell.source, KIT / name, KIT, pages)
            if cell.cell_type == "code":
                require(cell.execution_count is None and not cell.outputs, f"Clear outputs in {name}")
                compile(cell.source, name, "exec")
                require(cell.source.strip() in guide, f"Synchronise {name} and {page.name}")
    check_results(info)
    return sorted(expected)


def check_results(info):
    """Check the four DM2 packages and the library used to extract the supplied results."""
    export = KIT / "03 Results/DM2"
    checks = json.loads(read(export / "checks.json"))
    reference = info.get("reference_library_tag", "")
    require(re.fullmatch(r"v\d+\.\d+\.\d+", reference) and checks["library"] == reference[1:],
            "DM2 checks.json differs from reference_library_tag in compatibility.yml")
    require(checks["project"] == "DM2.p3d"
            and checks["source"] == "PLAXIS project and original build records"
            and set(checks["records_sha256"]) == {"DM2.complete.json", "DM2.phases.json"},
            "Check the DM2 project and original build records")
    require(checks["status"] == "ok" and not checks["warnings"]
            and checks["phases_completed"] == checks["phases_expected"] == 80,
            "Check DM2 completion and warnings")
    options = checks["phase_special_options"]
    require(all(options.get(str(n)) == -1 for n in (4, 23, 40, 59, 21, 38, 57)),
            "Check the mean-to-peak loads and returns to zero")
    with (export / "response.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    require(len(rows) == checks["rows"], "Response row count differs from checks.json")
    main = [row for row in rows if row["branch"] == "main"]
    origins = [r for r in main if r["package_zero"] == "True"]
    last = {r["trace_sequence"]: r for r in main if r["role"] == "accumulation"}
    require(len(origins) == len(last) == len(PACKAGES), "Expected four DM2 packages")
    for origin, (start, end, cycles, total) in zip(origins, PACKAGES):
        final = last.get(origin["trace_sequence"])
        require(final and int(origin["phase"]) == start and int(final["phase"]) == end
                and origin["phase_end"] == final["phase_end"] == "True"
                and float(final["N_package"]) == cycles and float(final["N_accumulated"]) == total,
                f"Check DM2 package from Phase {start} to Phase {end}")
    with (export / "points.csv").open(encoding="utf-8-sig", newline="") as stream:
        points = csv.DictReader(stream)
        require({"location", "ux_m", "uz_m"} <= set(points.fieldnames or []), "Unexpected point columns")
        counts = Counter((r["phase"], r["step_id"]) for r in points)
    expected = {(r["phase"], r["step_id"]): len(checks["selected_plate_records"]) for r in rows}
    require(counts == expected and sum(counts.values()) == 24761,
            "Check the DM2 plate readings for each saved response step")


class Page(HTMLParser):
    def __init__(self, body):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.styles = []
        self.scripts = []
        self.feedback = []
        self.tutorial_links = []
        self.in_tutorial_nav = False
        self.feed(body)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.styles.append(attrs.get("href", ""))
        if tag == "script" and "src" in attrs and not attrs["src"].startswith("https://"):
            self.scripts.append(attrs["src"])
        if tag == "script" and "data-service" in attrs:
            self.feedback.append(attrs)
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


def comment_metadata(info):
    """Identify each article independently of rebuilds and changes to other pages."""
    docs = ROOT / "docs"
    revisions = {
        page.relative_to(docs).as_posix(): hashlib.sha256(read(page).encode("utf-8")).hexdigest()[:16]
        for page in sorted(docs.rglob("*.md"))
    }
    return {"tutorial_tag": info["tutorial_tag"], "library_tag": info["library_tag"],
            "revisions": revisions}


def check_site(directory, prefix, feedback=None):
    """Check navigation, images and heading links under Pages or in an extracted guide."""
    pages = {file.relative_to(directory).as_posix(): Page(read(file)) for file in directory.rglob("*.html")}
    require({"index.html", "getting-started.html", "licences.html",
             "tutorials/errors-and-warnings.html"} <= pages.keys() and len(pages) >= 8,
            "Build the complete Jekyll site before packaging")
    tutorials = sorted(page for page in pages if page.startswith("tutorials/"))
    versions = set()
    for page, contents in pages.items():
        root = prefix or ("../" if page in tutorials else "")
        require(len(contents.styles) == 1, f"Expected one stylesheet in {page}")
        style, _, version = contents.styles[0].partition("?v=")
        require(style == root + "style.css" and version.isdigit(), f"Check stylesheet URL in {page}")
        versions.add(version)
        expected = []
        if page in tutorials:
            expected.append(f"{root}tutorial.js?v={version}")
            steps = [(prefix + path if prefix else posixpath.basename(path),
                      "page" if path == page else None) for path in tutorials]
            require(contents.tutorial_links == steps, f"Check tutorial links and current step in {page}")
            require("sections" in contents.ids, f"Missing section menu in {page}")
        if feedback:
            expected.append(f"{root}comments.js?v={version}")
            require(len(contents.feedback) == 1, f"Expected one comments script in {page}")
            attrs = contents.feedback[0]
            require(attrs.get("data-root") == prefix and
                    (attrs.get("data-page", "").lstrip("/") or "index.html") == page and
                    attrs.get("data-service") == feedback["service"] and
                    attrs.get("data-version") == feedback["tutorial_tag"] and
                    attrs.get("data-library") == feedback["library_tag"] and
                    attrs.get("data-revision") == feedback["revisions"][page.removesuffix(".html") + ".md"],
                    f"Check comment settings in {page}")
        else:
            require(not contents.feedback, f"Unexpected comment service in {page}")
        require(contents.scripts == expected, f"Check script URLs and versions in {page}")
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
    require(len(versions) == 1, "All pages must use the same asset version")
    print(f"Checked {len(pages)} rendered pages in {directory.name}.")
    return pages


def check_links(text, source, root, pages):
    """Check Markdown links from GitHub, copied notebooks and the downloaded README."""
    for link in re.findall(r"\]\(([^)]+)\)", text):
        url = urlsplit(link)
        if link.startswith(PAGES):
            key = unquote(url.path[len(PREFIX):]) or "index.html"
        elif url.scheme == "https":
            continue
        else:
            require(not (url.scheme or url.netloc), f"Unexpected URL in {source}: {link}")
            target = (source.parent / unquote(url.path)).resolve()
            require(target.is_relative_to(root) and target.exists(), f"Broken link in {source}: {link}")
            if target.suffix != ".html":
                continue
            key = target.relative_to(root / "guide").as_posix()
        require(key in pages, f"Missing tutorial in {source}: {link}")
        if url.fragment:
            require(unquote(url.fragment) in pages[key].ids, f"Missing heading in {source}: {link}")


def portable_readme(text):
    """Link to the edition bundled with this download. Copied notebooks stay online."""
    intro = ("Open `guide/index.html` in your browser or use the section links below. "
             "The notebooks link to the current website. Use this guide for the downloaded edition.")
    text = text.replace(f"]({PAGES})", "](guide/index.html)")
    text = text.replace(f"]({PAGES}", "](guide/")
    for name in LICENCES:
        text = text.replace(f"](../../{name})", f"]({name})")
    title, body = text.split("\n", 1)
    return f"{title}\n\n{intro}\n{body}"


def portable_html(page, contents):
    """Resolve site-root links even when readers open the guide from a local drive."""
    def replace(match):
        target = match[2][len(PREFIX):] or "index.html"
        return match[1] + posixpath.relpath(target, posixpath.dirname(page) or ".") + '"'

    # The offline edition has no reader feedback service.
    contents = re.sub(r'<script\b[^>]*\bdata-service="[^"]*"[^>]*></script>', "", contents)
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
                text = portable_readme(read(src))
                dest.write_text(text, encoding="utf-8", newline="\n")
            else:
                dest.write_bytes(src.read_bytes())
        for src in SITE.rglob("*"):
            if not src.is_file():
                continue
            rel = src.relative_to(SITE)
            if rel.as_posix() in WEB_ONLY:
                continue
            dest = folder / "guide" / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            if src.suffix == ".html":
                body = portable_html(rel.as_posix(), read(src))
                dest.write_text(body, encoding="utf-8", newline="\n")
            else:
                dest.write_bytes(src.read_bytes())
        offline = check_site(folder / "guide", "")
        readme = folder / "README.md"
        check_links(read(readme), readme, folder, offline)
        with ZipFile(archive, "w", ZIP_DEFLATED) as bundle:
            for path in sorted(folder.rglob("*")):
                if path.is_file():
                    bundle.write(path, path.relative_to(folder.parent).as_posix())
    with ZipFile(archive) as bundle:
        require(bundle.testzip() is None, "Damaged archive")
        for item in bundle.namelist():
            require(Path(item).name not in WEB_ONLY, f"Online asset in ZIP: {item}")
            if item.endswith(".html"):
                require(not re.search(rb"data-service=|comments\.(js|css)|/api/comments|script\.google\.com/macros/",
                                      bundle.read(item)), f"Comment service in ZIP: {item}")
        for name in LICENCES:
            require(bundle.read(f"{KIT.name}/{name}") == (ROOT / name).read_bytes(),
                    f"Archive differs from {name}")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (output / (ASSET + ".sha256")).write_text(f"{digest}  {ASSET}\n", encoding="ascii", newline="\n")
    print(f"Checked {info['tutorial_tag']} against {info['library_tag']}. Created {ASSET} and checksum.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--tag", help="Require this exact release tag")
    mode.add_argument("--prepare-pages", action="store_true", help="Write Jekyll metadata before rendering")
    args = parser.parse_args()
    info = yaml.safe_load(read(ROOT / "compatibility.yml"))
    tag = info["tutorial_tag"]
    require(re.fullmatch(r"tutorial-v\d+\.\d+\.\d+", tag), f"Invalid tutorial tag {tag}")
    require(args.tag is None or args.tag == tag, "Tag differs from compatibility.yml")
    if args.prepare_pages:
        data = ROOT / "docs/_data/comments.json"
        data.write_text(json.dumps(comment_metadata(info), indent=2) + "\n", encoding="utf-8")
        return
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
    # Reject files outside the intended guide, including accidentally copied private records.
    expected_site = {
        (path.with_suffix(".html") if path.suffix == ".md" else path).relative_to(ROOT / "docs")
        for path in (ROOT / "docs").rglob("*")
        if path.is_file() and path.suffix in {".md", ".css", ".png"}
    }
    expected_site.add(Path("tutorial.js"))
    expected_site.update(map(Path, WEB_ONLY))
    actual_site = {p.relative_to(SITE) for p in SITE.rglob("*") if p.is_file()}
    require(expected_site == actual_site, f"Unexpected site files: {actual_site ^ expected_site}")
    check_licences()
    config = yaml.safe_load(read(ROOT / "docs/_config.yml"))
    feedback = None
    if config.get("comments"):
        service = config.get("comments_url", "")
        require((service == "/api/comments" and not os.getenv("GITHUB_ACTIONS")) or
                re.fullmatch(r"https://script\.google\.com/macros/s/[\w-]+/exec", service),
                "Check the reader feedback service address")
        feedback = {**comment_metadata(info), "service": service}
    pages = check_site(SITE, PREFIX, feedback)
    inputs = check_kit(info, pages)
    for path in [ROOT / "README.md", ROOT / "PUBLISHING.md", KIT / "README.md"]:
        check_links(read(path), path, ROOT, pages)
    build_archive(info, inputs)


if __name__ == "__main__":
    main()
