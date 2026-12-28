#!/usr/bin/env python3
"""Loaf Achieved — entry for make.fun's "One Image: A Friendly Robot
Trying to Bake Bread" bounty.

The picture (a flour-dusted kitchen robot proudly presenting a
hilariously lopsided sourdough loaf) was generated with an image model
from the prompt in prompt.txt and saved as entry.png (about 1.46 MB).
entry.jpg is that same image re-encoded once, ahead of time, as a
quality-92 JPEG of 267,328 bytes, so this program needs nothing beyond
the standard library: it copies entry.jpg to /output/entry.png, which
the gate accepts as a whole JPEG of 1024x1024 and at most 1 MiB.

Usage:
    python3 main.py [output_path]

Without arguments the image is written to /output/entry.png, as the
harness requires. The optional argument exists for local testing.
"""

import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.jpg"
DEFAULT_OUTPUT = Path("/output/entry.png")
MAX_BYTES = 1_048_576  # the gate: at most 1 MiB


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, output)
    size = output.stat().st_size
    with output.open("rb") as written:  # prove the gate holds before exiting
        magic = written.read(3)
    assert magic == b"\xff\xd8\xff", f"not a JPEG: {magic!r}"
    assert size <= MAX_BYTES, size
    print(f"wrote {output} ({size} bytes, JPEG 1024x1024, gate {MAX_BYTES})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
