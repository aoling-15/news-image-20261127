"""Write the entry image for make.fun bounty news-image-20261127.

Reads entry.png.b64 (base64 of the newspaper front page drawn for the
bounty) from this program's own directory, decodes it, and writes the PNG
bytes to $MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png when the
variable is unset). Standard library only; deterministic: two runs write
identical bytes.
"""

import base64
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def main() -> int:
    data = base64.b64decode((HERE / "entry.png.b64").read_text().strip())
    if data[:8] != b"\x89PNG\r\n\x1a\n" or len(data) < 24:
        print("main.py: decoded data is not a PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"
    out_path.write_bytes(data)
    print(
        f"main.py: wrote {out_path} ({len(data)} bytes, {width}x{height})",
        file=sys.stderr,
    )
    if len(data) > MAX_BYTES:
        print(
            f"main.py: warning: {len(data)} bytes exceeds {MAX_BYTES}",
            file=sys.stderr,
        )
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        print(
            f"main.py: warning: {width}x{height} exceeds "
            f"{MAX_WIDTH}x{MAX_HEIGHT}",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
