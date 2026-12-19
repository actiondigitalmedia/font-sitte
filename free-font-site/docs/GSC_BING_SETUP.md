# Google Search Console and Bing Webmaster setup

Staging only. Property URL:

`https://actiondigitalmedia.github.io/font-sitte/`

This is a **URL-prefix** property. A Domain property for `github.io` will not work, because that host is not ours.

The SEO engine copy in `free-font-site/seo-engine/` stays **disabled** until Search Console is verified. Sitemap files still publish on every site build. Live sitemap submit and IndexNow stay off.

## What the build already publishes

After `python3 scripts/build_site.py`:

| File | Purpose |
|------|---------|
| `/sitemap.xml` | Sitemap index |
| `/sitemap-index.xml` | Same index, alternate name |
| `/sitemap-pages.xml` | Home, Font AI, privacy |
| `/sitemap-categories.xml` | Category listings |
| `/sitemap-fonts.xml` | One URL per family |
| `/robots.txt` | Points crawlers at the sitemap index |
| `/seo-status.json` | Non-secret publish status |

GitHub Pages project sites cannot put `robots.txt` on `https://actiondigitalmedia.github.io/robots.txt`. Submit the sitemap URL directly in each dashboard.

## 1. Google Search Console

1. Open [Google Search Console](https://search.google.com/search-console).
2. Add property → **URL prefix** → `https://actiondigitalmedia.github.io/font-sitte/`
3. Verify with **one** of:
   - HTML tag: copy the `content` value into GitHub Actions secret `GOOGLE_SITE_VERIFICATION`, then rebuild/deploy.
   - HTML file: if Google gives `google123abc.html`, set secret `GOOGLE_HTML_VERIFICATION` to `123abc`, `google123abc`, or `google123abc.html`, then rebuild/deploy.
4. After the staging URL serves the tag or file, click Verify.
5. Sitemaps → submit `https://actiondigitalmedia.github.io/font-sitte/sitemap.xml`
6. When verified, set `gsc_property` in `seo-engine/sites/font-sitte/site.yaml` to that URL-prefix. Leave `enabled: false` until you want live GSC reads.

Do not create a project `.env` file. Tokens belong in GitHub Actions secrets or the process environment.

## 2. Bing Webmaster Tools

1. Open [Bing Webmaster Tools](https://www.bing.com/webmasters).
2. Add site `https://actiondigitalmedia.github.io/font-sitte/`
3. Verify with **one** of:
   - XML file: copy the user token into secret `BING_SITE_AUTH`. The next build writes `BingSiteAuth.xml` and the `msvalidate.01` meta tag.
   - Meta tag: same `BING_SITE_AUTH` secret.
4. Sitemaps → submit `https://actiondigitalmedia.github.io/font-sitte/sitemap.xml`
5. Optional later: Bing URL submission / IndexNow. Keep `webmaster.indexnow: false` until a real `INDEXNOW_KEY` is deployed and you want pings. IndexNow stays dry-run in the engine until then.

## 3. GitHub Actions secrets

Repo → Settings → Secrets and variables → Actions:

- `GOOGLE_SITE_VERIFICATION`
- `GOOGLE_HTML_VERIFICATION`
- `BING_SITE_AUTH`
- `INDEXNOW_KEY` (optional, later)

The Pages workflow already passes these into `build_site.py`. Empty secrets skip the verification files.

## 4. After a custom domain

When the catalog moves off `github.io/font-sitte`, update:

- `SITE_URL` in `.github/workflows/deploy-pages.yml`
- `base_url` in `seo-engine/sites/font-sitte/site.yaml`
- Search Console and Bing properties

Then rebuild so every sitemap `<loc>` uses the new origin.
