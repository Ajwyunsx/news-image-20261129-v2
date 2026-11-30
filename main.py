#!/usr/bin/env python3
"""Deliver the competition entry image.

The artwork is ``entry.png`` next to this file: a 1024x1024 PNG that was rendered
from ``poster.html``. This script's whole job is to put a byte-identical copy of
that image at ``/output/entry.png``.

It uses only the standard library, never touches the network, and never writes
anything non-deterministic: given the same ``entry.png`` it produces the same
bytes every run.

    python3 main.py              # -> /output/entry.png
    python3 main.py --out build  # -> build/entry.png
"""

from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import sys
from pathlib import Path

IMAGE = "entry.png"
DEFAULT_OUT = "/output"


def digest(path: Path) -> str:
    """sha256 of the file at ``path``, read in 1 MiB blocks."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument(
        "--out",
        default=os.environ.get("OUTPUT_DIR", DEFAULT_OUT),
        help=f"directory to write {IMAGE} into (default: {DEFAULT_OUT})",
    )
    args = ap.parse_args(argv)

    src = Path(__file__).resolve().parent / IMAGE
    if not src.is_file():
        print(f"error: {src} is missing", file=sys.stderr)
        return 1

    out = Path(args.out).expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)
    dst = out / IMAGE

    shutil.copyfile(src, dst)

    print(f"image  {dst}")
    print(f"bytes  {dst.stat().st_size}")
    print(f"sha256 {digest(dst)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
