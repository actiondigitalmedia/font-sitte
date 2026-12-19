# Progress

## Working
- **2,350** commercial-safe font families
- 2,234 live previews
- Static site: specimen pages, categories, Font AI, ads scaffold, GitHub Pages workflow
- Browse UI: row layout with in-list live previews
- Font AI assistant page
- SEO fork: sitemap index, family sitemaps, robots.txt, canonical tags, GSC/Bing verification hooks

## SEO staging status (2026-12-19)
- Local build verified: 2,361 sitemap URLs
- Live GitHub Pages still serves the old single `sitemap.xml` until this branch is merged to `main`
- GSC and Bing dashboards still need owner login + verification tokens

## Known issues
- Open Foundry SPA still ~1 family
- GitHub Pages project URL cannot publish host-root `robots.txt` on `github.io`
- Specimen/category internal links use `/fonts/...` which is correct on local serve and needs the Pages path prefix on staging
