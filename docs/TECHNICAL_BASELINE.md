# VANGUARD development baseline

## Engine and platform
- Engine: Xash3D FWGS
- First target: Android ARM64
- Game directory: `vanguard`
- No Half-Life/Valve content is bundled or required by this repository.

## Current milestone: asset pipeline
1. Keep the five supplied player MDLs in the repository.
2. Validate GoldSrc MDL magic (`IDST`), supported version, and declared length in CI.
3. Package the validated content folder as a GitHub Actions artifact.

## Required next milestones
1. Inspect model companion textures, bodygroups, sequences, and animation behavior in Xash3D.
2. Implement original VANGUARD server and client game modules against the Xash3D/GoldSrc game API. Do not ship stock Half-Life gameplay code.
3. Create an original BSP test map and required WAD/material assets.
4. Integrate the game modules and content into an Android ARM64 build.
5. Test on-device before calling the result playable.

## Important limitations
The current repository is a content/configuration foundation, not a playable game. `gameinfo.txt` references `vanguard_test`, but that BSP map does not exist yet. The CI package is not an APK.
