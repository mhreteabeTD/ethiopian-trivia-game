#!/usr/bin/env python3
"""Split-face mashup generator using Pillow.

Usage:
  python games/mashup/generator.py left.jpg right.jpg output.jpg
"""

from __future__ import annotations

import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Install Pillow: pip install Pillow", file=sys.stderr)
    sys.exit(1)

SIZE = 400
HALF = SIZE // 2


def center_crop_square(img: Image.Image, size: int) -> Image.Image:
    w, h = img.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    cropped = img.crop((left, top, left + side, top + side))
    return cropped.resize((size, size), Image.Resampling.LANCZOS)


def make_mashup(left_path: Path, right_path: Path, out_path: Path) -> None:
    left = Image.open(left_path).convert("RGB")
    right = Image.open(right_path).convert("RGB")
    left_sq = center_crop_square(left, SIZE)
    right_sq = center_crop_square(right, SIZE)

    mashup = Image.new("RGB", (SIZE, SIZE))
    mashup.paste(left_sq.crop((0, 0, HALF, SIZE)), (0, 0))
    mashup.paste(right_sq.crop((HALF, 0, SIZE, SIZE)), (HALF, 0))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    mashup.save(out_path, quality=90)
    print(f"Saved {out_path} ({SIZE}x{SIZE})")


def main() -> None:
    if len(sys.argv) != 4:
        print(__doc__, file=sys.stderr)
        sys.exit(1)
    left_path = Path(sys.argv[1])
    right_path = Path(sys.argv[2])
    out_path = Path(sys.argv[3])
    if not left_path.exists() or not right_path.exists():
        print("Input image(s) not found.", file=sys.stderr)
        sys.exit(1)
    make_mashup(left_path, right_path, out_path)


if __name__ == "__main__":
    main()
