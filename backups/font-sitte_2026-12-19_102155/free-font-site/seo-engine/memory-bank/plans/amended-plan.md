---
name: Multi-site SEO Framework
overview: Work in progress. Build the CMS-agnostic SEO engine only, for sites that have a CMS and sites that do not. Rank and compare against competitors on every engine we can measure. No live site is onboarded in this pass. Scheduled jobs use the engine providers. MCP servers are pinned and read-only on the client. Daily jobs run locally via cron. seo-engine stays private on GitHub Free, with a PR-only convention, CODEOWNERS, and the pr-checks status.
todos:
  - id: scaffold-framework
    content: Scaffold the engine repo and schemas without wiping the 2026-12-15 memory bank or the amended-plan restore point, then verify a restore round trip
    status: pending
  - id: site-registry
    content: Build the site registry and new-site script, and register known sites as disabled placeholders only
    status: pending
  - id: providers
    content: Build provider interfaces and free providers with fixture tests; keep paid providers as disabled stubs capped at $0
    status: pending
  - id: adapters
    content: Build the publishing adapter interface plus manual and dry-run adapters; leave other adapters as stubs
    status: pending
  - id: modules
    content: Build technical, Search Console, sitemap, content-template, competitor, link, rank, local, international, ecommerce, and algorithm-watch modules with fixture tests
    status: pending
  - id: reports-kpis
    content: Add report writers and KPI tracking against each site template's targets
    status: pending
  - id: github-agents
    content: Add local cron jobs, dry-run GitHub workflows with no secrets, PR template, CODEOWNERS, and the private PR-only convention
    status: pending
  - id: mcp-stack
    content: Pin and set up mcp-gsc, search-console-mcp, and hosted OpenSEO with client-side write-tool denies
    status: pending
  - id: verify-dry-run
    content: Run the daily job in dry-run against fixtures, confirm reports and no PR without evidence
    status: pending
  - id: engine-release
    content: Run verify.sh, tag engine-v0.1.0, snapshot, and upload the tarball as a private GitHub release asset
    status: pending
  - id: branch-protection-choice
    content: Keep seo-engine private and use a PR-only convention plus CODEOWNERS and the pr-checks status
    status: pending
isProject: false
---

# Multi-site SEO engine

This pass builds the engine framework only. It is a work in progress until `engine-v0.1.0` is tagged. It must work for sites with a CMS and sites with none, and for any reach (local, national, or worldwide). No live site is onboarded, crawled, changed, or submitted in this pass.

The goal is to rank, and to measure that rank against top competitors, on every engine a site can actually be measured on. A missing number stays missing. Rows are labeled with engine, source, and date.

When the engine is built and verified, it is tagged and backed up as `engine-v0.1.0`. Only then is the first site applied, in its own branch or folder, case by case.

The workspace is `/home/pas/Documents/SEO`. The private GitHub repo is `actiondigitalmedia/seo-engine`.

Known sites stay disabled placeholders only:

- `schoolofjuggling.org`, already connected in Search Console
- `oraclelifepath.org`, already connected in Search Console
- Great Outdoor Wholesale: `https://mediumpurple-jackal-225286.hostingersite.com/`
- The local Top10 hosting comparison theme in `/home/pas/Documents/top10`

## Amendments before build

These replace any conflicting statement later in this plan.

1. Brave Search is its own engine. It has used an independent index since 2023 and has no webmaster console. Track Brave separately. It has no submission path. It is not part of the Bing family.
2. Yahoo Japan organic results use Google's index, so Search Console covers them. There is no Yahoo Japan manual note.
3. Branch protection on a private repository requires GitHub Pro on a personal account, or GitHub Team on an organization. `actiondigitalmedia` is a personal account on GitHub Free. Reading branch protection on existing private repos `sunshine-awake` and `base44-export` returns HTTP 403: "Upgrade to GitHub Pro or make this repository public to enable this feature." The owner chose to keep `seo-engine` private and rely on a PR-only convention plus `CODEOWNERS` and the `pr-checks` status. Do not call the branch-protection or ruleset APIs for this repo. GitHub will not block a direct push to `main` on this plan. Required CODEOWNERS reviews also need branch protection, so CODEOWNERS is a review convention here.
4. Pin exact versions everywhere. Record them in `vendor/pins.json`. No unpinned installs. Current published pins, to be rechecked at install time and written exactly:
   - `uvx mcp-search-console==0.6.0`
   - `npx -y search-console-mcp@2.1.5`
   - Python packages, including `google-api-python-client`, pinned with `==` in the lock or requirements file.
   - Any other CLI or package install uses an exact version. Hosted OpenSEO has no package install; record the MCP URL and the pin date.
