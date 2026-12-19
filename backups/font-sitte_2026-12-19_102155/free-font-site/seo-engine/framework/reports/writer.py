from framework.modules.gsc_ops import brand_split, low_ctr, striking_distance


def kpi_lines(site, google_rows: list, link_diff: dict) -> list:
    striking = striking_distance(google_rows)
    split = brand_split(google_rows, site.brand_terms)
    lines = []
    targets = {
        "striking_distance_top10": len(striking),
        "nonbrand_click_growth": sum(row.get("clicks") or 0 for row in split["nonbrand"]),
        "indexed_ratio": None,
        "new_referring_domains": len(link_diff.get("gained", [])),
    }
    for name, actual in targets.items():
        kpi = site.kpis[name]
        if actual is None:
            lines.append(f"- {name}: no measurement, target {kpi['target']} over {kpi['window_days']} days")
            continue
        lines.append(
            f"- {name}: {actual} against target {kpi['target']} over {kpi['window_days']} days"
        )
    return lines


def render_report(site, results: dict, rank_rows: list, link_diff: dict, proposals: list) -> str:
    google_rows = results.get("gsc").rows if results.get("gsc") else []
    lines = [
        f"# Daily report: {site.id}",
        "",
        f"- Domain: {site.domain}",
        f"- CMS: {site.cms}",
        f"- Adapter: {site.publish_adapter}",
        f"- Enabled for live calls: {site.live_allowed()}",
        "",
        "## Providers",
    ]
    for name, result in results.items():
        lines.append(
            f"- {name}: {len(result.rows)} rows, coverage {result.coverage}, source {result.source}"
        )
    lines.extend(["", "## KPIs", *kpi_lines(site, google_rows, link_diff)])
    lines.extend(
        [
            "",
            "## Ranks",
            f"- Rows: {len(rank_rows)}",
            f"- Brave rows: {sum(1 for row in rank_rows if row['engine'] == 'brave')}",
            f"- Bing-index rows: {sum(1 for row in rank_rows if row['index'] == 'bing')}",
            f"- Low CTR pages: {len(low_ctr(google_rows))}",
            "",
            "## Proposals",
        ]
    )
    if not proposals:
        lines.append("- None. No pull request.")
    else:
        for change in proposals:
            lines.append(f"- {change.summary} ({change.source}, {change.date})")
    lines.append("")
    return "\n".join(lines)
