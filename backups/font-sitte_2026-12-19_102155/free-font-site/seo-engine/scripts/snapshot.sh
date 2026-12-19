#!/usr/bin/env bash
# Snapshot memory, site overlays, and fixtures. Never deletes an existing snapshot.
set -euo pipefail

LABEL=${1:?usage: snapshot.sh <label> [dest]}
ROOT=$(cd "$(dirname "$0")/.." && pwd)
STAMP=$(date -u +%Y-%m-%dT%H%M%SZ)

if [[ -n ${2:-} ]]; then
  DEST=$2
else
  DEST="$ROOT/snapshots/${STAMP}-${LABEL}"
fi

if [[ -e $DEST ]]; then
  echo "snapshot already exists: $DEST" >&2
  exit 1
fi

mkdir -p "$DEST/payload"
for item in memory-bank sites fixtures; do
  if [[ -d $ROOT/$item ]]; then
    cp -a "$ROOT/$item" "$DEST/payload/$item"
    cp -a "$ROOT/$item" "$DEST/$item"
  fi
done

(
  cd "$DEST"
  find payload memory-bank sites fixtures -type f ! -name checksums.sha256 -print0 \
    | sort -z \
    | xargs -0 sha256sum > checksums.sha256
)

if [[ -d $ROOT/.git && $DEST == "$ROOT/snapshots/"* ]] && git -C "$ROOT" rev-parse --verify HEAD >/dev/null 2>&1; then
  git -C "$ROOT" tag "snapshot/${STAMP}-${LABEL}"
fi

echo "$DEST"
