# Learning journal

Updated: 2026-12-15.

- Some sites have a CMS and some do not. `cms: none` is first-class. Do not route a no-CMS site through WordPress or any other adapter.
- The outcome is rank versus competitors on every engine that has a real source. Do not copy Bing positions into Brave. Do not invent a rank when the source has no number.
- Memory and the 2026-12-15 amended-plan snapshot exist before the engine. Later scaffold merges around them.
- `actiondigitalmedia` is GitHub Free. Private branch protection returns 403. Chosen policy is a PR-only convention plus CODEOWNERS and pr-checks. Do not call the protection API.
- Pins: `uvx mcp-search-console==0.6.0` and `npx -y search-console-mcp@2.1.5`. Recheck at install. No floating versions.
- Deny sitemap submit and delete, IndexNow, URL submit, and site management on the client. Scheduled jobs use engine providers, not MCP.
- `search-console-mcp` is the interactive Google and Bing default. `mcp-gsc` is sitemap and URL inspection on site branches. OpenSEO is keyword and competitor research only.
- Never create or overwrite a project `.env`. Credential paths only.
- Project MCP config stays in the repo. Do not edit `~/.cursor/mcp.json`.
- Yahoo Japan organic results use Google's index. Brave has its own index and no submission path.
- Baidu sitemap-index rejection is unverified. Still emit a flat sitemap when Baidu is enabled.
- Daily jobs run locally via cron. GitHub Actions stays dry-run with no secrets until the owner decides.

`learningJournal.json` is the same record in JSON. Plan mode blocked non-markdown writes, so the JSON file is created with the engine scaffold.
