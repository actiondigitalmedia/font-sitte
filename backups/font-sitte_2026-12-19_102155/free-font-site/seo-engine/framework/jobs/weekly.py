import json
from pathlib import Path

from framework.modules.algo_watch import map_items
from framework.modules.links import competitor_gap, diff


def run_weekly(site, out_dir: Path, *, dry_run: bool = True) -> dict:
    root = Path(site.root)
    fixture = root / "fixtures"
    previous = json.loads((fixture / "links-previous.json").read_text()) if (fixture / "links-previous.json").is_file() else []
    current = json.loads((fixture / "links.json").read_text()) if (fixture / "links.json").is_file() else []
    items = json.loads((fixture / "algo.json").read_text()) if (fixture / "algo.json").is_file() else []
    competitor_rows = (
        json.loads((fixture / "competitor-links.json").read_text())
        if (fixture / "competitor-links.json").is_file()
        else []
    )
    backlinks = diff(previous, current)
    algo = map_items(items)
    gaps = competitor_gap(competitor_rows, site.domain)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{site.id}-weekly.md"
    lines = [
        f"# Weekly report: {site.id}",
        "",
        f"- Dry-run: {dry_run}",
        f"- Referring domains gained: {len(backlinks['gained'])}",
        f"- Risk flags: {len(backlinks['risks'])}",
        f"- Algorithm items: {len(algo)}",
        f"- Competitor link gaps: {len(gaps)}",
        "",
        "Outreach is not sent by this job.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")
    return {"report": str(path), "algo": algo, "links": backlinks, "gaps": gaps}
