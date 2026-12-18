#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Writes the entry picture (entry.jpg, 1024x1024, beside this file in the
repository) to entry.png in $MAKEFUN_OUTPUT_DIR (falling back to /output).
The gate accepts a whole PNG or JPEG of at most 1 MiB and 1024x1024.
"""
import os
import shutil
from pathlib import Path

MAX_BYTES = 1_048_576


def main() -> None:
    here = Path(os.path.dirname(os.path.abspath(__file__)))
    src = here / "entry.jpg"
    data = src.read_bytes()
    if not data or len(data) > MAX_BYTES:
        raise ValueError(f"entry image is {len(data)} bytes, max is {MAX_BYTES}")
    if not (data[:2] == b"\xff\xd8" or data[:8] == b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry image is not a JPEG or PNG")
    if data[:2] == b"\xff\xd8" and data[-2:] != b"\xff\xd9":
        raise ValueError("entry JPEG is truncated (no end-of-image marker)")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")
    print(f"wrote entry.png ({len(data)} bytes)")


if __name__ == "__main__":
    main()