5. Enforce read-only on the client. Deny write tools in Claude Code settings and in the project MCP setup notes used by `.mcp.json`. Turn the same tools off in Cursor's tool toggles. Document the deny list in `memory-bank/techContext.md`.
6. Scheduled Google jobs use the engine GSC provider: `google-api-python-client` plus a service account via `GSC_CREDENTIALS_PATH`. Scheduled Bing jobs use the engine Bing provider. MCP servers are for interactive and agent sessions only.
7. Interactive Google and Bing default is `search-console-mcp`. `mcp-gsc` is for sitemap and URL-inspection work inside site agent branches only. OpenSEO is for keyword and competitor research only.
8. The daily job runner runs locally via cron by default. The GitHub Actions version stays present with dry-run on and no secrets until the owner decides otherwise.
9. The off-machine snapshot target is a private GitHub release asset on `seo-engine`, configurable. The Baidu sitemap-index restriction is marked `unverified`.
10. Sites are mixed. Some have a CMS. Some do not. `cms: none` is a first-class value. Rank tracking, Search Console, Bing, sitemaps, links, and reports do not require a CMS. When `cms` is `none`, `publish_adapter` stays `manual` or `dry-run`.
11. Ranking is the point of the engine, and this remains a work in progress until those measurements exist. Track Google, Bing, the Bing-index family (DuckDuckGo, Yahoo, Ecosia), Brave on its own index, Yahoo Japan through Search Console, and Yandex, Naver, Baidu, and Seznam only when a site's markets enable them. Compare each row to top competitors. Local reach also tracks the local pack.

## Changes from the previous plan

- The engine does not assume a CMS. Some sites have WordPress, WooCommerce, or another CMS. Some are static, custom, or have no CMS at all. Publishing goes through adapters behind one interface. This pass ships the interface, a `manual` adapter that writes a change checklist for a person, and a `dry-run` adapter. WordPress, static-git, and custom adapters are stubs and are used only when `site.yaml` names them.
- The content engine is a module with templates only. Briefs, topic-cluster maps, calendars, and refresh schedules are filled in per site later.
- Data providers are pluggable. Every paid source sits behind a provider interface with a free default, so DataForSEO or another paid source can be switched on later by config.
- The VPS is not used in this pass. Self-hosted OpenSEO on `racknerd-2222` is deferred. Interactive research uses the hosted OpenSEO account. Deploy files stay as a later optional module under `deploy/openseo/`.
- One owner per Search Console job.
- Every site profile declares reach: `local`, `national`, or `international`. That value switches checks, rank tracking, and reports.
- Targets and KPIs are part of the site template. The engine reads them and reports against them.
- Docs do not carry unverified star counts or dates. Third-party claims are checked against the source before they are written into docs.

## Principles

- Core engine and site data stay separate. A site never edits `framework/`. Engine improvements come back to the engine repo as pull requests.
- Every run snapshots first. Every snapshot can be restored. Restoring never deletes a snapshot.
- Agents propose changes, and a person merges. No auto-merge, no auto-publish, no auto-outreach.
- White-hat only. No bought links that pass ranking credit, no PBNs, no link schemes, no scaled low-value pages, and no rewriting aimed at evading AI detectors. Content quality comes from original specifics, sources, real authorship, and human review.
- Secrets never enter git. Config files hold placeholders and credential paths only.
- Each data point records its source and date. Estimates are labeled as estimates. Partial coverage is labeled as partial.
- Installs are pinned. A command that resolves a floating latest version is rejected by `verify.sh`.

## Repository layout

