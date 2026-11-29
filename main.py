#!/usr/bin/env python3
"""Entrypoint for the make.fun news-image-20261128 bounty.

Copies the entry image that ships beside this file into the output
directory the harness provides, so the run is deterministic: the same
bytes come out every time. Standard library only.

Usage (set by the harness): MAKEFUN_OUTPUT_DIR=/output python3 main.py
"""

import os
import shutil
import sys

MAX_BYTES = 1 * 1024 * 1024
MAX_SIDE = 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print("warning: entry.png is %d bytes, over the 1 MiB limit" % size,
              file=sys.stderr)
    with open(src, "rb") as fh:
        magic = fh.read(8)
    if magic[:4] != b"\x89PNG":
        print("warning: entry.png does not start with a PNG signature",
              file=sys.stderr)

    shutil.copyfile(src, dst)
    print("wrote %s (%d bytes)" % (dst, size))


if __name__ == "__main__":
    main()
