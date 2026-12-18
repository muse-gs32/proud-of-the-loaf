#!/usr/bin/env python3
"""Entry point: copy the committed picture to the output directory.

The sandbox has no network and may run this twice; copying the same
committed bytes both times keeps the two runs identical.
"""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
