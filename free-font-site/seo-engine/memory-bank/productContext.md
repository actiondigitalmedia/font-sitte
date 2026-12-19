# Product context

## Why this exists

One engine should serve many sites without mixing their data, and without requiring every site to use the same CMS. The point of the work is ranking: see where each site stands, see who is ahead, and propose changes a person can review.

## How it should work

- The engine lives in `framework/`. Site data lives in `sites/<id>/` and `memory-bank/sites/<id>/`.
- A site is applied later on a `site/<id>` branch, or in its own repo that pins an engine tag.
- Publishing is an adapter. `manual` writes a checklist. `dry-run` changes nothing. WordPress, static-git, and custom adapters exist only for sites that name them.
- A site with no CMS still gets Search Console, Bing, sitemaps, rank history, links, and reports.
- Scheduled Google reads use the engine provider and a service account at `GSC_CREDENTIALS_PATH`. Scheduled Bing reads use the engine Bing provider. Cron does not call MCP servers.
- Interactive Google and Bing questions use `search-console-mcp`. Sitemap and URL inspection inside a site agent branch use `mcp-gsc`. Keyword and competitor research uses hosted OpenSEO.
- Agents open pull requests. A person merges. Nothing auto-publishes.

## Experience goals

- A disabled site produces no live calls.
- A rank report says which engine, which source, and which date. Bing-family positions are not copied into Brave.
- A site with `cms: none` is not pushed through a CMS adapter.
- Restore never deletes the snapshot it restores from.

## Quality bar

White-hat only. No bought links that pass ranking credit, no PBNs, no scaled low-value pages, and no rewriting aimed at detector evasion. Content quality comes from original specifics, sources, authorship, and human review.
