#!/usr/bin/env bash
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"
PY=${PYTHON:-python3.12}

if grep -RInE 'BEGIN (RSA |OPENSSH )?PRIVATE KEY|AKIA[0-9A-Z]{16}' \
  --exclude-dir=.venv --exclude-dir=.git --exclude-dir=snapshots --exclude-dir=out .; then
  echo "secret scan failed" >&2
  exit 1
fi

if grep -RInE 'uvx mcp-search-console[" ]|npx -y search-console-mcp[" ]' \
  --exclude-dir=.venv --exclude-dir=.git --exclude-dir=snapshots .; then
  echo "unpinned MCP launch" >&2
  exit 1
fi

"$PY" -m pip install -q -r requirements.txt
"$PY" -m framework validate --root "$ROOT"
"$PY" -m framework pins --root "$ROOT"
"$PY" -m pytest -q
"$PY" -m framework daily --root "$ROOT" --fixtures "$ROOT/fixtures" --out "$ROOT/out/verify-daily"
if grep -q "Pull requests: 1" "$ROOT/out/verify-daily/index.md"; then
  echo "dry-run opened a pull request" >&2
  exit 1
fi
grep -q "Pull request not opened" "$ROOT/out/verify-daily/demo.md"
echo "verify ok"
