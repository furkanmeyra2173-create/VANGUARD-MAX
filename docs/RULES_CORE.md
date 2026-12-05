# VANGUARD rules core

This is the first original native gameplay component in VANGUARD.

## Included behavior
- Ten player slots, split into two teams of up to five.
- Lobby, freeze-time, live-round, and round-ended phases.
- Round start requires at least one connected player on each team.
- Health, death, respawn, team scores, and walk/sprint speed rules.
- C API so a future engine adapter can call the rules without depending on a UI.

## Build and tests
GitHub Actions compiles the C11 static library with warnings treated as errors and runs unit tests. The resulting `libvanguard_rules.a` is a Linux CI artifact for now.

## Important boundary
This library is not an Xash3D game DLL. It does not export the GoldSrc server/client entry points and cannot yet be loaded by Xash3D. The Xash3D/GoldSrc game interface headers inspected for this project contain Valve LLC restrictions. Do not copy those headers or use Valve/HLSDK code in VANGUARD without written permission. A legally compatible interface/SDK or a separately reviewed clean-room ABI implementation is still required for the engine adapter.

The gameplay configuration remains the source of intended design values; this core currently implements the initial round, team, health, and movement subset in C.
