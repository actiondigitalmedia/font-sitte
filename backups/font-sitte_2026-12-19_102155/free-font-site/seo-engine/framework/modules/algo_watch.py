CHECKS = {
    "link spam": "links.risk",
    "spambrain": "links.risk",
    "core update": "gsc.period_compare",
    "spam update": "content.scaled",
    "site reputation abuse": "content.authorship",
    "scaled content abuse": "content.scaled",
    "expired domain abuse": "links.inventory",
    "ai search": "gsc.ai_appearance",
}


def map_items(items: list) -> list:
    mapped = []
    for item in items:
        title = item.get("title", "").lower()
        checks = [check for needle, check in CHECKS.items() if needle in title]
        mapped.append(
            {
                "date": item.get("date"),
                "title": item.get("title"),
                "source": item.get("source"),
                "checks": checks or ["review"],
            }
        )
    return mapped
