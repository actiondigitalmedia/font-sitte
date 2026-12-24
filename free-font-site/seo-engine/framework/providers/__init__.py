from framework.providers.bing import BingProvider
from framework.providers.free import (
    CommonCrawlProvider,
    CrawlProvider,
    CsvImportProvider,
    Ga4Provider,
    KeywordProvider,
    LighthouseProvider,
    OpenPageRankProvider,
    paid_provider,
)
from framework.providers.gsc import GscProvider
from framework.providers.indexnow import IndexNowProvider
from framework.providers.market import BaiduProvider, NaverProvider, YandexProvider

FREE = {
    "gsc": GscProvider,
    "bing": BingProvider,
    "indexnow": IndexNowProvider,
    "yandex": YandexProvider,
    "naver": NaverProvider,
    "baidu": BaiduProvider,
    "ga4": Ga4Provider,
    "pagerank": OpenPageRankProvider,
    "commoncrawl": CommonCrawlProvider,
    "csv": CsvImportProvider,
    "crawl": CrawlProvider,
    "lighthouse": LighthouseProvider,
    "keywords": KeywordProvider,
}


def build_provider(name: str, site):
    if name in ("serp", "dataforseo"):
        return paid_provider(name, site)
    return FREE[name]()
