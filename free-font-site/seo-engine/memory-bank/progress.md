# Progress

Updated: 2026-12-15.

## What works

- `./scripts/verify.sh` passes: schema validation, pin check, 7 tests, fixture daily dry-run, no pull request.
- Pinned MCP servers start and list tools. `mcp-search-console` 0.6.0 lists 23 tools, including the denied write tools. `search-console-mcp` 2.1.5 lists 25 tools, including `sitemaps_submit`, `sitemaps_delete`, `sites_manage`, `accounts_manage`, and `indexing_submit`.
- Hosted OpenSEO at `https://app.openseo.so/mcp` answers HTTP 401 until the account is signed in. No key was invented.
- Snapshot and restore round trip.
- Disabled placeholders validate and cannot make live calls.
- Rank ingest rejects Brave rows copied from Bing and rejects a Yahoo Japan series.
- Baidu-enabled fixture emits a flat sitemap and marks the sitemap-index restriction unverified.
- Paid providers stay disabled at a `$0` spend cap.
- Pre-build restore point `snapshots/2026-12-15-amended-plan` is still present.

## What is not done

- No live Search Console or Bing call.
- No site is enabled.
- Cursor tool toggles for the deny list are not switched in the UI. The deny list is in project config and Claude settings.
- GitHub Actions are not scheduled and have no secrets.
- Off-machine release asset is created with the engine tag when the private repo is pushed.
- `summary.json` and `learningJournal.json` were added as markdown first. JSON copies now sit beside them if this build wrote them.

## Known issues

- GitHub Free will not enforce `CODEOWNERS` or block a direct push to `main`.
- CMS for the four placeholders is unconfirmed (`cms: other`).
- Baidu sitemap-index behavior is unverified.
- Package pins were current on 2026-12-15. `requirements.lock` freezes the install from that day.
