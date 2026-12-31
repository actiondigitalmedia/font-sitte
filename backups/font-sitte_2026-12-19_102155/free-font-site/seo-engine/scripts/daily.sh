#!/usr/bin/env bash
# Local daily runner. DRY_RUN defaults to on. MCP servers are not called.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"
DRY_RUN=${DRY_RUN:-1}
PY=${PYTHON:-python3.12}

"$ROOT/scripts/snapshot.sh" daily

if [[ $DRY_RUN == 1 ]]; then
  "$PY" -m framework daily --root "$ROOT" --out "$ROOT/out/daily"
else
  echo "live daily runs are off until a site is enabled in a later pass" >&2
  exit 1
fi
