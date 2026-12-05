# Xash3D integration notes

## Engine target

VANGUARD targets Xash3D FWGS. Its `gameinfo.txt` is the game definition read by the engine; it declares the game title, starting map, map spawn entity names, and server game-library path.

## ARM64 library naming

The FWGS library naming documentation specifies that non-x86 targets use the server library name from `gamedll_linux`, with the operating-system and architecture suffix inserted before the extension. For the Android ARM64 target, the intended filename is therefore:

```
game/vanguard/dlls/vanguard_android_arm64.so
```

The current `gameinfo.txt` declares the base name `dlls/vanguard.so`. This is a loader configuration target only: the shared library does not exist yet and must not be treated as a working module.

## SDK and licensing review

The public `FWGS/xash3d-sdk` repository is a Rust rewrite of the game SDK. Its own README says the project is unfinished. GitHub reports LGPL-3.0 and its LICENSE file contains LGPL-3.0 with additional permissions, while the workspace Cargo metadata declares `Unlicense`; that metadata mismatch must be resolved before vendoring or depending on it. Its Half-Life game example is not VANGUARD code and must not be copied into this project.

The older HLSDK headers inspected earlier carry Valve-specific non-commercial restrictions. VANGUARD must not copy those headers or use Half-Life game code without written permission. The next engine-integration task is to verify a compatible, license-clean interface and a minimal original server module before adding any dependency or claiming Xash3D compatibility.

## Current state

- Engine target and ARM64 server-library naming are documented.
- The independent C11 rules core has no engine dependency.
- No server DLL, client DLL, compiled BSP, or playable Xash3D game is present yet.
- The training `.map` is source geometry only; its placeholder textures still need original texture assets and a compatible map compiler.
