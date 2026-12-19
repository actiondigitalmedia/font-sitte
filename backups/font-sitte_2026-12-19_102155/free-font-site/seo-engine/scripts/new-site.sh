#!/usr/bin/env bash
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
PY=${PYTHON:-python3.12}
exec "$PY" -m framework --root "$ROOT" new-site "$@"
