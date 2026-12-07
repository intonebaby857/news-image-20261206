#!/usr/bin/env python3
"""Entry point for the make.fun news-image entry.

Copies the finished cover image (entry.png, sitting next to this file) into
the output directory make.fun provides, so the grader can find it.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    if not SOURCE.is_file():
        raise SystemExit(f"missing source image: {SOURCE}")
    target = Path(out_dir) / "entry.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target)
    if target.stat().st_size != SOURCE.stat().st_size:
        raise SystemExit(
            f"copy incomplete: {target} is {target.stat().st_size} bytes, "
            f"expected {SOURCE.stat().st_size}"
        )
    print("wrote", target)


if __name__ == "__main__":
    main()
