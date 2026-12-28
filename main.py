#!/usr/bin/env python3
"""Loaf Achieved — entry for make.fun's "One Image: A Friendly Robot
Trying to Bake Bread" bounty.

The picture itself (entry.png, a flour-dusted kitchen robot proudly
presenting a hilariously lopsided sourdough loaf) was generated with an
image model from the prompt in prompt.txt. This program's job is the
delivery gate: write one whole 1024x1024 image of at most 1 MiB to
/output/entry.png. The source PNG is about 1.46 MB, so it is re-encoded
as a quality-92 JPEG (about 267 KB) with no visible loss at judging size.

Usage:
    python3 main.py [output_path]

Without arguments the image is written to /output/entry.png, as the
harness requires. The optional argument exists for local testing.
"""

import sys
from pathlib import Path

from PIL import Image

SOURCE = Path(__file__).resolve().parent / "entry.png"
DEFAULT_OUTPUT = Path("/output/entry.png")
SIZE = (1024, 1024)
MAX_BYTES = 1_048_576  # the gate: at most 1 MiB
QUALITIES = (92, 88, 84, 80)  # step down only if a quality busts the gate


def encode(frame: Image.Image, output: Path) -> int:
    """Save frame as JPEG, lowering quality until it fits the gate."""
    for quality in QUALITIES:
        frame.save(output, format="JPEG", quality=quality, optimize=True)
        size = output.stat().st_size
        if size <= MAX_BYTES:
            return size
    raise RuntimeError(f"could not fit {output} under {MAX_BYTES} bytes")


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    with Image.open(SOURCE) as image:
        frame = image.convert("RGB")
        if frame.size != SIZE:
            frame = frame.resize(SIZE, Image.LANCZOS)
        output.parent.mkdir(parents=True, exist_ok=True)
        size = encode(frame, output)
    with Image.open(output) as check:  # prove the gate holds before exiting
        assert check.size == SIZE, check.size
        assert size <= MAX_BYTES, size
    print(f"wrote {output} ({size} bytes, {SIZE[0]}x{SIZE[1]}, gate {MAX_BYTES})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
