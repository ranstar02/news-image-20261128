#!/usr/bin/env python3
"""Entry point for news-image-20261128.

Copies the pre-rendered front page (entry.png, drawn by draw.py from
basic shapes with Pillow at build time) into the output directory the
harness provides. Standard library only, no network, deterministic:
the same bytes are written on every run.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
