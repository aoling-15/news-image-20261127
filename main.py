#!/usr/bin/env python3
"""Decode the stored news poster and write it out as a PNG file.

The poster for 27 November 2026 is kept in this repository as base64
text (entry.png.b64) so the entry stays plain text. This program is the
entrypoint: it decodes that text and writes the PNG bytes to
$MAKEFUN_OUTPUT_DIR/entry.png.
"""

import base64
import os
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) from a PNG image's IHDR chunk."""
    if len(data) < 24 or data[:8] != PNG_SIGNATURE:
        raise ValueError("decoded data does not start with a PNG signature")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    encoded_file = script_dir / "entry.png.b64"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_file = output_dir / "entry.png"

    encoded_text = encoded_file.read_text(encoding="ascii").strip()
    image_bytes = base64.b64decode(encoded_text, validate=True)

    output_dir.mkdir(parents=True, exist_ok=True)
    output_file.write_bytes(image_bytes)

    written_back = output_file.read_bytes()
    if len(written_back) != len(image_bytes):
        raise RuntimeError(
            f"wrote {len(written_back)} bytes, expected {len(image_bytes)}"
        )

    width, height = read_png_size(image_bytes)
    print(f"wrote {len(image_bytes)} bytes to {output_file} ({width}x{height})")
    if len(image_bytes) > MAX_BYTES:
        print(f"warning: output is larger than 1 MiB ({len(image_bytes)} bytes)")
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"warning: output is larger than {MAX_SIDE}x{MAX_SIDE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
