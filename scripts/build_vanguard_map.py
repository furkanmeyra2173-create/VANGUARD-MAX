#!/usr/bin/env python3
"""Generate original indexed GoldSrc texture source BMPs for VANGUARD."""
from pathlib import Path
from PIL import Image
import random

OUT = Path("game/vanguard/textures")
OUT.mkdir(parents=True, exist_ok=True)

PALETTE = []
for i in range(256):
    PALETTE.extend((i, i, i))
PALETTE += [0] * (768 - len(PALETTE))

def make_texture(name: str, base: int, variation: int, seed: int, grid: int = 0) -> None:
    rng = random.Random(seed)
    image = Image.new("P", (64, 64))
    pixels = []
    for y in range(64):
        for x in range(64):
            value = base + rng.randint(-variation, variation)
            if grid and (x % grid == 0 or y % grid == 0):
                value -= 12
            pixels.append(max(0, min(255, value)))
    image.putdata(pixels)
    image.putpalette(PALETTE)
    image.save(OUT / f"{name}.bmp", format="BMP")

make_texture("VANGUARD_FLOOR", 82, 9, 1701, 16)
make_texture("VANGUARD_CONCRETE", 112, 13, 1702, 0)
make_texture("VANGUARD_CEILING", 72, 7, 1703, 32)
print(f"Generated {len(list(OUT.glob('*.bmp')))} indexed textures in {OUT}")
