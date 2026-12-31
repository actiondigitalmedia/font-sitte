"""IndexNow change notice. A ping means the URL was received, not indexed.

Brave is not a target. Google is not a target. Yahoo Japan is covered by Google.
"""

import json

from framework.core.result import ProviderResult, utc_now
from framework.providers.base import Provider

ENDPOINT = "https://api.indexnow.org/indexnow"
TARGETS = ("bing", "yandex", "naver", "seznam")


class IndexNowProvider(Provider):
    name = "indexnow"
    source = "indexnow"

    def fetch(self, site, *, dry_run: bool = True) -> ProviderResult:
        return self.ping(site, [], dry_run=dry_run)

    def ping(self, site, urls: list, *, dry_run: bool = True) -> ProviderResult:
        if not site.webmaster.get("indexnow"):
            return ProviderResult(
                source=self.source,
                fetched_at=utc_now(),
                coverage="disabled",
                rows=[],
                notes=["IndexNow is off for this site"],
            )
        targets = [name for name in TARGETS if name == "bing" or site.webmaster.get(name)]
        if site.tracks("seznam"):
            targets.append("seznam")
        origin = site.origin() if hasattr(site, "origin") else f"https://{site.domain}"
        payload = {
            "host": site.domain,
            "keyLocation": f"{origin}/{{key}}.txt",
            "urlList": urls,
        }
        return ProviderResult(
            source=self.source,
            fetched_at=utc_now(),
            coverage="dry-run",
            rows=[{"target": target, "received_only": True} for target in targets],
            notes=[
                f"POST {ENDPOINT} {json.dumps(payload)}",
                "not sent",
                "brave is not an IndexNow target",
                "a successful ping does not mean indexed",
            ],
        )