```
seo-engine/
  framework/
    core/
    schema/
    providers/
      gsc/ bing/ indexnow/ yandex/ naver/ baidu/ ga4/ serp/ keywords/ backlinks/ crawl/ lighthouse/ pagerank/
    adapters/
      base, manual/, dry-run/, wordpress/ static-git/ custom/ as stubs
    modules/
      technical/ gsc-ops/ sitemaps/ content/ competitors/
      links/ ranks/ local/ international/ ecommerce/ algo-watch/
    reports/
  sites/
    _template/
  memory-bank/
    projectbrief.md productContext.md activeContext.md systemPatterns.md techContext.md progress.md
    summary.json learningJournal.json
    sites/
  agents/
  skills/
  scripts/
    daily.sh weekly.sh install-cron.sh snapshot.sh restore.sh verify.sh
  snapshots/
  fixtures/
  config/
    mcp.example.json claude.example.json providers.example.yaml snapshot.example.yaml mcp-deny.json
  deploy/openseo/
  .github/
    CODEOWNERS
    pull_request_template.md
    workflows/pr-checks.yml
    workflows/daily-seo.yml
    workflows/weekly.yml
  .claude/settings.json
  .cursor/mcp.json
  .cursor/permissions.json
  .mcp.json
  vendor/pins.json
  requirements.txt
```

Each site is applied later either as a branch `site/<site-id>` or in its own repo that pins the engine as a git submodule at a tag. `sync-engine.sh` updates the pinned engine version and refuses to overwrite `sites/<id>/` or `memory-bank/sites/<id>/`.

## Site template

`sites/_template/site.yaml`, validated by schema:

- `id`, `domain`, `enabled: false` until the Google Search Console property is verified and bound. Bing stays optional until `bing_site` is verified, and market tools stay off until the site's markets need them
- `type`: content, ecommerce, local-business, saas, or other
- `cms`: `none`, wordpress, woocommerce, static, custom, or other. `none` means there is no CMS. Do not invent one.
- `publish_adapter`: `manual` by default, including every site with `cms: none`; also dry-run, wordpress, static-git, custom. A CMS adapter is selected only when that site has that CMS.
- `reach`: local, national, or international
- `markets`: country and language pairs; one for local or national, many for international
- `local`: required when reach is local; GBP location id, service area, and NAP
- `gsc_property`, `bing_site`, `ga4_property`
- `webmaster`: flags for IndexNow, Yandex, Naver, and Baidu, default off except IndexNow, which turns on when a Bing or international market is set
- `adsense_account`: optional, used only when the site earns from AdSense
- `competitors`, `brand_terms`
- `kpis`: striking-distance to top 10, non-brand click growth, indexed ratio, new referring domains, each with a target and window
- `spend_caps`: SERP, keywords, and backlinks, default `$0`
- `content`: voice guide, authors, publish rules
- `engines`: every engine this site should rank on. Default set is Google, Bing, DuckDuckGo, Yahoo, Ecosia, and Brave. Add Yandex, Naver, Baidu, or Seznam only when `markets` enables them. Yahoo Japan is covered by Google, not by a separate engine row.

Plus empty folders: `keywords/`, `content/`, `sitemaps/`, `links/`, `ranks/`, `reports/`, and `notes.md`.

## Version pins

`vendor/pins.json` is the install source of truth. Setup scripts and MCP configs read versions from it. `verify.sh` fails if a launch command or requirements line is unpinned.

Record at least:

- `mcp-search-console` `0.6.0`, launched as `uvx mcp-search-console==0.6.0`
- `search-console-mcp` `2.1.5`, launched as `npx -y search-console-mcp@2.1.5`
- fork remotes and commit SHAs after the forks are created
- exact versions of Python dependencies, including `google-api-python-client`
- hosted OpenSEO URL `https://app.openseo.so/mcp` with the date the pin was recorded

If the published version changes before install, pin the version that is current at install time and write that exact version into `vendor/pins.json` and every launch command. Do not leave `latest` or an unversioned package name.

## MCP setup in this project

When the plan is approved, set up these three MCP servers for this workspace. Do not add them to the global `~/.cursor/mcp.json`, which already holds unrelated servers and secrets. Write project config only:

- `.cursor/mcp.json` for Cursor
- `.mcp.json` for Claude Code
- `.claude/settings.json` for Claude Code permission denies
- `config/mcp.example.json` and `config/claude.example.json` as the committed templates, with credential paths and no secret values
- `config/claude-desktop.example.json` for Claude Desktop, using the same three servers and the same deny list

