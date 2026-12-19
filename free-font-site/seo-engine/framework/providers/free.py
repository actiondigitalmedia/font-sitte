"""Free providers. Live network stays off while dry_run is true."""

from framework.core.result import ProviderResult, utc_now
from framework.providers.base import DisabledProvider, Provider


class FixtureProvider(Provider):
    def fetch(self, site, *, dry_run: bool = True) -> ProviderResult:
        result = self.fixture(site)
        if dry_run:
            result.notes = [*result.notes, "live call skipped"]
        return result


class Ga4Provider(FixtureProvider):
    name = "ga4"
    source = "ga4"


class OpenPageRankProvider(FixtureProvider):
    name = "pagerank"
    source = "open-pagerank"


class CommonCrawlProvider(FixtureProvider):
    name = "commoncrawl"
    source = "common-crawl"


class CsvImportProvider(FixtureProvider):
    name = "csv"
    source = "csv-import"


class CrawlProvider(FixtureProvider):
    name = "crawl"
    source = "librecrawl"


class LighthouseProvider(FixtureProvider):
    name = "lighthouse"
    source = "unlighthouse"


class KeywordProvider(FixtureProvider):
    name = "keywords"
    source = "keyword-fixtures"


def paid_provider(name: str, site) -> Provider:
    caps = site.spend_caps
    if name == "serp" and caps.get("serp", 0) <= 0:
        return DisabledProvider("serp", "SERP spend cap is $0")
    if name == "dataforseo" and max(caps.values() or [0]) <= 0:
        return DisabledProvider("dataforseo", "DataForSEO is off and spend caps are $0")
    return DisabledProvider(name, "paid provider stays a stub in engine v0.1")
