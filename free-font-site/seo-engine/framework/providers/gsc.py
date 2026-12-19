"""Google Search Console provider.

Scheduled jobs call this module. They do not call an MCP server.
Live reads use google-api-python-client and GSC_CREDENTIALS_PATH.
The default scope is webmasters.readonly.
"""

import os
from pathlib import Path

from framework.core.result import ProviderResult, utc_now
from framework.providers.base import Provider

READONLY_SCOPE = "https://www.googleapis.com/auth/webmasters.readonly"


class GscProvider(Provider):
    name = "gsc"
    source = "google-search-console"

    def fetch(self, site, *, dry_run: bool = True) -> ProviderResult:
        if dry_run or not site.live_allowed():
            result = self.fixture(site)
            result.notes = [*result.notes, "live Search Console call skipped"]
            return result
        path = os.environ.get("GSC_CREDENTIALS_PATH", "")
        if not path or not Path(path).is_file():
            return ProviderResult(
                source=self.source,
                fetched_at=utc_now(),
                coverage="partial",
                rows=[],
                notes=["GSC_CREDENTIALS_PATH is unset or missing"],
            )
        return self._live(site, Path(path))

    def _live(self, site, credentials_path: Path) -> ProviderResult:
        from google.oauth2 import service_account
        from googleapiclient.discovery import build

        creds = service_account.Credentials.from_service_account_file(
            str(credentials_path), scopes=[READONLY_SCOPE]
        )
        service = build("searchconsole", "v1", credentials=creds, cache_discovery=False)
        body = {
            "startDate": "2026-11-15",
            "endDate": "2026-12-14",
            "dimensions": ["query", "page", "country", "device"],
            "rowLimit": 1000,
            "dataState": "final",
        }
        response = (
            service.searchanalytics()
            .query(siteUrl=site.gsc_property, body=body)
            .execute()
        )
        rows = []
        for row in response.get("rows", []):
            keys = row.get("keys", [])
            rows.append(
                {
                    "engine": "google",
                    "query": keys[0] if len(keys) > 0 else "",
                    "page": keys[1] if len(keys) > 1 else "",
                    "country": keys[2] if len(keys) > 2 else "",
                    "device": keys[3] if len(keys) > 3 else "",
                    "clicks": row.get("clicks"),
                    "impressions": row.get("impressions"),
                    "ctr": row.get("ctr"),
                    "position": row.get("position"),
                    "position_kind": "search_console_average",
                }
            )
        return ProviderResult(
            source=self.source,
            fetched_at=utc_now(),
            coverage="full" if rows else "partial",
            rows=rows,
            notes=["readonly scope"],
        )
