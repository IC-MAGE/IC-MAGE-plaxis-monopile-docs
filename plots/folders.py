"""Draw the reference and working folders described in Get started."""

from _common import EXAMPLE, RESPONSE, save
import matplotlib.pyplot as plt


def folders():
    """Show the supplied kit alongside a new DM2 run before building the analysis."""
    inputs = EXAMPLE / "01 Inputs"
    book = inputs / "DM2.xlsx"
    schema = inputs / "icmage_monopile.schema.json"
    results = RESPONSE.parent
    tables = [results / "checks.json", RESPONSE, results / "points.csv"]
    notebooks = sorted(EXAMPLE.glob("[0-9][0-9]_*.ipynb"))
    if [p.name[:2] for p in notebooks] != ["01", "02", "03"]:
        raise ValueError("Expected DM2 notebooks 01, 02 and 03.")
    for path in (book, schema, *tables):
        if not path.is_file():
            raise FileNotFoundError(path)

    fig, (left, right) = plt.subplots(1, 2, figsize=(9.4, 4.3), layout="constrained")
    left.set_title(f"{EXAMPLE.name}  (reference)")
    right.set_title("DM2 run  (working copy)")

    # Align both columns by folder, indented filename and notebook row.
    indent = 0.15102
    for ax in (left, right):
        ax.set(xlim=(0, 1), ylim=(0, 1))
        ax.axis("off")
        for y in (0.96, 0.38):
            ax.plot([0.05, 0.94], [y, y], color="tab:blue")
        ax.text(0.10, 0.882, inputs.name, va="center")
        ax.text(indent, 0.68, schema.name, va="center")
        for i, notebook in enumerate(notebooks):
            ax.text(0.10, 0.298 - i * 0.101, notebook.name, va="center")

    left.text(indent, 0.781, book.name, va="center")
    left.plot([0.05, 0.94], [0.61, 0.61], color="tab:blue")
    left.text(0.10, 0.55, f"{results.parent.name} / {results.name}", va="center")
    left.text(indent, 0.45, ", ".join(path.name for path in tables), va="center")
    right.text(indent, 0.781, "Master HCA.xlsx", va="center")
    right.text(indent, 0.579, f"{book.name}  (your analysis)", va="center")

    return save(fig, "getting-started/folders.png", dpi=170, pad=None)


if __name__ == "__main__":
    folders()
