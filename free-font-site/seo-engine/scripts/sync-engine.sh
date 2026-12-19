#!/usr/bin/env bash
# Update a pinned engine tag in a child repo.
# This script refuses to overwrite site data.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
TAG=${1:?usage: sync-engine.sh <tag>}

for protected in "$ROOT/sites" "$ROOT/memory-bank/sites"; do
  if [[ ! -e $protected ]]; then
    echo "missing protected path: $protected" >&2
    exit 1
  fi
done

echo "engine tag requested: $TAG"
echo "refusing to overwrite sites/ or memory-bank/sites/"
echo "child repos pin the engine submodule. They do not copy site overlays back into the engine."
