# Project brief

Status: work in progress. Engine not built. This file is the scope lock for `/home/pas/Documents/SEO`.

Full amended plan: [plans/amended-plan.md](plans/amended-plan.md).

## Goal

Build one reusable SEO engine that can be pinned or forked per site, then used to rank and to measure rank against top competitors.

The engine must work whether a site has a CMS or not. Some known sites have a CMS. Some do not. `cms: none` is a normal site, not an exception.

## This pass

- Framework only. No live crawl, no live submit, no live publish.
- Tag and back up as `engine-v0.1.0` before the first site is applied.
- Private repo `actiondigitalmedia/seo-engine`.
- Known sites stay disabled placeholders until a later onboarding pass.

## Ranking outcome

Measure every engine a site can actually be measured on:

- Google, from Search Console, with live SERP kept as a separate series
- Bing, from Bing Webmaster Tools
- DuckDuckGo, Yahoo, and Ecosia as Bing-index engines, labeled as such
- Brave on its own index, with no webmaster console and no submission path
- Yahoo Japan through Google Search Console, because its organic results use Google's index
- Yandex, Naver, Baidu, and Seznam only when that site's markets enable them
- Local pack when reach is local
- The same queries for top competitors, with the gap recorded

An empty cell stays empty. Every row carries engine, source, and date.

## Non-goals for this pass

- Onboarding schoolofjuggling.org, oraclelifepath.org, Great Outdoor Wholesale, or the Top10 theme
- DataForSEO or any paid SERP spend
- Self-hosting OpenSEO on RackNerd
- Assuming WordPress, or any other CMS, for a site that does not have one
- Auto-merge, auto-publish, or auto-outreach

## Known placeholders

| Site | Notes |
| --- | --- |
| schoolofjuggling.org | Already in Google Search Console. CMS unknown until onboarding. Disabled. |
| oraclelifepath.org | Already in Google Search Console. CMS unknown until onboarding. Disabled. |
| Great Outdoor Wholesale | `https://mediumpurple-jackal-225286.hostingersite.com/`. Disabled. |
| Top10 | Local theme in `/home/pas/Documents/top10`. Disabled. Not mixed into this engine's site data. |
