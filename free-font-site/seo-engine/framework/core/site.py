from dataclasses import dataclass, field


class SiteConfigError(ValueError):
    pass


CMS_ADAPTERS = {
    "none": {"manual", "dry-run"},
    "wordpress": {"manual", "dry-run", "wordpress"},
    "woocommerce": {"manual", "dry-run", "wordpress"},
    "static": {"manual", "dry-run", "static-git"},
    "custom": {"manual", "dry-run", "custom"},
    "other": {"manual", "dry-run", "custom"},
}

MARKET_ENGINES = {
    "yandex": {"ru", "by", "kz"},
    "naver": {"kr"},
    "baidu": {"cn"},
    "seznam": {"cz"},
}

BING_INDEX_ENGINES = {"duckduckgo", "yahoo", "ecosia"}


@dataclass
class Site:
    id: str
    domain: str
    enabled: bool
    type: str
    cms: str
    publish_adapter: str
    reach: str
    markets: list
    engines: list
    kpis: dict
    spend_caps: dict
    webmaster: dict
    content: dict
    local: dict = field(default_factory=dict)
    gsc_property: str = ""
    bing_site: str = ""
    ga4_property: str = ""
    adsense_account: str = ""
    competitors: list = field(default_factory=list)
    brand_terms: list = field(default_factory=list)
    notes: str = ""
    root: str = ""
    base_url: str = ""

    def origin(self) -> str:
        if self.base_url:
            return self.base_url.rstrip("/")
        return f"https://{self.domain}"

    def live_allowed(self) -> bool:
        return bool(self.enabled and self.gsc_property)

    def tracks(self, engine: str) -> bool:
        return engine in self.engines
