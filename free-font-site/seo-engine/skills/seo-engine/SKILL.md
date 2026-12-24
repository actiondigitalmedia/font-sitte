---
name: seo-engine
description: Route SEO work for this engine. Use when an agent touches Search Console, Bing, sitemaps, ranks, or a site branch.
---

# SEO engine routing

- Interactive Google and Bing questions use the `search-console` MCP server.
- Sitemap and URL inspection on a `site/<id>` branch use the `gsc` MCP server.
- Keyword and competitor research uses the `openseo` MCP server.
- Do not call `sitemaps_submit`, `sitemaps_delete`, `sites_manage`, `accounts_manage`, `indexing_submit`, `submit_sitemap`, `delete_sitemap`, `manage_sitemaps`, `add_site`, or `delete_site`.
- Scheduled pulls belong to the engine providers, not to MCP.
- A site with `cms: none` uses the manual or dry-run adapter.
- Do not copy Bing positions into Brave.
- Do not open a pull request without evidence, source, and date.
- Do not enable a placeholder site in this pass.
