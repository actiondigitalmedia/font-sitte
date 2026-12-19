def diff(previous: list, current: list) -> dict:
    prev = {row["domain"]: row for row in previous}
    curr = {row["domain"]: row for row in current}
    gained = sorted(set(curr) - set(prev))
    lost = sorted(set(prev) - set(curr))
    spikes = []
    for domain, row in curr.items():
        before = prev.get(domain, {}).get("referring_domains", 0)
        after = row.get("referring_domains", 0)
        if after - before >= 20:
            spikes.append({"domain": domain, "before": before, "after": after, "flag": "referring-domain spike"})
        before_anchor = prev.get(domain, {}).get("exact_match_anchors", 0)
        after_anchor = row.get("exact_match_anchors", 0)
        if after_anchor - before_anchor >= 10:
            spikes.append({"domain": domain, "flag": "exact-match anchor jump"})
    return {"gained": gained, "lost": lost, "risks": spikes}


def competitor_gap(rows: list, our_domain: str) -> list:
    """Domains linking to two or more competitors and not to us."""
    by_domain: dict[str, set] = {}
    for row in rows:
        by_domain.setdefault(row["domain"], set()).add(row["target"])
    gaps = []
    for domain, targets in sorted(by_domain.items()):
        others = targets - {our_domain}
        if our_domain not in targets and len(others) >= 2:
            gaps.append({"domain": domain, "links_to": sorted(others)})
    return gaps
