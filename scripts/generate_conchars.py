#!/usr/bin/env python3
"""Generate VANGUARD's original Quake-format console character atlas.

Xash3D FWGS requires an extensionless gfx/conchars file containing exactly
128x128 indexed pixels (16,384 bytes). This script creates a clean, original
monochrome atlas; it does not copy Half-Life/Valve assets.
"""
from pathlib import Path
import hashlib

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "game" / "vanguard" / "gfx" / "conchars"
SIZE = 128
CELL = 8
WHITE_INDEX = 15


def main() -> None:
    font = ImageFont.load_default(size=8)
    mask = Image.new("L", (SIZE, SIZE), 0)
    draw = ImageDraw.Draw(mask)

    # Quake/Xash console atlas: 16 columns x 16 rows, one 8x8 cell per byte.
    for code in range(32, 256):
        if code == 127:
            continue
        x = (code & 15) * CELL
        y = (code >> 4) * CELL
        char = chr(code)
        try:
            bbox = draw.textbbox((0, 0), char, font=font)
        except (UnicodeEncodeError, ValueError):
            char = "?"
            bbox = draw.textbbox((0, 0), char, font=font)

        width = max(1, bbox[2] - bbox[0])
        height = max(1, bbox[3] - bbox[1])
        px = x + max(0, (CELL - width) // 2 - bbox[0])
        py = y + max(0, (CELL - height) // 2 - bbox[1])
        draw.text((px, py), char, fill=255, font=font)

    # Pixel 0 is transparent in Quake's console texture. Glyph pixels use
    # palette index 15 (light foreground), all antialiasing is thresholded.
    pixels = bytes(WHITE_INDEX if value >= 96 else 0 for value in mask.tobytes())
    if len(pixels) != 16384:
        raise SystemExit(f"Unexpected conchars size: {len(pixels)}")
    if set(pixels) != {0, WHITE_INDEX}:
        raise SystemExit("Generated conchars has unexpected palette indices")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(pixels)
    digest = hashlib.sha256(pixels).hexdigest()
    print(f"Generated {OUTPUT.relative_to(ROOT)}: {len(pixels)} bytes, SHA-256 {digest}")


if __name__ == "__main__":
    main()
