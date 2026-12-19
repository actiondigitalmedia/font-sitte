# seo-engine

Work in progress. Multi-site SEO engine for sites with a CMS and sites with none.

This pass is the engine only. The four known sites are disabled placeholders. Nothing is crawled, submitted, or published.

Rank rows are stored per engine. Brave is not filled from Bing. Yahoo Japan is covered by Google. A missing position stays empty.

Scheduled Google reads use `google-api-python-client` and `GSC_CREDENTIALS_PATH`. Scheduled Bing reads use the Bing provider. Cron does not call MCP servers.

Interactive Google and Bing questions use `search-console-mcp`. Sitemap and URL inspection on a site branch use `mcp-gsc`. Keyword and competitor research uses hosted OpenSEO. Write tools are denied on the client.

`main` is not branch-protected. This account is GitHub Free. Changes reach `main` through a pull request. `CODEOWNERS` and `pr-checks` record that convention. GitHub will not block a direct push.

```bash
python3.12 -m pip install -r requirements.txt
./scripts/verify.sh
```

Secrets stay outside the repo. Do not create a project `.env`.
