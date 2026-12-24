# Active Context

## Current focus (2026-12-19)
**Staging SEO** — fork of `seo-engine` applied to the font catalog. Original SEO program left untouched.

## Recent changes
1. Cloned `actiondigitalmedia/seo-engine` @ `2de3553` into `free-font-site/seo-engine/`
2. Added `sites/font-sitte` with path-prefixed `base_url` for GitHub Pages staging
3. `build_site.py` now emits sitemap index + pages/categories/fonts sitemaps + robots.txt
4. GSC/Bing verification hooks via env/Actions secrets; setup doc at `docs/GSC_BING_SETUP.md`
5. Site stays `enabled: false` until Search Console is verified
6. Removed leftover merge-conflict markers in `web/styles.css`

## How to run
```bash
cd free-font-site
python3 scripts/build_site.py
python3 scripts/serve.py 8080
```

## Next steps
- [ ] Merge SEO PR so staging Pages publishes the new sitemaps
- [ ] Add GSC URL-prefix property and verification secrets
- [ ] Add Bing Webmaster site and `BING_SITE_AUTH`
- [ ] Submit `https://actiondigitalmedia.github.io/font-sitte/sitemap.xml` in both dashboards
- [ ] Bind `gsc_property` after verification; keep live submits off until then

## Active decisions
- Original `seo-engine` repo is not modified
- Staging only; no custom domain yet
- Do not create a project `.env`
- IndexNow stays off / dry-run
