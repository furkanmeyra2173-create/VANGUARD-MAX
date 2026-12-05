# VANGUARD technical baseline

## Engine
Xash3D FWGS, Android ARM64 target. Godot is not part of this project.

## Independence
VANGUARD must ship its own game data. Do not copy Half-Life/Valve maps, WADs, sounds, sprites, menus, or game DLLs. The engine runtime may be Xash3D, but the game content and game code must be VANGUARD-owned or properly licensed.

## Model handling
The player MDL files under assets/models/player are retained as the user-requested assets. Before using them in a map or lobby, verify:
- MDL version and compatibility with the selected Xash3D build.
- Required companion textures, sequences, and attachments.
- Correct model scale/orientation and animation availability.
- Redistribution and commercial-use license.

## Implementation order
1. Establish an Android Xash3D build that launches the VANGUARD game directory.
2. Add a VANGUARD-owned server/client game module; do not assume the engine's default menu is the game.
3. Create and test an original minimal map and player spawn.
4. Verify the supplied MDL models in-game.
5. Implement the 3D lobby, HUD, controls, weapons, bots, and modes.
6. Add online multiplayer only after offline gameplay works.

## Current limitations
This repository currently contains configuration scaffolding and model assets only. It does not yet contain a compiled game DLL, BSP map, Android APK, login system, or playable lobby.
