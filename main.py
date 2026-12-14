#!/usr/bin/env python3
"""Loaf Achieved: write the entry image to the output directory.

The picture: a tiny earnest kitchen robot, dusted in flour from a toppled
sack, one glowing eye squinting with pride as both arms hoist a board
holding a hilariously lopsided sourdough loaf -- one side puffed huge and
golden, the other sagging flat over the board's edge.

The image ships in this repository as loaf.jpg (1024x1024 JPEG). This
program copies its bytes, unchanged and deterministically, to
<output>/entry.png. The gate accepts a whole PNG or JPEG at that path.
Only the Python standard library is used, and the output directory
itself is never removed.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "loaf.jpg"


def output_dir() -> Path:
    """Where the grader expects the entry, honouring the kit's env vars."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    if Path("/output").is_dir() or os.access("/", os.W_OK):
        return Path("/output")
    return HERE / "out"


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Read (width, height) from a JPEG's start-of-frame segment."""
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            break
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[i + 5:i + 7], "big")
            width = int.from_bytes(data[i + 7:i + 9], "big")
            return width, height
        length = int.from_bytes(data[i + 2:i + 4], "big")
        i += 2 + length
    return 0, 0


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing entry image: {SOURCE}", file=sys.stderr)
        return 1
    data = SOURCE.read_bytes()
    if not data.startswith(b"\xff\xd8") or not data.rstrip().endswith(b"\xff\xd9"):
        print("entry image is not a whole JPEG", file=sys.stderr)
        return 1
    if len(data) > 1_048_576:
        print("entry image exceeds 1 MiB", file=sys.stderr)
        return 1
    width, height = jpeg_size(data)
    if (width, height) != (1024, 1024):
        print(f"entry image is {width}x{height}, expected 1024x1024",
              file=sys.stderr)
        return 1

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.png"
    # Write via a temp file in the same directory, then rename, so a
    # populated output directory ends up with exactly the same bytes.
    tmp = out / ".entry.png.tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, target)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
