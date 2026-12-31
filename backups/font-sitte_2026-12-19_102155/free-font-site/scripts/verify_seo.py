#!/usr/bin/env python3
"""Fail the build if staging sitemaps, robots, or canonicals are incomplete."""

from __future__ import annotations

import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
ORIGIN = "https://actiondigitalmedia.github.io/font-sitte"
NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def fail(message: str) -> None:
    raise SystemExit(message)


def locs(path: Path) -> list[str]:
    tree = ET.parse(path)
    root = tree.getroot()
    tag = root.tag.split("}")[-1]
    if tag == "sitemapindex":
        return [node.text or "" for node in root.findall("sm:sitemap/sm:loc", NS)]
    if tag == "urlset":
        return [node.text or "" for node in root.findall("sm:url/sm:loc", NS)]
    fail(f"{path.name} is neither a sitemap index nor a urlset")
    return []


def main() -> None:
    catalog = json.loads((ROOT / "web" / "catalog-lite.json").read_text(encoding="utf-8"))
    fonts = catalog["fonts"]
    required = [
        "sitemap.xml",
        "sitemap-index.xml",
        "sitemap-pages.xml",
        "sitemap-categories.xml",
        "sitemap-fonts.xml",
        "robots.txt",
        "seo-status.json",
    ]
    for name in required:
        if not (DIST / name).is_file():
            fail(f"missing {name}")

    robots = (DIST / "robots.txt").read_text(encoding="utf-8")
    if f"Sitemap: {ORIGIN}/sitemap.xml" not in robots:
        fail("robots.txt does not point at the staging sitemap index")

    index_locs = locs(DIST / "sitemap.xml")
    expected_children = {
        f"{ORIGIN}/sitemap-pages.xml",
        f"{ORIGIN}/sitemap-categories.xml",
        f"{ORIGIN}/sitemap-fonts.xml",
    }
    if set(index_locs) != expected_children:
        fail(f"sitemap index children mismatch: {index_locs}")
    if (DIST / "sitemap-index.xml").read_text(encoding="utf-8") != (DIST / "sitemap.xml").read_text(encoding="utf-8"):
        fail("sitemap-index.xml drifted from sitemap.xml")

    page_locs = set(locs(DIST / "sitemap-pages.xml"))
    for loc in (f"{ORIGIN}/", f"{ORIGIN}/ai/", f"{ORIGIN}/privacy.html"):
        if loc not in page_locs:
            fail(f"pages sitemap missing {loc}")

    font_locs = locs(DIST / "sitemap-fonts.xml")
    if len(font_locs) != len(fonts):
        fail(f"font sitemap has {len(font_locs)} URLs, catalog has {len(fonts)}")
    if len(font_locs) != len(set(font_locs)):
        fail("duplicate font sitemap URLs")
    if any(not loc.startswith("https://") for loc in font_locs):
        fail("non-https sitemap URL")
    if any("/font-sitte/" not in loc for loc in font_locs):
        fail("font sitemap URL missing GitHub Pages path prefix")

    home = (DIST / "index.html").read_text(encoding="utf-8")
    if f'rel="canonical" href="{ORIGIN}/"' not in home:
        fail("homepage missing canonical")

    status = json.loads((DIST / "seo-status.json").read_text(encoding="utf-8"))
    if status.get("enabled") or status.get("live_allowed"):
        fail("font-sitte must stay disabled until GSC is verified")
    print(
        f"SEO verify ok: {len(font_locs)} font URLs, "
        f"{len(locs(DIST / 'sitemap-categories.xml'))} categories, index + robots"
    )


if __name__ == "__main__":
    main()
