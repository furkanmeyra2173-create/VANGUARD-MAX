# VANGUARD rules core

This is an original, engine-independent C11 gameplay component for VANGUARD.

## Implemented behavior
- Ten player slots, split into two teams of up to five.
- Lobby, freeze-time, live-round, and round-ended phases.
- Round start requires at least one connected player on each team.
- Every connected team member starts with full health and armor.
- Health, armor absorption, death, respawn, team scores, and walk/sprint speed.
- Initial sidearm with a 12-round magazine and 48 reserve rounds.
- Original weapon definitions for sidearm, assault rifle, SMG, and shotgun, including price, damage, magazine size, reserve ammunition, fire interval, and reload duration.
- Buying is restricted to freeze time; purchases deduct money and replace the active weapon.
- Fire-rate limiting, empty-magazine handling, timed reload, and reserve-ammo accounting.
- Round-end money awards: 3000 for winners and 1900 for the losing team, capped at 16000.
- Automatic round win when one team has no living players and the opposing team has at least one.

## Build and tests
GitHub Actions compiles the C11 static library with warnings treated as errors and runs unit tests. The Linux static-library artifact is a development component, not a playable game or Xash3D DLL. Tests cover team/round transitions, weapon purchase, fire rate, ammunition, reload timing, armor absorption, lethal damage, elimination wins, round economy, and movement speed.

## Important boundary
This library is not yet an Xash3D game DLL. It does not export the engine's server/client entry points. The separate Rust Xash3D SDK rewrite uses LGPL-3.0 and is explicitly unfinished by its maintainer. Its generic server API can be evaluated for a clean integration path, but no Half-Life game source or assets are to be copied into VANGUARD. The exact module integration still requires a minimal VANGUARD-owned player/world implementation and engine-side validation.

The gameplay configuration remains a design baseline; the values become active only where implemented in this C rules core or a future engine adapter.
