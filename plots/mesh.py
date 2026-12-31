"""Draw the saved DM2 symmetry face and an enlarged view of the pile toe."""

from pathlib import Path

from _common import save, workbook
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
import numpy as np


def mesh():
    """Draw each triangle in saved order so the joins match the published figure."""
    path = Path(__file__).with_name("data") / "dm2_y0_faces.csv"
    faces = np.loadtxt(path, delimiter=",", skiprows=1).reshape(-1, 3, 2)
    with workbook() as book:
        main = book["Main"]
        ground = main["B6"].value
        radius = main["B8"].value / 2
        toe = ground - main["B9"].value

    if (ground, radius, toe) != (0, 0.381, -4):
        raise ValueError("The pile geometry has changed. Export the corresponding mesh first.")

    fig, axes = plt.subplots(1, 2, figsize=(10.4, 5.2), dpi=170, layout="constrained")
    axes[0].set(xlim=(-23, 23), ylim=(-40.1, 1), title="Symmetry face, Y = 0 m")
    toe_label = f"{toe:g}".replace("-", "−")
    axes[1].set(xlim=(-1.4, 1.4), ylim=(-5.6, -2), title=f"Near the toe, Z = {toe_label} m")
    for ax, width in zip(axes, (0.23, 0.36), strict=True):
        ax.add_collection(
            PolyCollection(faces, facecolors="none", edgecolors="tab:blue", linewidths=width)
        )
        for x in (-radius, radius):
            ax.plot([x, x], [ground, toe], color="tab:orange")
        ax.set(aspect="equal", xlabel="X (m)", ylabel="Z (m)")

    # Let the equal-scale axes settle before saving at the same resolution.
    fig.canvas.draw()
    return save(fig, "plaxis/mesh.png", dpi=170, pad=None)


if __name__ == "__main__":
    mesh()
