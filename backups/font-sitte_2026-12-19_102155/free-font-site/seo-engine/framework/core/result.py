from dataclasses import dataclass, field
from datetime import datetime, timezone


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


@dataclass
class ProviderResult:
    source: str
    fetched_at: str
    coverage: str
    rows: list = field(default_factory=list)
    notes: list = field(default_factory=list)

    def as_dict(self) -> dict:
        return {
            "source": self.source,
            "fetched_at": self.fetched_at,
            "coverage": self.coverage,
            "rows": self.rows,
            "notes": self.notes,
        }
