#!/usr/bin/env python3
"""Render the entry for make.fun competition news-image-20261129.

The artwork is the committed file ``entry.png`` (1024x1024). This entry point is
stdlib-only and deterministic: it copies that file byte for byte to
``/output/entry.png``, creating ``/output`` if it does not exist. Running it any
number of times produces identical bytes.

Usage:
    python3 main.py                 # writes /output/entry.png
    python3 main.py --out DIR       # writes DIR/entry.png instead
"""

from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
DEFAULT_OUT_DIR = "/output"


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Copy entry.png to the output directory.")
    parser.add_argument(
        "--out",
        default=os.environ.get("OUTPUT_DIR", DEFAULT_OUT_DIR),
        help="output directory (default: /output, or the OUTPUT_DIR environment variable)",
    )
    args = parser.parse_args(argv)

    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    if not source.is_file():
        print(f"error: {source} not found", file=sys.stderr)
        return 1

    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / SOURCE_NAME

    shutil.copyfile(source, target)

    size = target.stat().st_size
    print(f"wrote {target}")
    print(f"bytes   {size}")
    print(f"sha256  {sha256_of(target)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
