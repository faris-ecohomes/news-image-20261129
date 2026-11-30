#!/usr/bin/env python3
"""Entry program for news-image-20261129.

Copies the finished poster (poster.png, drawn in code by render.py and
checked into this repository) to the output directory. No network, no
re-rendering, no fonts needed at grade time: the copy is byte-identical
on every run.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "poster.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
