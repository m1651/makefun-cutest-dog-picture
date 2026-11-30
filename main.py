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
import zlib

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


def validate_png_chunks(path):
    """Walk every chunk of a PNG and check its structure end to end.

    The header check above only looks at the first bytes, so a file that
    starts like a PNG but is cut off halfway, has a corrupted chunk, or
    carries junk after its end would still pass. This walk catches those:
    each chunk's stored CRC must match the CRC of its type plus its data,
    the file must end with a zero-length IEND chunk, and nothing may
    follow that IEND trailer. A non-PNG file is rejected up front on its
    signature, with a plain error instead of a crash.
    """
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file (bad signature)")
    offset = 8
    seen_iend = False
    while offset < len(data):
        # Every chunk is: 4-byte length, 4-byte type, data, 4-byte CRC.
        if offset + 8 > len(data):
            raise ValueError("truncated PNG chunk header")
        length, chunk_type = struct.unpack(">I4s", data[offset:offset + 8])
        end = offset + 8 + length + 4
        if end > len(data):
            raise ValueError(
                "truncated PNG chunk "
                f"{chunk_type.decode('ascii', 'replace')}"
            )
        chunk_data = data[offset + 8:offset + 8 + length]
        stored_crc, = struct.unpack(">I", data[offset + 8 + length:end])
        # CRC covers the chunk type and its data, in that order.
        actual_crc = zlib.crc32(chunk_type)
        actual_crc = zlib.crc32(chunk_data, actual_crc)
        if actual_crc != stored_crc:
            raise ValueError(
                "PNG chunk "
                f"{chunk_type.decode('ascii', 'replace')} has a bad CRC"
            )
        if chunk_type == b"IEND":
            if length != 0:
                raise ValueError("PNG IEND chunk must be empty")
            if end != len(data):
                raise ValueError("trailing data after PNG IEND trailer")
            seen_iend = True
            break
        offset = end
    if not seen_iend:
        raise ValueError("PNG is truncated (missing IEND trailer)")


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
        # Full chunk walk: rejects truncated files, bad CRCs, and any
        # trailing bytes after the IEND trailer.
        validate_png_chunks(source)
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
