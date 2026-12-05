# VANGUARD

VANGUARD is a new, independent Android tactical FPS project built on **Xash3D FWGS**.

## Non-negotiable project rules
- Xash3D FWGS only; no Godot.
- Android ARM64 is the first target.
- This repository is the sole project source. No code or project structure is carried over from any earlier game project.
- No Half-Life or other Valve game files, maps, textures, sounds, menus, or runtime dependency.
- Use only assets supplied for VANGUARD or assets whose licenses permit the intended use.
- The five GoldSrc player `.mdl` files currently in `assets/models/player/` are retained as requested model assets. They have not yet been validated in-game.

## Current structure
- `assets/models/player/`: supplied player models (GIGN, GSG-9, SAS, Terrorist, Urban).
- `game/vanguard/`: VANGUARD game data and configuration.
- `docs/`: technical decisions and build notes.

## Development roadmap
1. Establish the standalone Xash3D Android build and VANGUARD game directory.
2. Verify each supplied player model and its animation/texture dependencies.
3. Create a minimal original test map and spawn system.
4. Build the original VANGUARD interface and 3D hangar lobby.
5. Implement first-person controls, weapons, animations, bots, and combat.
6. Add maps and game modes.
7. Add online 5v5 infrastructure after offline gameplay is stable.
8. Brand, optimize, test, and package the Android APK.

## Current status
The repository is a clean VANGUARD project foundation. The included models are present as assets, but no playable build or finished lobby exists yet.