The three servers:

1. `search-console` from `saurabhsharma2u/search-console-mcp`, run with `npx -y search-console-mcp@2.1.5`. This is the interactive Google and Bing default. Keep writes denied. Read `BING_API_KEY` from the environment or a credentials path outside the repo. Do not put the key in git.
2. `gsc` from `AminForou/mcp-gsc`, run with `uvx mcp-search-console==0.6.0`. This is only for sitemap and URL-inspection work inside site agent branches. Start with `GSC_ALLOW_WRITE` and `GSC_ALLOW_DESTRUCTIVE` unset or false. Point credentials at a path outside the repo. Leave add/delete off.
3. `openseo` from hosted OpenSEO at `https://app.openseo.so/mcp`. This is for keyword and competitor research only. Prefer OAuth login. If an API key is used, reference it from the environment and never commit it. Do not use OpenSEO as the Search Console path.

After the files exist, start each server and confirm it lists tools. Live Google or Bing calls wait until credentials exist. If a server needs a login, leave it configured and report that authentication is still required. Do not invent keys.

Existing hosted connector `search-console` at `https://mcpsearchconsole.com/mcp` stays out of the project config, so it does not overlap these three.

### Client-side write deny list

Document this list in `memory-bank/techContext.md` and enforce it on the client.

`search-console-mcp` denies:

- `sitemaps_submit`
- `sitemaps_delete`
- `sites_manage`
- `accounts_manage`
- `indexing_submit` (covers IndexNow, URL submit, and removal)

`mcp-gsc` denies:

- `submit_sitemap`
- `delete_sitemap`
- `manage_sitemaps`
- `add_site`
- `delete_site`

Also deny any later tool whose name submits or deletes a sitemap, submits a URL, sends IndexNow, or manages sites.

Enforcement:

- Claude Code: `.claude/settings.json` `permissions.deny` entries named `mcp__search-console__<tool>` and `mcp__gsc__<tool>`.
- `.mcp.json`: launch `mcp-gsc` with write flags off. Cursor and Claude MCP server entries do not have a reliable per-tool deny field in `mcp.json`, so the deny list is also written beside the server config in `config/mcp-deny.json`, and Claude settings are the enforced copy for Claude Code.
- Cursor: after the servers load, turn the denied tools off in Cursor's tool toggles for this project. Also commit `.cursor/permissions.json` with `autoRun.block_instructions` that name those tools, and leave them off `mcpAllowlist`. Do not edit Cursor's global state database, which sits outside the project folder.
- Agent instructions and skills route interactive Google and Bing questions to `search-console-mcp`, sitemap and URL inspection on `site/<id>` branches to `mcp-gsc`, and keyword or competitor research to OpenSEO.

## Search Console and webmaster tools

Google Search Console is the primary Google connection. Bing Webmaster Tools is the primary Bing connection. DuckDuckGo, Yahoo, and Ecosia use Bing's index, so Bing Webmaster data covers that family. Brave Search is tracked as its own engine, with no webmaster console and no submission path.

One owner per job:

- Scheduled Google jobs, including daily and weekly pulls, sitemap status reads, and URL inspection: the engine GSC provider, using `google-api-python-client` and a service account at `GSC_CREDENTIALS_PATH`. Sitemap submit stays a provider action behind the dry-run flag, not an MCP call.
- Scheduled Bing jobs, including query stats, crawl issues, sitemap submit, URL submission, and IndexNow: the engine Bing provider, calling the Bing Webmaster JSON API with `BING_API_KEY`.
- Interactive Google and Bing analysis in Claude or Cursor: `search-console-mcp`, read-only on the client. Sitemap submit, URL submit, IndexNow, and site management stay denied.
- Sitemap and URL-inspection work inside site agent branches: `mcp-gsc`, with write tools denied on the client.
- The hosted connector `https://mcpsearchconsole.com/mcp` stays unused.
- Hosted OpenSEO is for keyword and competitor research only.
- OpenSEO's own Search Console link stays deferred with the self-hosted VPS.
- MCP servers are not called by cron or by the scheduled provider jobs.

