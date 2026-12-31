#!/usr/bin/env bash
# Restore a snapshot into a fresh directory. The snapshot itself is not deleted or modified.
set -euo pipefail

SRC=${1:?usage: restore.sh <snapshot> <fresh-dest>}
DEST=${2:?usage: restore.sh <snapshot> <fresh-dest>}

if [[ ! -d $SRC ]]; then
  echo "snapshot not found: $SRC" >&2
  exit 1
fi
if [[ -e $DEST ]]; then
  echo "restore dest already exists: $DEST" >&2
  exit 1
fi
if [[ $DEST -ef $SRC || $DEST == "$SRC"/* ]]; then
  echo "refusing to restore a snapshot onto itself" >&2
  exit 1
fi

mkdir -p "$DEST"
for item in memory-bank sites fixtures; do
  if [[ -d $SRC/$item ]]; then
    cp -a "$SRC/$item" "$DEST/$item"
  fi
done

echo "$DEST"
