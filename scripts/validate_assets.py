#!/usr/bin/env python3
"""Validate VANGUARD GoldSrc MDL assets and original game configuration."""
from pathlib import Path
import json
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_ROOT = ROOT / "assets" / "models" / "player"
RUNTIME_ROOT = ROOT / "game" / "vanguard"
EXPECTED = {
    "gign/gign.mdl",
    "gsg9/gsg9.mdl",
    "sas/sas.mdl",
    "terror/terror.mdl",
    "urban/urban.mdl",
}
MAGIC = b"IDST"
SUPPORTED_VERSIONS = {10}
EXPECTED_DELTA_STRUCTS = {
    "clientdata_t",
    "entity_state_t",
    "entity_state_player_t",
    "custom_entity_state_t",
    "usercmd_t",
    "weapon_data_t",
    "event_t",
}
EXPECTED_WEAPONS = {
    "sidearm": (0, 24, 12, 48, 350, 1500),
    "rifle": (2700, 34, 30, 90, 95, 2300),
    "smg": (1700, 24, 30, 120, 75, 2100),
    "shotgun": (2000, 64, 8, 32, 800, 2500),
}

def validate_models(failures):
    found = set()
    for path in sorted(MODEL_ROOT.rglob("*.mdl")):
        rel = path.relative_to(MODEL_ROOT).as_posix()
        found.add(rel)
        data = path.read_bytes()
        if len(data) < 244:
            failures.append(f"{rel}: file is too small to be a studio model ({len(data)} bytes)")
            continue
        if data[:4] != MAGIC:
            failures.append(f"{rel}: invalid studio header {data[:4]!r}, expected IDST")
            continue
        version = struct.unpack_from("<i", data, 4)[0]
        if version not in SUPPORTED_VERSIONS:
            failures.append(f"{rel}: unsupported MDL version {version}")
            continue
        declared_name = data[8:72].split(b"\0", 1)[0].decode("ascii", "replace")
        declared_length = struct.unpack_from("<i", data, 72)[0]
        if declared_length <= 0 or declared_length > len(data):
            failures.append(f"{rel}: invalid declared model length {declared_length} (actual {len(data)})")
            continue
        print(f"OK model {rel}: v{version}, {len(data)} bytes, name='{declared_name}'")
    for rel in sorted(EXPECTED - found):
        failures.append(f"missing required model: {rel}")
    return found

def validate_gameplay(failures, models):
    path = ROOT / "game/vanguard/config/gameplay.json"
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
        assert config["game"] == "VANGUARD"
        assert config["team_size"] == 5
        assert config["round"]["round_time_seconds"] > 0
        assert config["round"]["starting_money"] == 800
        weapons = config["weapons"]["catalog"]
        actual = {
            item["id"]: (
                item["price"], item["damage"], item["magazine"],
                item["reserve_ammo"], item["fire_interval_ms"], item["reload_time_ms"]
            )
            for item in weapons
        }
        if actual != EXPECTED_WEAPONS:
            failures.append(f"weapon catalog mismatch: expected {EXPECTED_WEAPONS}, found {actual}")
        if config["weapons"]["starting_weapon"] != "sidearm":
            failures.append("weapon catalog: starting weapon must be sidearm")
        for team in config["teams"]:
            model_rel = team["model"].removeprefix("models/player/")
            if model_rel not in models:
                failures.append(f"team {team['id']} references missing model asset {team['model']}")
            runtime_model = RUNTIME_ROOT / team["model"]
            if (RUNTIME_ROOT / "models/player").exists() and not runtime_model.is_file():
                failures.append(f"runtime model is not staged at {runtime_model.relative_to(ROOT)}")
        print("OK gameplay config: round economy, weapon catalog, and team model paths valid")
    except (OSError, ValueError, KeyError, TypeError, AssertionError) as exc:
        failures.append(f"invalid gameplay config: {exc}")

def validate_gameinfo(failures):
    path = ROOT / "game/vanguard/gameinfo.txt"
    try:
        values = {}
        for raw_line in path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("//"):
                continue
            key, _, value = line.partition(" ")
            values[key] = value.strip().strip('"')
        expected = {
            "title": "VANGUARD",
            "startmap": "vanguard_test",
            "gamedll_linux": "dlls/vanguard.so",
            "gamemode": "vanguard",
        }
        for key, value in expected.items():
            if values.get(key) != value:
                failures.append(f"gameinfo.txt: expected {key} {value!r}, found {values.get(key)!r}")
        if "hl.dll" in values.get("gamedll_linux", "") or "hl.dll" in values.get("gamedll", ""):
            failures.append("gameinfo.txt: VANGUARD must not fall back to the Half-Life server DLL")
        print("OK gameinfo: VANGUARD identity and engine module target valid")
    except OSError as exc:
        failures.append(f"cannot read gameinfo.txt: {exc}")

