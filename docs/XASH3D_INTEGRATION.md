# Xash3D integration notes

## Engine target

VANGUARD targets Xash3D FWGS. Its `gameinfo.txt` declares the game title, starting map, map spawn entity names, and server game-library path.

## Server module proof of integration

The repository now contains an original VANGUARD server-module scaffold in `engine/vanguard-server/`. It defines a VANGUARD server description, registers a VANGUARD game-rules object, supplies VANGUARD-owned world/player entity types, and exports player-start entities. Player spawning looks for the map's `info_player_start` entity.

GitHub Actions successfully compiled this module as a Linux shared library using the Rust Xash3D SDK. The workflow renames Cargo's `libvanguard.so` output to the engine-facing `vanguard.so` filename and uploads it as `vanguard-xash3d-server-linux`.

This is a server-DLL integration proof, not a playable FPS yet. The player implementation is deliberately minimal: no weapon entities, hit traces, HUD, client/menu DLL, bots, or networking have been connected. The Linux module cannot be loaded by the Android ARM64 engine.

## Android ARM64 module naming

The Xash3D FWGS library naming documentation specifies that non-x86 targets use the server library name from `gamedll_linux`, with the operating-system and architecture suffix inserted before the extension. For the Android ARM64 target, the intended filename is therefore:

```
game/vanguard/dlls/vanguard_android_arm64.so
```

The current `gameinfo.txt` declares the base name `dlls/vanguard.so`. The repository now defines a VANGUARD Android launcher build that embeds the ARM64 server module in the launcher APK and passes the app's native library directory through `XASH3D_GAMELIBDIR`. The workflow still needs a successful CI run and physical-device runtime test before this path can be considered verified.

## SDK source and license

The build uses the public `numas13/xash3d-sdk` repository at the pinned revision `cf309cb777f70b1acb6b0d01382655a814fd39ff`. The SDK's README describes it as a hobby rewrite that is unfinished. Its license is LGPL-3.0 with additional permissions. The build workflow pins the exact revision so a later upstream change cannot silently alter the build.

VANGUARD does not copy the SDK's Half-Life game module, Half-Life game rules, or Half-Life game assets. The VANGUARD server source defines its own minimal world, player, and game-rules types. Before redistributing a combined module, follow the SDK's license requirements and include the corresponding license and source notices.

## Training map

`vanguard_test.map` is source geometry only. It has not been compiled to BSP. Its placeholder texture names still need original VANGUARD textures and a compatible map compiler.

## Current limitations

- Linux server module builds successfully in CI.
- Android ARM64 launcher workflow has been added; successful build and runtime load remain unverified.
- Client DLL and custom HUD/menu are not implemented.
- Weapon configuration and C rules are implemented and tested independently, but are not yet wired to engine traces or player entities.
- No playable 3D lobby, bots, or online 5v5 match is present yet.
