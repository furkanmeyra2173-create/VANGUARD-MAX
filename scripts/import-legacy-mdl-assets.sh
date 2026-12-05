#!/usr/bin/env bash
set -euo pipefail

OWNER_REPO="furkanmeyra2173-create/ANON-STRIKE"
BRANCH="xash3d-port"
BASE="https://raw.githubusercontent.com/${OWNER_REPO}/${BRANCH}/xash3d/anonstrike/models/player"

mkdir -p assets/models/player/{terror,gign,gsg9,sas,urban}
for model in terror gign gsg9 sas urban; do
  curl -fL --retry 3 "${BASE}/${model}/${model}.mdl" -o "assets/models/player/${model}/${model}.mdl"
done

mkdir -p assets/source-archives/weapons
curl -fL --retry 3 "https://raw.githubusercontent.com/${OWNER_REPO}/${BRANCH}/ak-47-dark-lord.zip" -o "assets/source-archives/weapons/ak-47-dark-lord.zip"

cat > assets/LEGACY-ASSET-SOURCES.md <<'EOF'
# Legacy asset sources

Imported from the user's previous public repository:
- Repository: https://github.com/furkanmeyra2173-create/ANON-STRIKE
- Branch: xash3d-port
- Player models: xash3d/anonstrike/models/player/{terror,gign,gsg9,sas,urban}/
- Weapon source archive: ak-47-dark-lord.zip

The models are copied as-is. Do not redistribute commercially until each original asset's license and attribution requirements have been confirmed. This import records provenance; it does not grant new rights.
EOF

echo "Imported player models:"
find assets/models/player -type f -name '*.mdl' -printf '%p (%s bytes)\n'
echo "Preserved AK source archive:"
ls -lh assets/source-archives/weapons/ak-47-dark-lord.zip
