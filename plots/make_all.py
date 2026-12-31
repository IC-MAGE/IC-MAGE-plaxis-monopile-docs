"""Rebuild all eleven figures and optionally compare them with the guide."""

from argparse import ArgumentParser

import numpy as np
from PIL import Image

from _common import IMAGES, ROOT
import folders
import geometry
import interfaces
import loading
import mesh
import results


def matches_guide(path):
    """Compare decoded pixels so changes to PNG metadata do not count."""
    original = ROOT / "docs/images" / path.relative_to(IMAGES)
    with Image.open(original) as old, Image.open(path) as new:
        return np.array_equal(old.convert("RGBA"), new.convert("RGBA"))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Check every pixel against docs/images."
    )
    args = parser.parse_args()

    home, cycle_count, phases = loading.main()
    paths = [
        home,
        folders.folders(),
        *geometry.main(),
        *interfaces.main(),
        cycle_count,
        phases,
        mesh.mesh(),
        *results.main(),
    ]
    if len(paths) != 11 or len(set(paths)) != 11:
        raise SystemExit("Expected eleven distinct figures.")
    print(f"Wrote {len(paths)} figures to {IMAGES}")
    if args.check:
        changed = [str(p.relative_to(IMAGES)) for p in paths if not matches_guide(p)]
        if changed:
            raise SystemExit("Review changed figures in dist/plots\n" + "\n".join(changed))
        print("All figures match the guide pixel for pixel.")


if __name__ == "__main__":
    main()
