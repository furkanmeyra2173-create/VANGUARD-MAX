# Launcher CI trigger: SDK setup no longer requests the obsolete tools package.
#!/usr/bin/env python3
"""Apply the VANGUARD-specific overlay to the upstream Xash3D Android launcher."""
# Keep launcher modifications isolated from upstream source until CI checkout.
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
gradle = root / "app/build.gradle.kts"
game = root / "app/src/main/java/su/xash/engine/model/Game.kt"
strings = root / "app/src/main/res/values/strings.xml"
activity = root / "app/src/main/java/su/xash/engine/XashActivity.java"

for path in (gradle, game, strings, activity):
    if not path.is_file():
        raise SystemExit(f"Required upstream launcher file missing: {path}")

g = gradle.read_text()
old_abis = 'abiFilters("armeabi-v7a", "arm64-v8a", "x86", "x86_64")'
if old_abis in g:
    g = g.replace(old_abis, 'abiFilters("arm64-v8a")', 1)
elif 'abiFilters("arm64-v8a")' not in g:
    raise SystemExit("Could not locate expected ABI filter declaration in app/build.gradle.kts")
if "useLegacyPackaging = true" not in g:
    raise SystemExit("Xash3D Android APK must enable jniLibs.useLegacyPackaging = true")
gradle.write_text(g)

x = activity.read_text()
if 'nativeSetenv("XASH3D_GAMELIBDIR", gamelibdir)' not in x:
    raise SystemExit("Upstream XashActivity does not pass XASH3D_GAMELIBDIR to native engine")

s = game.read_text()
needle = 'putExtra("gamedir", basedir.name)'
injected = needle + '\n            putExtra("gamelibdir", ctx.applicationInfo.nativeLibraryDir)'
if 'putExtra("gamelibdir", ctx.applicationInfo.nativeLibraryDir)' not in s:
    if needle not in s:
        raise SystemExit("Could not find Game.startEngine gamedir intent extra")
    s = s.replace(needle, injected, 1)
game.write_text(s)

t = strings.read_text()
t = t.replace('<string name="app_name" translatable="false">Xash3D FWGS</string>',
              '<string name="app_name" translatable="false">VANGUARD</string>')
t = t.replace("Welcome to Xash3D FWGS!", "Welcome to VANGUARD!")
strings.write_text(t)

print("VANGUARD launcher overlay applied")
print("ABI: arm64-v8a (first device-validation build)")
print("Game library directory: ApplicationInfo.nativeLibraryDir")
print("Legacy JNI library packaging: verified")
