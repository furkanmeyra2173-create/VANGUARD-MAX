# VANGUARD

Independent Android tactical FPS built on **Xash3D FWGS**.

## Project rules
- Engine: Xash3D FWGS (GoldSrc-compatible).
- Target: Android ARM64 first.
- No Godot.
- No Half-Life/Valve game content or runtime dependency.
- Reuse the previously supplied GoldSrc `.mdl` assets where their licenses permit.
- Keep source asset attribution and license records alongside imported assets.

## Legacy assets to import
The previous ANON-STRIKE repository contains these player models:
- `terror/terror.mdl`
- `gign/gign.mdl`
- `gsg9/gsg9.mdl`
- `sas/sas.mdl`
- `urban/urban.mdl`

The previous repository also contains `ak-47-dark-lord.zip`, which will be preserved as a source archive and inspected before its contents are integrated.

## Roadmap
1. Import and inventory the legacy MDL assets; record formats, dependencies, and licenses.
2. Establish an independent VANGUARD game directory and minimal Xash3D launch configuration.
3. Build a small test map and verify model rendering/animations on Android.
4. Implement the 3D hangar lobby and operator presentation.
5. Add first-person movement, weapon viewmodels, firing, reload, and bots.
6. Add modes/maps, then online multiplayer.
7. Integrate the branded Android shell and produce a tested APK.

## Current status
The repository is being initialized. Imported models are not considered verified in-game until tested on the target Android device.
