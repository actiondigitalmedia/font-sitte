#!/usr/bin/env python3
"""Publish sitemap families, robots.txt, and optional webmaster verification files."""

from __future__ import annotations

import html
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEO_ROOT = ROOT / "seo-engine"
if str(SEO_ROOT) not in sys.path:
    sys.path.insert(0, str(SEO_ROOT))

from framework.core.registry import load_sites  # noqa: E402
from framework.modules.sitemaps import build as build_sitemaps  # noqa: E402

SITE_ID = "font-sitte"
TOKEN_RE = re.compile(r"^[A-Za-z0-9._-]{8,128}$")
HTML_HEAD_RE = re.compile(r"</head>", re.IGNORECASE)


def load_font_site():
    sites = load_sites(SEO_ROOT / "sites")
    for site in sites:
        if site.id == SITE_ID:
            return site
    raise SystemExit(f"seo-engine site {SITE_ID} is missing")


def catalog_lastmod(catalog: dict) -> str:
    generated = str((catalog.get("catalog_info") or {}).get("generated_at") or "")
    return generated[:10] if generated else ""


def inventory(site, fonts: list[dict], categories: list[str], lastmod: str) -> list[dict]:
    origin = site.origin()
    rows = [
        {"loc": f"{origin}/", "status": 200, "indexable": True, "canonical": f"{origin}/", "family": "pages", "lastmod": lastmod},
        {"loc": f"{origin}/ai/", "status": 200, "indexable": True, "canonical": f"{origin}/ai/", "family": "pages", "lastmod": lastmod},
        {
            "loc": f"{origin}/privacy.html",
            "status": 200,
            "indexable": True,
            "canonical": f"{origin}/privacy.html",
            "family": "pages",
            "lastmod": lastmod,
        },
    ]
    for cat in categories:
        loc = f"{origin}/category/{cat}/"
        rows.append(
            {
                "loc": loc,
                "status": 200,
                "indexable": True,
                "canonical": loc,
                "family": "categories",
                "lastmod": lastmod,
            }
        )
    for font in fonts:
        loc = f"{origin}/fonts/{font['id']}/"
        rows.append(
            {
                "loc": loc,
                "status": 200,
                "indexable": True,
                "canonical": loc,
                "family": "fonts",
                "lastmod": lastmod,
            }
        )
    return rows


def robots_txt(sitemap_line: str) -> str:
    return "User-agent: *\nAllow: /\n\n" + sitemap_line


def verification_tags() -> list[str]:
    tags = []
    google = os.environ.get("GOOGLE_SITE_VERIFICATION", "").strip()
    bing = os.environ.get("BING_SITE_AUTH", "").strip()
    if google:
        tags.append(f'<meta name="google-site-verification" content="{html.escape(google, quote=True)}" />')
    if bing:
        tags.append(f'<meta name="msvalidate.01" content="{html.escape(bing, quote=True)}" />')
    return tags


def inject_head(html_text: str, snippets: list[str]) -> str:
    if not snippets:
        return html_text
    block = "\n    ".join(snippets) + "\n  "
    if HTML_HEAD_RE.search(html_text):
        return HTML_HEAD_RE.sub(block + "</head>", html_text, count=1)
    return html_text


def ensure_canonical(html_text: str, url: str) -> str:
    if 'rel="canonical"' in html_text or "rel='canonical'" in html_text:
        return html_text
    tag = f'<link rel="canonical" href="{html.escape(url, quote=True)}" />'
    return inject_head(html_text, [tag])


def write_verification_files(dist: Path) -> list[str]:
    written = []
    google_html = os.environ.get("GOOGLE_HTML_VERIFICATION", "").strip()
    if google_html:
        token = google_html[:-5] if google_html.endswith(".html") else google_html
        name = f"{token}.html" if token.startswith("google") else f"google{token}.html"
        if "/" in name or "\\" in name or not name.startswith("google") or not TOKEN_RE.match(name[:-5]):
            raise SystemExit("GOOGLE_HTML_VERIFICATION must be a google*.html token or filename")
        (dist / name).write_text(f"google-site-verification: {name}\n", encoding="utf-8")
        written.append(name)

    bing = os.environ.get("BING_SITE_AUTH", "").strip()
    if bing:
        xml = (
            '<?xml version="1.0"?>\n'
            "<users>\n"
            f"\t<user>{html.escape(bing)}</user>\n"
            "</users>\n"
        )
        (dist / "BingSiteAuth.xml").write_text(xml, encoding="utf-8")
        written.append("BingSiteAuth.xml")

    indexnow = os.environ.get("INDEXNOW_KEY", "").strip()
    if indexnow:
        if not TOKEN_RE.match(indexnow):
            raise SystemExit("INDEXNOW_KEY must be 8-128 chars of letters, digits, dot, underscore, or hyphen")
        (dist / f"{indexnow}.txt").write_text(indexnow + "\n", encoding="utf-8")
        written.append(f"{indexnow}.txt")
    return written


def patch_html(dist: Path, origin: str) -> None:
    tags = verification_tags()
    pages = {
        dist / "index.html": f"{origin}/",
        dist / "ai" / "index.html": f"{origin}/ai/",
        dist / "ai.html": f"{origin}/ai/",
    }
    for path, canonical in pages.items():
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        text = ensure_canonical(text, canonical)
        text = inject_head(text, tags)
        path.write_text(text, encoding="utf-8")

    if tags:
        for path in dist.rglob("*.html"):
            if path in pages:
                continue
            text = path.read_text(encoding="utf-8")
            path.write_text(inject_head(text, tags), encoding="utf-8")


def publish(dist: Path, catalog: dict, fonts: list[dict], categories: list[str]) -> dict:
    site = load_font_site()
    lastmod = catalog_lastmod(catalog)
    urls = inventory(site, fonts, categories, lastmod)
    built = build_sitemaps(site, urls)
    for name, xml in built["files"].items():
        (dist / name).write_text(xml, encoding="utf-8")
    (dist / "robots.txt").write_text(robots_txt(built["robots"]), encoding="utf-8")
    patch_html(dist, site.origin())
    verification = write_verification_files(dist)
    status = {
        "site": site.id,
        "origin": site.origin(),
        "enabled": site.enabled,
        "live_allowed": site.live_allowed(),
        "gsc_property": site.gsc_property,
        "bing_site": site.bing_site,
        "url_count": len(built["urls"]),
        "sitemap_files": sorted(built["files"]),
        "verification_files": verification,
        "indexnow": bool(site.webmaster.get("indexnow")),
        "notes": built["notes"],
    }
    (dist / "seo-status.json").write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
    return status


def main() -> None:
    dist = ROOT / "dist"
    catalog_path = ROOT / "web" / "catalog-lite.json"
    if not dist.is_dir() or not catalog_path.is_file():
        raise SystemExit("Build the site before running seo_publish.py")
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    fonts = catalog["fonts"]
    categories = sorted({font.get("category", "other") for font in fonts})
    status = publish(dist, catalog, fonts, categories)
    print(f"SEO publish: {status['url_count']} URLs → {', '.join(status['sitemap_files'])}")


if __name__ == "__main__":
    main()
