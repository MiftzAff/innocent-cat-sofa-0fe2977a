"""Definitely never touched it.

Entry for the make.fun bounty: a single image of a cat who
definitely did not touch the sofa. The bundled cat.jpg is copied
to /output/entry.png; JPEG content in entry.png is allowed.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, "cat.jpg")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")
MAX_BYTES = 1048576


def main() -> None:
    """Copy cat.jpg beside this file to /output/entry.png."""
    assert os.path.isfile(SOURCE_PATH), "cat.jpg must sit beside main.py"
    assert os.path.getsize(SOURCE_PATH) <= MAX_BYTES, "cat.jpg exceeds 1 MiB"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE_PATH, OUTPUT_PATH)


if __name__ == "__main__":
    main()
