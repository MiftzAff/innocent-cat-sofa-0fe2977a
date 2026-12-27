"""Copies the entry image to /output/entry.png."""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "cat.jpg")
    assert 0 < os.path.getsize(src) <= 1048576  # gate: at most 1 MiB
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
