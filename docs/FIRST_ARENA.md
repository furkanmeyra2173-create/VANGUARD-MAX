# First playable arena — source specification

`maps/vanguard_test.map` is an original greybox room source for the first VANGUARD training arena.

## Layout
- Enclosed rectangular training room.
- Player spawn at the center.
- Single overhead light.
- Simple concrete/floor/ceiling texture identifiers intended for VANGUARD-owned WAD assets.

## Current limitation
This is a MAP source file, not a compiled BSP. It cannot be launched in Xash3D until compiled with a compatible QBSP tool and paired with the required texture WAD and original VANGUARD game DLL. The texture names are placeholders at this stage.
