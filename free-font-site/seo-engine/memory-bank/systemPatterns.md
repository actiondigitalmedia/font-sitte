# System patterns

## Separation

- `framework/` is the engine. Sites do not edit it.
- `sites/<id>/` is site data. `sync-engine.sh` must refuse to overwrite it.
- One owner per job. Scheduled pulls use providers. Interactive sessions use MCP. Those paths do not both submit sitemaps.

## CMS

`site.yaml` declares `cms`. Allowed values include `none`.

| cms | publish_adapter |
| --- | --- |
| none | manual or dry-run |
| wordpress or woocommerce | wordpress, only when that site is onboarded and the adapter exists |
| static | static-git, only when selected |
| custom or other | custom or manual |

Rank, Search Console, Bing, sitemap generation, links, and reports do not read the CMS. The adapter is only for publishing a proposed change.

## Rank store

One row is keyword + engine + market + device + date.

- Google Search Console average position and live SERP position are different fields.
- Bing Webmaster position is its own series.
- DuckDuckGo, Yahoo, and Ecosia are stored as Bing-index and labeled Bing-index until an independent measurement exists.
- Brave is never filled from Bing.
- Yahoo Japan is not its own series.
- Market engines turn on from `markets`, not by default.
- Competitor positions sit on the same key. Gap is best competitor minus us.
- History is append-only. Removing a keyword does not delete old rows.

## Reach

`local`, `national`, or `international` selects geo, hreflang, and report shape. Local adds local-pack rank. International adds per-market series.

## Agents

- Branches: `seo/<site-id>/<date>-<topic>` and `engine/<topic>`.
- Pull requests only. No auto-merge.
- A PR needs site id, evidence with source and date, expected effect, risk, rollback, and adapter.
- On GitHub Free, that rule is a convention. `CODEOWNERS` names the owner. `pr-checks` reports status. GitHub will not block a direct push.

## Snapshots

Snapshot first. Restore into a fresh copy. Never delete the snapshot being restored. The pre-build point is `snapshots/2026-12-15-amended-plan`.
