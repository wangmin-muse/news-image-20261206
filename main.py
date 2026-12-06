#!/usr/bin/env python3
"""Entry program for news-image-20261206: copy the front page image
built by build.py to the grader's output directory."""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
DST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)

size = os.path.getsize(DST)
if size > 1048576:
    print(f"entry.png is {size} bytes, over the 1 MiB cap", file=sys.stderr)
    sys.exit(1)
print(f"wrote {DST} ({size} bytes)")
