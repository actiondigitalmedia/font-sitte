#!/usr/bin/env bash
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"
DRY_RUN=${DRY_RUN:-1}
PY=${PYTHON:-python3.12}

"$ROOT/scripts/snapshot.sh" weekly

if [[ $DRY_RUN == 1 ]]; then
  "$PY" -m framework weekly --root "$ROOT" --out "$ROOT/out/weekly"
else
  echo "live weekly runs are off until a site is enabled in a later pass" >&2
  exit 1
fi