def validate_delta_tables(failures):
    """Reject misspelled or unsupported top-level Xash3D delta struct names."""
    path = ROOT / "game/vanguard/delta.lst"
    try:
        source = path.read_text(encoding="utf-8")
        declared = set(re.findall(r"^([A-Za-z_][A-Za-z0-9_]*)\s+none\s*$", source, re.MULTILINE))
        unknown = declared - EXPECTED_DELTA_STRUCTS
        missing = EXPECTED_DELTA_STRUCTS - declared
        for name in sorted(unknown):
            failures.append(f"delta.lst: unsupported Xash3D struct {name!r}")
        for name in sorted(missing):
            failures.append(f"delta.lst: missing supported struct {name!r}")
        if source.count("{") != source.count("}"):
            failures.append("delta.lst: unbalanced section braces")
        if "DEFINE_DELTA(" not in source or source.count("DEFINE_DELTA(") < 50:
            failures.append("delta.lst: expected complete network field definitions")
        if "DEFINE_DELTA_POST(" not in source:
            failures.append("delta.lst: missing post-multiplier parser coverage")
        if re.search(r"(?im)^\s*Costum\b", source):
            failures.append("delta.lst: misspelled 'Costum' struct token; use custom_entity_state_t")
        print(f"OK delta tables: {len(declared)} supported Xash3D struct names verified")
    except OSError as exc:
        failures.append(f"cannot read game/vanguard/delta.lst: {exc}")

def validate_map(failures):
    path = ROOT / "game/vanguard/maps/vanguard_test.map"
    try:
        source = path.read_text(encoding="utf-8")
        if source.count("{") != source.count("}"):
            failures.append("vanguard_test.map: unbalanced entity/brush braces")
        for classname in ("worldspawn", "info_player_start", "light"):
            if f'"classname" "{classname}"' not in source:
                failures.append(f"vanguard_test.map: missing {classname}")
        face_lines = [line for line in source.splitlines() if line.lstrip().startswith("( ")]
        if len(face_lines) < 36:
            failures.append(f"vanguard_test.map: expected at least 36 brush faces, found {len(face_lines)}")
        world_start = source.find('"classname" "worldspawn"')
        player_start = source.find('"classname" "info_player_start"')
        if world_start < 0 or player_start < 0 or player_start <= world_start:
            failures.append("vanguard_test.map: cannot isolate worldspawn brush section")
        else:
            world_section = source[world_start:player_start]
            world_brushes = world_section.count("\n{\n(")
            if world_brushes != 6:
                failures.append(
                    f"vanguard_test.map: expected 6 brushes nested in worldspawn, found {world_brushes}"
                )
        print(f"OK map source: {len(face_lines)} brush faces; worldspawn brush nesting checked")
    except OSError as exc:
        failures.append(f"cannot read map source: {exc}")


def validate_conchars(failures):
    """Check Xash3D's mandatory original 128x128 console character texture."""
    path = ROOT / "game/vanguard/gfx/conchars"
    try:
        data = path.read_bytes()
        if len(data) != 128 * 128:
            failures.append(f"gfx/conchars: expected 16384 raw indexed pixels, found {len(data)} bytes")
        elif not set(data).issubset({0, 15}) or 15 not in data:
            failures.append("gfx/conchars: expected transparent index 0 and foreground palette index 15")
        else:
            print("OK gfx/conchars: original 128x128 Quake-format console atlas is present")
    except OSError as exc:
        failures.append(f"missing game/vanguard/gfx/conchars: {exc}")

def main() -> int:
    failures = []
    models = validate_models(failures)
    validate_gameplay(failures, models)
    validate_gameinfo(failures)
    validate_conchars(failures)
    validate_delta_tables(failures)
    validate_map(failures)
    if failures:
        print("\n".join(f"ERROR: {item}" for item in failures), file=sys.stderr)
        return 1
    print(f"Validated {len(models)} MDL model(s), weapon/economy config, gameinfo, delta tables, and map source.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
