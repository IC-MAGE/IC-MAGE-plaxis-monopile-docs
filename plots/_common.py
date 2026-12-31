"""Paths and shared drawing style for the Dunkirk DM2 figures."""

from contextlib import contextmanager
from pathlib import Path

import matplotlib.pyplot as plt
from openpyxl import load_workbook

plt.switch_backend("Agg")

plt.style.use("default")
ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "tutorials/Dunkirk DM2"
RESPONSE = EXAMPLE / "03 Results/DM2/response.csv"
IMAGES = ROOT / "dist/plots"


@contextmanager
def workbook():
    """Read the values saved in Excel, including cached formula results."""
    book = load_workbook(EXAMPLE / "01 Inputs/DM2.xlsx", read_only=True, data_only=True)
    try:
        yield book
    finally:
        book.close()


navy = "#002147"
blue = "#0055a4"
teal = "#007468"
amber = "#b64c00"
steel = "#697d8f"
sand = "#fbf3e4"
pale = "#edf5fc"

# Use this style only for the loading, phase, ring and contact diagrams.
DIAGRAM = {
    "font.size": 11.5,
    "text.color": navy,
    "axes.labelcolor": navy,
    "xtick.color": navy,
    "ytick.color": navy,
    "axes.edgecolor": navy,
    "axes.spines.right": False,
    "axes.spines.top": False,
    "axes.linewidth": 0.9,
    "lines.solid_capstyle": "round",
}


def save(fig, name, dpi=185, pad=0.10):
    """Write to the preview folder. Set pad=None to preserve the full canvas."""
    path = IMAGES / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if pad is None:
        fig.savefig(path, dpi=dpi)
    else:
        fig.savefig(path, dpi=dpi, bbox_inches="tight", pad_inches=pad)
    plt.close(fig)
    return path
