#!/usr/bin/env python3
"""Entrypoint for news-image-20261205.

Copies the pre-rendered entry.png (shipped in this repository, produced
by render.py) to $MAKEFUN_OUTPUT_DIR/entry.png.

This is deliberately a pure copier: the grader runs the entry with cwd=/
on a read-only /bot, so re-rendering here would fail with PermissionError
(ni-20261203 round 1 lesson). To rebuild the image, run render.py locally.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    if not SRC.is_file():
        print(f"missing {SRC}", file=sys.stderr)
        return 2
    dest = Path(out_dir) / "entry.png"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, dest)
    os.chmod(dest, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
