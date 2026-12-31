import json
from pathlib import Path

from framework.adapters.base import Change
from framework.adapters.manual import adapter_for
from framework.modules.bing_ops import summarize as bing_summary
from framework.modules.links import diff as link_diff
from framework.modules.ranks import ingest
from framework.modules.sitemaps import build as build_sitemap
from framework.providers import build_provider
from framework.reports.writer import render_report

PROVIDER_NAMES = (
    "gsc",
    "bing",
    "indexnow",
    "ga4",
    "pagerank",
    "commoncrawl",
    "csv",
    "crawl",
    "lighthouse",
    "keywords",
    "yandex",
    "naver",
    "baidu",
    "serp",
    "dataforseo",
)


def _load(path: Path, default):
    if not path.is_file():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def run_site(site, *, dry_run: bool = True) -> dict:
    root = Path(site.root)
    results = {}
    for name in PROVIDER_NAMES:
        results[name] = build_provider(name, site).fetch(site, dry_run=dry_run)

    rank_rows = ingest(_load(root / "fixtures" / "ranks.json", []))
    links_now = _load(root / "fixtures" / "links.json", [])
    links_prev = _load(root / "fixtures" / "links-previous.json", [])
    compared = link_diff(links_prev, links_now)
    urls = _load(root / "fixtures" / "urls.json", [])
    sitemap = build_sitemap(site, urls) if urls else {"files": {}, "notes": [], "robots": ""}
    bing = bing_summary(results["bing"].rows)

    proposals = []
    raw_proposals = _load(root / "fixtures" / "proposals.json", [])
    for raw in raw_proposals:
        change = Change(
            site_id=site.id,
            summary=raw["summary"],
            evidence=raw["evidence"],
            source=raw["source"],
            date=raw["date"],
            risk=raw.get("risk", "low"),
            rollback=raw["rollback"],
            adapter=site.publish_adapter,
        )
        if change.complete():
            proposals.append(change)

    publishes = []
    if proposals:
        adapter = adapter_for(site)
        for change in proposals:
            publishes.append(adapter.publish(site, change, dry_run=True))

    pr_opened = False
    if not dry_run and proposals:
        pr_opened = False  # a person opens or merges; this pass never auto-opens
    report = render_report(site, results, rank_rows, compared, proposals if not dry_run else [])
    if dry_run and proposals:
        report += "\n## Dry-run proposals held\n"
        report += "\n".join(f"- {change.summary}" for change in proposals)
        report += "\n- Pull request not opened because dry-run is on.\n"

    return {
        "report": report,
        "results": results,
        "ranks": rank_rows,
        "links": compared,
        "sitemap": sitemap,
        "bing": bing,
        "proposals": proposals,
        "publishes": publishes,
        "pr_opened": pr_opened,
    }


def run_daily(sites: list, out_dir: Path, *, dry_run: bool = True) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    opened = []
    for site in sites:
        if not site.enabled and not Path(site.root, "fixtures").is_dir():
            continue
        result = run_site(site, dry_run=dry_run)
        path = out_dir / f"{site.id}.md"
        path.write_text(result["report"], encoding="utf-8")
        written.append(str(path))
        if result["pr_opened"]:
            opened.append(site.id)
    summary = out_dir / "index.md"
    body = ["# Daily run", "", f"- Dry-run: {dry_run}", f"- Reports: {len(written)}", f"- Pull requests: {len(opened)}"]
    if not written:
        body.append("- No enabled site and no fixture site. Nothing was submitted.")
    summary.write_text("\n".join(body) + "\n", encoding="utf-8")
    return {"reports": written, "pull_requests": opened, "dry_run": dry_run}
