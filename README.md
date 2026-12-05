# VANGUARD

VANGUARD is an original Android-first tactical FPS project targeting the Xash3D FWGS engine.

## Project rules
- Standalone VANGUARD identity and game content.
- Xash3D FWGS is the engine target; no Godot dependency.
- No Half-Life/Valve game assets or runtime content are included.
- The five supplied GoldSrc player models are retained under `assets/models/player/`.
- Android target: ARM64 first.

## Current repository contents
- `game/vanguard/`: initial game configuration.
- `assets/models/player/`: five supplied MDL player models.
- `scripts/validate_assets.py`: checks GoldSrc MDL headers and file integrity.
- `src/rules/`: original C11 gameplay rules core for teams, rounds, health, respawn, and movement.
- `.github/workflows/validate-assets.yml`: validates assets and creates a downloadable game-content artifact.

## Current build status
The asset CI workflow packages the game-content folder. A separate CI workflow compiles and tests the original C11 rules core and uploads a Linux static-library artifact. These are development components, **not yet a playable game or APK**. An engine-compatible adapter/server module, client-side game module, compiled BSP test map, and Android packaging integration are still required. The model validator checks the MDL header and declared file length; it does not prove that all model textures or animations are visually correct in-engine.

## Engine reference
VANGUARD targets Xash3D FWGS. See the upstream engine documentation for Android build requirements:
https://github.com/FWGS/xash3d-fwgs

## License and asset provenance
Before public distribution, confirm redistribution rights for each supplied model and its companion assets. The project does not claim ownership of third-party models.
