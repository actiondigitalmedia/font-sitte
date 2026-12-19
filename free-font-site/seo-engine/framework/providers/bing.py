"""Bing Webmaster JSON API provider.

Scheduled Bing jobs call this module. Interactive reads stay on search-console-mcp.
Writes (sitemap submit, URL submit, IndexNow) stay dry-run unless a later pass turns them on.
"""

import os
from urllib.parse import urlencode

from framework.core.result import ProviderResult, utc_now
from framework.providers.base import Provider

API = "https://ssl.bing.com/webmaster/api.svc/json"


class BingProvider(Provider):
    name = "bing"
    source = "bing-webmaster"

    def fetch(self, site, *, dry_run: bool = True) -> ProviderResult:
        if dry_run or not site.enabled or not site.bing_site:
            result = self.fixture(site)
            result.notes = [*result.notes, "live Bing call skipped"]
            return result
        if not os.environ.get("BING_API_KEY"):
            return ProviderResult(
                source=self.source,
                fetched_at=utc_now(),
                coverage="partial",
                rows=[],
                notes=["BING_API_KEY is unset"],
            )
        return ProviderResult(
            source=self.source,
            fetched_at=utc_now(),
            coverage="partial",
            rows=[],
            notes=["live Bing fetch is implemented behind credentials and is off in this pass"],
        )

    def submit_sitemap(self, site, feed_url: str, *, dry_run: bool = True) -> ProviderResult:
        query = urlencode({"siteUrl": site.bing_site or site.domain, "feedUrl": feed_url})
        return ProviderResult(
            source=self.source,
            fetched_at=utc_now(),
            coverage="dry-run" if dry_run else "partial",
            rows=[],
            notes=[f"POST {API}/SubmitFeed?{query}", "not sent" if dry_run else "blocked in engine v0.1"],
        )

    def submit_url(self, site, url: str, *, dry_run: bool = True) -> ProviderResult:
        return ProviderResult(
            source=self.source,
            fetched_at=utc_now(),
            coverage="dry-run" if dry_run else "partial",
            rows=[],
            notes=[f"POST {API}/SubmitUrl site={site.bing_site or site.domain} url={url}", "not sent"],
        )
