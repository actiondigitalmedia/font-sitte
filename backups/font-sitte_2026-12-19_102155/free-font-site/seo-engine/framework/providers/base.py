import json
from pathlib import Path

from framework.core.result import ProviderResult, utc_now


class Provider:
    name = "base"
    source = "base"

    def fetch(self, site, *, dry_run: bool = True) -> ProviderResult:
        raise NotImplementedError

    def fixture(self, site, name: str | None = None) -> ProviderResult:
        path = self.fixture_path(site, name or self.name)
        if path is None:
            return ProviderResult(
                source=f"{self.source}:fixture",
                fetched_at=utc_now(),
                coverage="fixture",
                rows=[],
                notes=[f"no fixture for {self.name}"],
            )
        payload = json.loads(path.read_text(encoding="utf-8"))
        return ProviderResult(
            source=payload.get("source", f"{self.source}:fixture"),
            fetched_at=payload.get("fetched_at", utc_now()),
            coverage=payload.get("coverage", "fixture"),
            rows=payload.get("rows", []),
            notes=payload.get("notes", []),
        )

    def fixture_path(self, site, name: str) -> Path | None:
        root = Path(site.root)
        for candidate in (
            root / "fixtures" / f"{name}.json",
            root.parent / "fixtures" / f"{name}.json",
        ):
            if candidate.is_file():
                return candidate
        return None


class DisabledProvider(Provider):
    def __init__(self, name: str, reason: str):
        self.name = name
        self.source = name
        self.reason = reason

    def fetch(self, site, *, dry_run: bool = True) -> ProviderResult:
        return ProviderResult(
            source=self.source,
            fetched_at=utc_now(),
            coverage="disabled",
            rows=[],
            notes=[self.reason],
        )
