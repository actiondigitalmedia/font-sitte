from framework.adapters.base import Adapter, PublishResult


class ManualAdapter(Adapter):
    name = "manual"

    def publish(self, site, change, *, dry_run: bool = True) -> PublishResult:
        checklist = [
            f"Site: {site.id} ({site.domain})",
            f"CMS: {site.cms}",
            f"Change: {change.summary}",
            f"Evidence: {change.evidence} ({change.source}, {change.date})",
            f"Risk: {change.risk}",
            f"Rollback: {change.rollback}",
            "A person applies this change. The engine does not publish it.",
        ]
        return PublishResult(adapter=self.name, applied=False, checklist=checklist, notes=["checklist only"])


class DryRunAdapter(Adapter):
    name = "dry-run"

    def publish(self, site, change, *, dry_run: bool = True) -> PublishResult:
        return PublishResult(
            adapter=self.name,
            applied=False,
            checklist=[],
            notes=[f"dry-run recorded '{change.summary}' and changed nothing"],
        )


class StubAdapter(Adapter):
    def __init__(self, name: str):
        self.name = name

    def publish(self, site, change, *, dry_run: bool = True) -> PublishResult:
        return PublishResult(
            adapter=self.name,
            applied=False,
            notes=[f"{self.name} adapter is a stub in engine v0.1"],
        )


def adapter_for(site):
    if site.publish_adapter == "manual":
        return ManualAdapter()
    if site.publish_adapter == "dry-run":
        return DryRunAdapter()
    return StubAdapter(site.publish_adapter)
