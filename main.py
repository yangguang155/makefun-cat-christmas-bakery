#!/usr/bin/env python3
"""Deliver the cat-bakery picture for the make.fun bounty.

The night baker has been caught: chef hat on, piping bag in paw, a
gingerbread cookie in its mouth and flour paw prints across the
counter. This script verifies the bundled picture is a 1024x1024 PNG
under 1 MiB, then copies it to entry.png in the output directory
($MAKEFUN_OUTPUT_DIR, else /output, else the current directory).
Standard library only, no network.
Editor note (2026-12-26): picture unchanged; size and dimensions
re-verified offline before submission. The copy is byte-identical
to the bundled entry.png, so no recompression can blur the cat.
Third pass: the dimension check reads only the PNG header, so it
stays fast and never decodes the whole picture.
"""

import os
import shutil
import struct

EXPECTED = (1024, 1024)
SIZE_LIMIT = 1024 * 1024


def png_size(path):
    with open(path, "rb") as handle:
        head = handle.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png: not a PNG file")
    return struct.unpack(">II", head[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if png_size(source) != EXPECTED:
        raise SystemExit("entry.png: expected 1024x1024")
    if os.path.getsize(source) >= SIZE_LIMIT:
        raise SystemExit("entry.png: expected under 1 MiB")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.getcwd()
    target = os.path.join(folder, "entry.png")
    if os.path.abspath(source) != os.path.abspath(target):
        shutil.copyfile(source, target)
    print(target)


if __name__ == "__main__":
    main()