Fork `mcp-gsc` to `actiondigitalmedia/mcp-gsc` and `search-console-mcp` to `actiondigitalmedia/search-console-mcp`, and pin both by version and commit in `vendor/pins.json`. Bing auth is an API key from Bing Webmaster Tools settings, stored outside git.

Bing work per site, once enabled later:

- List Bing properties and confirm `bing_site`.
- Pull clicks, impressions, CTR, and position by keyword, page, country, and device.
- Find Bing striking-distance queries, lost queries, and brand versus non-brand performance.
- Read Bing crawl issues, including broken pages and redirect chains, plus site health.
- Submit the same sitemap to Bing Webmaster that Google receives.
- Submit changed URLs through Bing URL submission, within the site's quota, and send IndexNow for new, updated, or deleted URLs.
- Keep Bing results separate from Google results in reports, and add a Google versus Bing comparison.

Other relevant engines:

- IndexNow is the shared change notice for Bing, Yandex, Naver, Seznam, and other participating engines. One key file is hosted at the site root. Google does not use IndexNow. Brave has no IndexNow submission path in this engine. A successful ping means the engine received the URL, not that the page is indexed.
- Yandex Webmaster is enabled when a site's markets include Yandex traffic, or when reach is international and the market list says so. It covers sitemap submit and IndexNow.
- Naver Search Advisor is enabled for Korean markets. IndexNow covers change notices. Property setup stays a manual step.
- Baidu Search Resource Platform is enabled for China markets. It accepts sitemap submit and URL push. Whether Baidu rejects sitemap index files is unverified. Sites with Baidu enabled still get a flat sitemap as a precaution, and docs label the sitemap-index restriction `unverified`.
- Seznam is covered by IndexNow when a site targets Czech markets.
- Yahoo Japan organic results use Google's index. Search Console covers them. No separate Yahoo Japan submission note.
- Brave Search uses its own index. Track it as a separate engine when rank data is available. There is no Brave webmaster console and no submission path.

Per site, once enabled later:

- Generate `sitemap.xml`, or a sitemap index when there are several content families, from canonical, indexable, 200-status URLs only. Use real `lastmod`. Add image sitemaps when image search matters. Add a flat sitemap when Baidu is enabled.
- Declare the sitemap in `robots.txt` with an absolute `Sitemap:` URL.
- Publish through the site's adapter, manual by default.
- Submit through Google Search Console, then read status, discovered counts, errors, and warnings. Resubmit when indexable URLs change.
- Submit the same sitemap through Bing Webmaster, and through Yandex, Naver, or Baidu when those tools are enabled for the site.
- Inspect priority URLs within quota. Record coverage, the Google-selected canonical, and indexing state.
- Send IndexNow pings on publish when IndexNow is enabled.
- In this pass, sitemap writes and IndexNow calls are dry-run against fixtures only.

## Data providers

Each provider implements `fetch()` and returns normalized rows tagged with source, fetched time, and coverage. Selection lives in `config/providers.yaml`, per site.

- First-party Google queries, positions, and CTR: the engine GSC provider, Google Search Console API via `google-api-python-client` and `GSC_CREDENTIALS_PATH`.
- First-party Bing data, crawl issues, URL submission, and backlinks: Bing Webmaster JSON API. Interactive Bing reads can also come from `search-console-mcp`.
- Change notification: IndexNow, with Yandex, Naver, Baidu, and Seznam enabled only for markets that use them. Brave is not an IndexNow target.
- Keyword ideas and volume: Bing Webmaster keyword stats, Search Console query mining, Google Keyword Planner ranges, Google Trends, and autocomplete. DataForSEO keywords stay an optional paid upgrade. Interactive keyword research uses OpenSEO.
- Live SERP rank checks: the engine rank store, with SerpBear as an optional UI. A cheap SERP API such as Serper.dev can be added later. DataForSEO SERP stays optional and paid. SERP checks stay off while spend caps are `$0`.
- Competitor pages: Firecrawl or Playwright page reader, robots-respecting and rate-limited. Interactive competitor research uses OpenSEO.
- Backlinks: Search Console Links CSV export, Bing Webmaster backlinks, Open PageRank free tier, and the Common Crawl web graph, which is quarterly and partial. DataForSEO backlinks stay optional and paid.
- Technical crawl: LibreCrawl, plus hosted OpenSEO audit for interactive work.
- Core Web Vitals: Unlighthouse, PageSpeed Insights API, and CrUX.
- Analytics: official `googleanalytics/google-analytics-mcp`, read-only, pinned if installed. `search-console-mcp` can also read GA4 during interactive analysis.
- AdSense: optional read-only reporting through `search-console-mcp`, only when `adsense_account` is set. It is revenue reporting, not a ranking source.

