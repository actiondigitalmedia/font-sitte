#!/usr/bin/env bash
# Install the local cron entries. Dry-run stays on. Idempotent.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
MARK="# seo-engine"
DAILY="20 6 * * * cd $ROOT && DRY_RUN=1 $ROOT/scripts/daily.sh >> $ROOT/snapshots/cron.log 2>&1 $MARK daily"
WEEKLY="30 6 * * 1 cd $ROOT && DRY_RUN=1 $ROOT/scripts/weekly.sh >> $ROOT/snapshots/cron.log 2>&1 $MARK weekly"

CURRENT=$(crontab -l 2>/dev/null || true)
FILTERED=$(printf '%s\n' "$CURRENT" | grep -v "$MARK" || true)
{
  printf '%s\n' "$FILTERED" | sed '/^$/d'
  printf '%s\n' "$DAILY"
  printf '%s\n' "$WEEKLY"
} | crontab -

echo "cron installed, dry-run on"
crontab -l | grep "$MARK"
