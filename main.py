#!/usr/bin/env python3
"""Entry point for "The World on One Day — Friday 4 December 2026".

Copies the rendered newspaper front page (entry.png, bundled in this
repository) into the grader's output directory so the result can be
inspected as an image. Standard library only.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(here), "output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    src_size = os.path.getsize(source)
    dst_size = os.path.getsize(dest)
    if dst_size != src_size or dst_size == 0:
        print(
            "size check failed: source %d bytes, copy %d bytes"
            % (src_size, dst_size),
            file=sys.stderr,
        )
        return 1
    print("wrote", dest, "(%d bytes, matches source)" % dst_size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
