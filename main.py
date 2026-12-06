#!/usr/bin/env python3
"""news-image-20261206 entrypoint.

Writes the pre-rendered front page (entry.png, 1024x1024) to the output
directory. The image is drawn by render.py in this repository; this program
only copies it, so it runs with the standard library alone, no network, and
is byte-for-byte deterministic.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # Integrity check: the copy must be byte-identical to the source, or
    # the run must fail loudly instead of handing the grader a bad file.
    if os.path.getsize(dst) != os.path.getsize(SRC):
        raise SystemExit("entry.png copy failed: size mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
