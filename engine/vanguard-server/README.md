# VANGUARD Xash3D server module

This package is the first VANGUARD-owned server-DLL integration scaffold for Xash3D FWGS. It uses the generic server interface from the Rust Xash3D SDK; it does not copy the SDK's Half-Life game module or its game assets.

## Current implementation
- VANGUARD server description and game-rules registration.
- VANGUARD-owned world entity and minimal player entity.
- Player start and deathmatch spawn entity exports.
- Basic server world cvars.
- No weapons, HUD, client DLL, or online matchmaking are wired into the engine yet.

## Build
The GitHub Actions workflow checks out the upstream SDK at build time, adds this package to its Cargo workspace, and builds a Linux shared-library proof of integration. The SDK is LGPL-3.0 and explicitly unfinished; its license and source must accompany any redistribution of a module that incorporates it.

The Linux artifact is not the Android ARM64 module and is not yet a playable game. Android ARM64 cross-compilation and in-engine loading tests remain separate tasks.
