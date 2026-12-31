# Tech context

Work in progress. Versions below are the pins to write into `vendor/pins.json` at build time. Recheck the registry before install and pin whatever is current. Do not leave a package unpinned.

## Runtime, when the engine is built

- Python providers. `google-api-python-client` pinned with `==`. Credentials path: `GSC_CREDENTIALS_PATH`. The file stays outside the repo.
- Bing Webmaster JSON API. Key from the environment or a path outside the repo. Never committed.
- Local cron calls `scripts/daily.sh` and `scripts/weekly.sh`. Dry-run defaults to on.
- GitHub Actions workflows exist with dry-run on and no secrets. They are not scheduled until the owner says so.
- Pull requests through the `gh` CLI. GitHub MCP discovery has been failing.
- Repo: private `actiondigitalmedia/seo-engine` on a GitHub Free personal account.

## MCP pins

| Server | Role | Launch |
| --- | --- | --- |
| search-console | Interactive Google and Bing default | `npx -y search-console-mcp@2.1.5` |
| gsc | Sitemap and URL inspection on site agent branches only | `uvx mcp-search-console==0.6.0` |
| openseo | Keyword and competitor research only | `https://app.openseo.so/mcp` |

Project config only: `.cursor/mcp.json`, `.mcp.json`, `.claude/settings.json`. Do not write these into the global Cursor MCP file.

`mcp-gsc` starts with `GSC_ALLOW_WRITE` and `GSC_ALLOW_DESTRUCTIVE` unset. Cron does not call MCP.

## Client deny list

Documented here so the build can copy it into Claude settings and Cursor toggles.

`search-console-mcp`:

- `sitemaps_submit`
- `sitemaps_delete`
- `sites_manage`
- `accounts_manage`
- `indexing_submit`

`mcp-gsc`:

- `submit_sitemap`
- `delete_sitemap`
- `manage_sitemaps`
- `add_site`
- `delete_site`

Claude Code deny form is `mcp__search-console__<tool>` and `mcp__gsc__<tool>` in `.claude/settings.json`. Cursor has no reliable per-tool deny field in `mcp.json`. After the servers load, turn those tools off in Cursor's tool toggles. Also set `.cursor/permissions.json` `autoRun.block_instructions` for the same tools and leave them off `mcpAllowlist`.

## Snapshot target

Default off-machine copy, once the repo exists: a private GitHub release asset on `actiondigitalmedia/seo-engine`. Configurable. The pre-build restore point is local only, because the repo does not exist yet.

## Unverified

Baidu may or may not reject sitemap index files. Treat that restriction as unverified. Sites that enable Baidu still get a flat sitemap as a precaution.

## Not in this pass

DataForSEO, Serper, RackNerd OpenSEO, live credentials, and a project `.env`.
