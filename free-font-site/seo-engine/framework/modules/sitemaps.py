"""Sitemap generation from canonical, indexable, 200-status URLs.

Baidu sitemap-index support is unverified. When Baidu is enabled, a flat sitemap
is always written as well.
"""

from xml.sax.saxutils import escape


def eligible(urls: list) -> list:
    kept = []
    for url in urls:
        if url.get("status") != 200:
            continue
        if not url.get("indexable", True):
            continue
        if url.get("canonical") not in (None, "", url.get("loc")):
            continue
        if not str(url.get("loc", "")).startswith("https://"):
            continue
        kept.append(url)
    return kept


def url_xml(url: dict) -> str:
    images = ""
    for image in url.get("images") or []:
        images += f"<image:image><image:loc>{escape(image)}</image:loc></image:image>"
    lastmod = f"<lastmod>{escape(url['lastmod'])}</lastmod>" if url.get("lastmod") else ""
    return f"<url><loc>{escape(url['loc'])}</loc>{lastmod}{images}</url>"


def urlset(urls: list) -> str:
    body = "".join(url_xml(url) for url in urls)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">'
        f"{body}</urlset>"
    )


def index_xml(locs: list) -> str:
    body = "".join(f"<sitemap><loc>{escape(loc)}</loc></sitemap>" for loc in locs)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"{body}</sitemapindex>"
    )


def site_origin(site) -> str:
    origin = getattr(site, "origin", None)
    if callable(origin):
        return origin()
    base = getattr(site, "base_url", "") or ""
    if base:
        return str(base).rstrip("/")
    return f"https://{site.domain}"


def build(site, urls: list) -> dict:
    origin = site_origin(site)
    clean = eligible(urls)
    families: dict[str, list] = {}
    for url in clean:
        families.setdefault(url.get("family") or "main", []).append(url)
    files = {name: urlset(group) for name, group in families.items()}
    documents = {f"sitemap-{name}.xml": xml for name, xml in files.items()}
    notes = []
    if len(families) > 1:
        index_locs = [f"{origin}/sitemap-{name}.xml" for name in families]
        documents["sitemap.xml"] = index_xml(index_locs)
        documents["sitemap-index.xml"] = documents["sitemap.xml"]
    else:
        only = next(iter(files.values()))
        documents["sitemap.xml"] = only
    if site.webmaster.get("baidu"):
        documents["sitemap-baidu.xml"] = urlset(clean)
        notes.append("baidu sitemap-index restriction is unverified; flat sitemap emitted")
    robots = f"Sitemap: {origin}/sitemap.xml\n"
    return {"files": documents, "urls": clean, "robots": robots, "notes": notes}
