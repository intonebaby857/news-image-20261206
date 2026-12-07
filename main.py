#!/usr/bin/env python3
"""Sum up 6 December's world news in one image — make.fun entry program (v2).

Copies the pre-drawn front page (entry.png, in this repository) to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Stdlib only. No network, no randomness: the file is copied byte-for-byte
with shutil.copyfile, never re-encoded, so two runs write identical bytes.
If MAKEFUN_OUTPUT_DIR names a file ending in .png it is used as-is,
otherwise entry.png is written inside that directory.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        dest = out if out.endswith(".png") else os.path.join(out, "entry.png")
    else:
        dest = "/output/entry.png"
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dest)
    print(dest)


if __name__ == "__main__":
    sys.exit(main())