There is no free open-source source of Google search volume or a full backlink index. The free stack covers this pass. DataForSEO plugs in later as a provider with a spend cap.

Do not scrape Google directly with home-grown scrapers. SerpBear's older free scraper tiers are treated as unreliable. Use a supported SERP API at low volume later, or keep SERP checks off until needed.

## Reach profiles

`reach` in `site.yaml` decides which modules run.

- Local: one country with city or region geo. Rank tracking covers the local pack and organic results, with geo-located checks and an optional rank grid. The `local/` module covers Google Business Profile, NAP consistency, reviews, LocalBusiness schema, and local citations. Link targets are local news, chambers, associations, and local directories with real traffic. Reports are by location.
- National: one country. Rank tracking is organic, country-level, desktop and mobile. Reports are by country. Link targets are industry and national resources.
- International: many country and language pairs. Rank tracking is per market and per language. The `international/` module covers hreflang validation, per-market keyword sets, and ccTLD or subfolder rules. Link targets are per-market resources. Reports are by market plus a combined view.

Business `type` adds modules the same way. Ecommerce enables Product and Offer schema, faceted-navigation crawl rules, and Merchant Center feed checks.

## Engine modules

- Technical: robots, sitemaps, canonicals, redirects, status codes, HTTPS, hreflang, pagination, orphans, internal links, JavaScript rendering, Core Web Vitals (LCP, INP, CLS), and structured data by page type.
- Search Console operations: performance by query, page, country, device, and appearance; period comparison; drop diagnosis; striking distance at positions 5 to 20; low CTR for position; cannibalization; content decay; brand versus non-brand; AI Overviews and AI Mode where the data exposes it. Scheduled reads go through the engine GSC provider.
- Bing Webmaster operations: the same performance views for Bing, plus crawl issues, site health, sitemap status, URL submission quota, and IndexNow results. Google and Bing figures stay labeled by engine.
- Content, templates only in this pass: brief format (intent, target query cluster, competing pages, original specifics required, sources, author, internal links, schema), topic-cluster map format, calendar format, refresh rules, editorial checklist, and a duplication and cannibalization check before any new page.
- Competitors: SERP competitor discovery and a page reader for titles, headings, schema, word count, internal links, and questions answered, then a gap score. Competitor text is evidence only, never source copy.
- Links: baseline, inventory, weekly diff, competitor link gap for domains linking to two or more competitors and not to us, linkable-asset list, outreach log from prospect through contacted, replied, linked, declined, or lost, and risk flags for referring-domain spikes and exact-match anchor jumps. People send outreach.
- Ranks: the work-in-progress core of the engine. One store, one row per keyword, engine, market, device, and date. Google Search Console average position stays separate from live SERP checks. Bing Webmaster position is its own series. DuckDuckGo, Yahoo, and Ecosia are stored as Bing-index engines and labeled that way until an independent check exists. Brave is its own series and is never copied from Bing. Yahoo Japan is not a separate series. Yandex, Naver, Baidu, and Seznam get series only when that site's markets enable them. Local reach adds local-pack position. Every series includes competitor positions, gap to the best competitor, share of voice labeled as an estimate, buckets for positions 1 to 3, 4 to 10, 11 to 20, and not found, and 7, 28, and 90 day reports. History survives keyword removal. If a source has no number, the cell stays empty and coverage is partial.
- Algorithm watch: a weekly read of Google Search Central, the Search Status Dashboard, and Bing Webmaster blog or API change notes, logged to memory and mapped to existing checks for link spam and SpamBrain, core updates, spam updates, site reputation abuse, scaled content abuse, expired domain abuse, and AI search features.

