"""Yandex, Naver, and Baidu providers. Off unless the site enables them.

Baidu sitemap-index rejection is unverified. Callers still emit a flat sitemap.
"""

from framework.core.result import ProviderResult, utc_now
from framework.providers.base import Provider


class MarketProvider(Provider):
    flag = ""

    def fetch(self, site, *, dry_run: bool = True) -> ProviderResult:
        if not site.webmaster.get(self.flag):
            return ProviderResult(
                source=self.source,
                fetched_at=utc_now(),
                coverage="disabled",
                rows=[],
                notes=[f"{self.name} is off until this site's markets enable it"],
            )
        result = self.fixture(site)
        result.notes = [*result.notes, "live call skipped"]
        if self.name == "baidu":
            result.notes.append("sitemap index restriction is unverified")
        return result


class YandexProvider(MarketProvider):
    name = "yandex"
    source = "yandex-webmaster"
    flag = "yandex"


class NaverProvider(MarketProvider):
    name = "naver"
    source = "naver-search-advisor"
    flag = "naver"


class BaiduProvider(MarketProvider):
    name = "baidu"
    source = "baidu-search-resource-platform"
    flag = "baidu"
