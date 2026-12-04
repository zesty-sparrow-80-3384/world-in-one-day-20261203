#!/usr/bin/env python3
"""Entry program for news-image-20261203.

Copies the pre-rendered broadsheet (entry.png, drawn by render_page.py
in this repository) to the output directory as entry.png.
Pure standard library, no network, deterministic bytes: a straight copy.
"""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    # The gate requires a whole PNG of at most 1 MiB: refuse to claim
    # success if the copy is somehow truncated or oversized.
    if dst.stat().st_size != src.stat().st_size or dst.stat().st_size > 1048576:
        raise SystemExit("entry.png failed the size check")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