## Memory, backups, and restore points

- The pre-build memory bank and restore point `2026-12-15-amended-plan` already exist under `/home/pas/Documents/SEO`. The scaffold step adds engine files around them and does not wipe `memory-bank/` or `snapshots/`. Update `activeContext.md` and `progress.md` as each later step lands.
- `snapshot.sh <label>` writes a git tag, a tarball of memory, site overlays, rank and link history, and last reports, plus an index entry with a checksum.
- Run it before engine upgrades, before onboarding a site, before every daily run, and on demand.
- `restore.sh <snapshot>` restores into a fresh working copy and never touches the snapshot.
- Daily memory backup goes to `snapshots/daily/` and is recorded in `progress.md`.
- Retention: daily snapshots for 30 days, weekly snapshots for 6 months, and tagged releases forever.
- Off-machine copy: upload the snapshot tarball as a private GitHub release asset on `actiondigitalmedia/seo-engine`. The target repo, release tag prefix, and asset name are configurable in `config/snapshot.yaml`, defaulting to that private release asset. A private release asset stays visible only to accounts that can read the repo.
- Secrets stay outside git. Implementation will not create or overwrite a project `.env`.

## GitHub and agents

- Private repo `actiondigitalmedia/seo-engine`.
- Keep the repo private. Add `CODEOWNERS` naming `actiondigitalmedia` as owner of `main` paths. `pr-checks` runs on every pull request and must pass before a person merges. Document in the repo that changes reach `main` only through a pull request, with no direct pushes and no force pushes. GitHub Free will not enforce that rule on this private repo. Do not enable branch protection or rulesets.
- Agent branches: `seo/<site-id>/<date>-<topic>`. Engine branches: `engine/<topic>`. Site agent branches may use `mcp-gsc` for sitemap and URL inspection, still with write tools denied.
- The PR template requires site id, evidence with data, source, and date, expected effect, risk, rollback, and adapter used.
- `pr-checks.yml`: secret scan, schema validation of YAML and JSON, skill frontmatter check, unit tests on fixtures, sitemap XML validation on fixtures, and a pin check that rejects unpinned installs.
- Local cron is the default runner. `scripts/daily.sh` snapshots, then per enabled site pulls through the engine providers, diffs, and checks, then writes a report, then opens a pull request only when there is a concrete proposed change with evidence. Dry-run defaults to on. `scripts/install-cron.sh` writes the user crontab entry for the daily job and the weekly job. `scripts/weekly.sh` runs the backlink diff, algorithm watch, and KPI progress report.
- `daily-seo.yml` and `weekly.yml` stay in the repo with dry-run on and no secrets. They do not run on a schedule until the owner decides to enable Actions. `workflow_dispatch` may exist for a manual dry-run, still with no secrets.
- Agent pull request work uses the `gh` CLI. The GitHub MCP is currently failing discovery.
- Cursor and Claude share the same `skills/` and example MCP configs.

## Build order

1. Scaffold the repo, memory bank, `.gitignore`, schemas, and `site.yaml` template. Write `snapshot.sh` and `restore.sh` and verify a snapshot and restore round trip on the empty engine.
2. Build the site registry and `new-site.sh`, which copies the template, validates it, and sets `enabled: false`. Register schoolofjuggling.org, oraclelifepath.org, Great Outdoor Wholesale, and Top10 as disabled placeholders only. Make no live calls.
3. Build the provider interfaces and free providers for Google Search Console, Bing Webmaster Tools, IndexNow, GA4, Open PageRank, Common Crawl, and CSV import, with fixture tests. The GSC provider uses `google-api-python-client` and `GSC_CREDENTIALS_PATH`. Yandex, Naver, and Baidu providers are present and stay off until a site's markets enable them. Paid providers for DataForSEO and a SERP API are stubs, disabled, and capped at `$0`. Pin every Python dependency.
4. Build the publishing adapter interface plus the `manual` and `dry-run` adapters. Other adapters are stubs.
5. Build the modules: technical, Google Search Console operations, Bing Webmaster operations, sitemaps, content templates, competitors, links, ranks, local, international, ecommerce, and algorithm watch, each with fixture tests.
6. Add report writers and KPI tracking against `site.yaml` targets.
7. Add the local cron runner, dry-run GitHub workflows with no secrets, PR template, and `CODEOWNERS`. Keep `seo-engine` private and use the PR-only convention plus the `pr-checks` status.
8. Write `vendor/pins.json`, fork and pin `mcp-gsc`, `search-console-mcp`, and record hosted OpenSEO. Set up all three MCP servers in this project for Cursor and Claude with exact versions and the client-side write deny list. Write project configs and examples, start each server, confirm tool listing, and turn the denied tools off in Cursor. Keep secrets out of git. Leave live calls until credentials exist.
9. Run the full daily job locally in dry-run against fixtures. Confirm it writes reports and opens no pull request without evidence. Install the cron entry only after that dry-run succeeds, still with dry-run on.
10. Run `verify.sh` for all tests, schema checks, and pin checks, tag `engine-v0.1.0`, take a snapshot, and upload the tarball as a private GitHub release asset on `seo-engine`.

