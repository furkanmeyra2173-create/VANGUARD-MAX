# VANGUARD Android launcher integration

## Purpose

This is a device-test launcher based on the upstream FWGS Xash3D Android launcher. It embeds the VANGUARD Android server module in the APK and passes the app's unpacked native-library directory to Xash3D as `XASH3D_GAMELIBDIR`.

The first test build is ARM64 only. It is not a finished game or a promise of universal Android compatibility.

## Verified upstream integration points

- The upstream Android `XashActivity` reads the `gamelibdir` Intent extra and calls `nativeSetenv("XASH3D_GAMELIBDIR", gamelibdir)`.
- The upstream Android engine's `ANDROID_LoadLibrary` first tries `<XASH3D_GAMELIBDIR>/<library basename>` with `dlopen`.
- Xash3D's library-naming documentation requires Android game libraries to use the `lib` prefix and recommends Gradle `jniLibs.useLegacyPackaging = true`.
- The launcher overlay passes `applicationInfo.nativeLibraryDir` as `gamelibdir`, keeps legacy packaging enabled, and embeds `libvanguard_android_arm64.so` under `jniLibs/arm64-v8a/`.

Upstream references:
- https://github.com/FWGS/xash3d-android-project
- https://github.com/FWGS/xash3d-fwgs/blob/master/engine/platform/android/lib_android.c
- https://github.com/FWGS/xash3d-fwgs/blob/master/Documentation/extensions/library-naming.md

## Build

GitHub Actions workflow: `.github/workflows/build-vanguard-launcher.yml`.

It checks out the upstream Android launcher at its `gradle` branch with submodules, builds the VANGUARD Rust server module for `aarch64-linux-android`, verifies the ELF architecture and required exports, applies the launcher overlay, builds the debug APK, and verifies that the exact module is embedded in the APK.

## Device test

1. Download the `vanguard-launcher-android-arm64-debug` artifact from a successful Actions run.
2. Install the debug APK on an ARM64 Android device.
3. Keep the existing VANGUARD game-content directory available to the Xash3D launcher. Select the parent folder that contains the `vanguard/` game directory when the launcher asks for the games folder.
4. Launch VANGUARD from the game list.
5. Check the Xash3D log for both `trying APK path` and `loaded from APK path`. A successful APK build alone does not prove that the engine loaded the module.

## Current limitations

- The first launcher test is ARM64 only.
- It does not yet include all game content in the APK; the existing VANGUARD content folder remains separate.
- A successful CI build verifies compilation and APK packaging, not runtime loading on a physical device.
- Additional ABIs and Android versions must be built and tested separately before claiming compatibility.
