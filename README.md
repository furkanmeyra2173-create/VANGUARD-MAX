# VANGUARD

VANGUARD is an original tactical FPS project targeting the Xash3D FWGS engine.

## Project rules
- Standalone VANGUARD identity and game content.
- Xash3D FWGS is the engine target; no Godot dependency.
- No Half-Life/Valve game assets or runtime content are included.
- The five supplied GoldSrc player models are retained under `assets/models/player/`.
- Android ARM64 is the first runtime target; a dedicated debug launcher APK is being prepared for device validation (not a release game package).

## Current repository contents
- `game/vanguard/`: initial Xash3D game definition and configuration, including the weapon catalog.
- `assets/models/player/`: five supplied MDL player models.
- `scripts/validate_assets.py`: checks GoldSrc MDL headers, weapon/economy configuration, Xash3D gameinfo target, and training map source.
- `src/rules/`: original C11 gameplay rules core for teams, rounds, armor, health, elimination, economy, weapon purchase, firing, reload, and movement.
- `.github/workflows/`: asset validation and native rules-core CI.

## Current build status
The asset CI workflow validates and packages game content. A separate CI workflow compiles and tests the original C11 rules core and uploads a Linux static-library artifact. These are development components, **not yet a playable game or Xash3D DLL**. A minimal Linux Xash3D server module now compiles in CI, but it is not yet a playable FPS. A dedicated Android launcher build is now defined in `.github/workflows/build-vanguard-launcher.yml`. Its first ARM64 APK is a loader test only; client/menu integration, weapon-to-engine wiring, and complete playable-game content remain separate work. The model validator checks the MDL header and declared file length; it does not prove that all model textures or animations are visually correct in-engine.

## Engine integration
See [docs/XASH3D_INTEGRATION.md](docs/XASH3D_INTEGRATION.md) for the compiled Linux server-module status, Android ARM64 naming target, and SDK/license review. The engine's `gameinfo.txt` format and library naming are documented by the upstream project:
- https://github.com/FWGS/xash3d-fwgs/blob/master/Documentation/gameinfo.md
- https://github.com/FWGS/xash3d-fwgs/blob/master/Documentation/extensions/library-naming.md

## License and asset provenance
Before public distribution, confirm redistribution rights for each supplied model and its companion assets. The project does not claim ownership of third-party models.