Stop there. First-site onboarding is a separate pass: choose the site, take a backup, create `site/<id>`, fill `site.yaml`, bind Search Console, pick the adapter, then enable the site.

## Deferred

- Self-hosted OpenSEO on `racknerd-2222`, including hostname, OAuth app, and reverse proxy. RackNerd remains the chosen host for that later pass.
- DataForSEO funding and spend caps.
- Real publishing adapters for WordPress, static or git, and custom sites, as each site needs them.
- Per-site content strategy, clusters, calendar, and KPIs.
- Domain, Merchant Center, and Google Business Profile setup for individual sites.
- The public HTTPS hostname for OpenSEO.
- Enabling scheduled GitHub Actions, and adding Actions secrets, until the owner decides.

## Credentials needed before live data

Stored outside the repo, and not required to finish this engine pass:

- A Google Cloud project with the Search Console API enabled, and a service account added to each property. The engine reads that file from `GSC_CREDENTIALS_PATH`.
- Bing Webmaster Tools API key, and each site verified in Bing Webmaster Tools before Bing jobs run.
- IndexNow key, generated per site and hosted at the site root, before live IndexNow pings.
- Yandex, Naver, or Baidu credentials only when a site's markets enable those tools.
- GA4 property access, optional.
- Open PageRank API key, optional and free.
- Search Console Links CSV export per site.
- Later: SERP API key, DataForSEO, VPS access, and hostname.

## Decisions recorded

- This pass builds the engine only. Live sites are attached later, each with its own backup.
- DataForSEO stays off, with spend caps at `$0`.
- OpenSEO self-hosting on RackNerd is deferred. Hosted OpenSEO is the interactive keyword and competitor research path for now.
- Scheduled Google jobs belong to the engine GSC provider. Scheduled Bing jobs belong to the engine Bing provider. MCP servers are for interactive and agent sessions only.
- Interactive Google and Bing default is `search-console-mcp`. `mcp-gsc` is for sitemap and URL inspection inside site agent branches only.
- On approval, set up all three MCP servers in this project: `mcp-gsc`, `search-console-mcp`, and hosted OpenSEO. Project config only, not the global Cursor MCP file. Versions are pinned. Write tools are denied on the client.
- Bing Webmaster Tools is a first-class connection.
- DuckDuckGo, Yahoo, and Ecosia are covered through Bing. Brave is a separate engine with no submission path. Yahoo Japan organic results are covered by Search Console.
- IndexNow is included for participating engines. Yandex, Naver, Baidu, and Seznam turn on only when a site's markets need them. The Baidu sitemap-index restriction is unverified.
- Daily jobs run locally via cron. GitHub Actions stays dry-run with no secrets until decided.
- Off-machine snapshots go to a private GitHub release asset on `seo-engine`, configurable.
- `seo-engine` stays private. `main` uses a PR-only convention plus `CODEOWNERS` and the `pr-checks` status, because GitHub Free cannot protect branches on this private repo.
- The engine is a work in progress. Ranking across every measurable engine, against competitors, is the outcome. A site may have a CMS or none. `cms: none` uses the manual or dry-run adapter.
- Pre-build memory and restore point `2026-12-15-amended-plan` live in the workspace. Later engine work must not overwrite them.
