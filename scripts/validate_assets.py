#!/usr/bin/env python3
"""Validate GoldSrc studio model headers used by VANGUARD."""
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_ROOT = ROOT / "assets" / "models" / "player"
EXPECTED = {
    "gign/gign.mdl",
    "gsg9/gsg9.mdl",
    "sas/sas.mdl",
    "terror/terror.mdl",
    "urban/urban.mdl",
}
MAGIC = b"IDST"
SUPPORTED_VERSIONS = {10}

def main() -> int:
    failures = []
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
            failures.append(f"{rel}: unsupported MDL version {version}; expected one of {sorted(SUPPORTED_VERSIONS)}")
            continue
        declared_name = data[8:72].split(b"\\0", 1)[0].decode("ascii", "replace")
        declared_length = struct.unpack_from("<i", data, 72)[0]
        if declared_length <= 0 or declared_length > len(data):
            failures.append(f"{rel}: invalid declared model length {declared_length} (actual {len(data)})")
            continue
        print(f"OK {rel}: v{version}, {len(data)} bytes, model='{declared_name}'")
    missing = EXPECTED - found
    for rel in sorted(missing):
        failures.append(f"missing required model: {rel}")
    if failures:
        print("\\n".join(f"ERROR: {item}" for item in failures), file=sys.stderr)
        return 1
    print(f"Validated {len(found)} GoldSrc MDL file(s).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
