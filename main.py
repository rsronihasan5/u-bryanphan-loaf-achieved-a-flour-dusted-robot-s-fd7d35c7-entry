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
