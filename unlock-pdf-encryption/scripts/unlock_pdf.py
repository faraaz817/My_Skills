#!/usr/bin/env python3
"""Create upload-safe PDF copies without encryption (originals unchanged)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def unlock_one(src: Path) -> Path:
    try:
        import pikepdf
    except ImportError:
        sys.exit("pikepdf is required. Install with: pip install pikepdf")

    if not src.is_file():
        sys.exit(f"Not found: {src}")

    out_dir = src.parent / "unlocked"
    out_dir.mkdir(exist_ok=True)
    dst = out_dir / src.name

    with pikepdf.open(src, password="") as pdf:
        if "/AcroForm" in pdf.Root:
            try:
                del pdf.Root.AcroForm
            except Exception:
                pass
        pdf.save(dst, encryption=False)

    with pikepdf.open(dst) as check:
        if check.is_encrypted:
            sys.exit(f"Still encrypted after save: {dst}")

    data = dst.read_bytes()
    if b"/Encrypt" in data:
        # Rare: leftover string in content; warn but keep file if pikepdf says not encrypted
        print(f"WARN: /Encrypt string still present in bytes: {dst}", file=sys.stderr)

    print(f"OK\t{src}\t->\t{dst}\t({dst.stat().st_size} bytes)")
    return dst


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Remove PDF restriction encryption for portal uploads."
    )
    parser.add_argument(
        "pdfs",
        nargs="+",
        type=Path,
        help="PDF file(s) to unlock",
    )
    args = parser.parse_args()
    for pdf in args.pdfs:
        unlock_one(pdf.resolve())


if __name__ == "__main__":
    main()
