# Active context

Updated: 2026-12-15.

## Focus

Engine v0.1.0 is built and verified locally. No live site is onboarded. This is still a work in progress until the first site is applied in a later pass.

## What landed

- Framework, schemas, providers, adapters, modules, reports, and fixture tests.
- This copy is the font-sitte fork. The original seo-engine repo is untouched.
- One disabled site: font-sitte, static GitHub Pages staging at `https://actiondigitalmedia.github.io/font-sitte`.
- `cms: none` remains the value for a site that has no CMS.
- Pins in `vendor/pins.json`. `mcp-search-console` 0.6.0 commit `c14acf58e8e6cf7b825995ede92f95533864e50c`. `search-console-mcp` 2.1.5 commit `60af5091caaa4dd678c6907a82ededdee8d6e75f`.
- Forks: `actiondigitalmedia/mcp-gsc` and `actiondigitalmedia/search-console-mcp`.
- Client deny list in `.claude/settings.json`, `config/mcp-deny.json`, and `.cursor/permissions.json`.
- Daily and weekly runners default to dry-run. GitHub Actions workflows are `workflow_dispatch` only, with no secrets.
- `main` stays a PR-only convention. Branch protection was not called.

## Next

- Bind a real site only in a later pass, after a fresh snapshot.
- Turn the denied MCP tools off in Cursor's tool toggles after the servers load. That toggle state is not stored in `mcp.json`.
- Leave Actions unscheduled until the owner says otherwise.

## Do not

- Wipe `memory-bank/` or `snapshots/`.
- Create a project `.env`.
- Edit `~/.cursor/mcp.json`.
- Copy Bing positions into Brave.
- Treat Yahoo Japan as its own engine.
