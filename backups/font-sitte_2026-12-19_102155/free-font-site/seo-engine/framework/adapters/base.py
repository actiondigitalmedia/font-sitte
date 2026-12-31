from dataclasses import dataclass, field


@dataclass
class Change:
    site_id: str
    summary: str
    evidence: str
    source: str
    date: str
    risk: str
    rollback: str
    adapter: str

    def complete(self) -> bool:
        return all([self.site_id, self.summary, self.evidence, self.source, self.date, self.rollback, self.adapter])


@dataclass
class PublishResult:
    adapter: str
    applied: bool
    checklist: list = field(default_factory=list)
    notes: list = field(default_factory=list)


class Adapter:
    name = "base"

    def publish(self, site, change: Change, *, dry_run: bool = True) -> PublishResult:
        raise NotImplementedError
