"""Tests for the innocent cat image entry."""

import os
import tempfile

import main


def test_cat_image_present_and_within_limit():
    assert os.path.isfile(main.SOURCE_PATH), "cat.jpg must exist beside main.py"
    size = os.path.getsize(main.SOURCE_PATH)
    assert 0 < size <= 1048576, "cat.jpg must be non-empty and at most 1 MiB"


def test_output_behavior():
    with tempfile.TemporaryDirectory() as tmp:
        original_dir, original_path = main.OUTPUT_DIR, main.OUTPUT_PATH
        main.OUTPUT_DIR = tmp
        main.OUTPUT_PATH = os.path.join(tmp, "entry.png")
        try:
            main.main()
            assert os.path.getsize(main.OUTPUT_PATH) == os.path.getsize(
                main.SOURCE_PATH
            )
        finally:
            main.OUTPUT_DIR, main.OUTPUT_PATH = original_dir, original_path


if __name__ == "__main__":
    test_cat_image_present_and_within_limit()
    test_output_behavior()
    print("ok")
