#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry.

Validates the bundled AI-generated dog picture (entry.png) against the
competition gate -- a whole PNG, at most 1 MiB (1,048,576 bytes) and at most
1024 by 1024 pixels -- then copies it unchanged to the output directory.

Standard library only; no network access.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(path):
    """Parse width and height from a PNG file's IHDR chunk.

    Reads only the 8-byte signature and the IHDR chunk header; no image
    library is needed.
    """
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file (bad signature)")
    # After the 8-byte signature: 4-byte chunk length, 4-byte chunk type
    # ("IHDR"), then width and height as big-endian 32-bit integers.
    length, chunk_type = struct.unpack(">I4s", header[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("not a PNG file (missing IHDR chunk)")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print(
            f"error: entry.png is {size} bytes, over the 1 MiB limit",
            file=sys.stderr,
        )
        return 1

    try:
        width, height = read_png_dimensions(source)
    except (OSError, ValueError) as exc:
        print(f"error: entry.png failed validation: {exc}", file=sys.stderr)
        return 1

    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print(
            f"error: entry.png is {width}x{height}, over the 1024x1024 limit",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)

    print(f"entry.png: {width}x{height}, {size} bytes")
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
