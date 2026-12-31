REQUIRED_BRIEF = (
    "intent",
    "query_cluster",
    "competing_pages",
    "original_specifics",
    "sources",
    "author",
    "internal_links",
    "schema",
)


def check_brief(brief: dict) -> list:
    return [field for field in REQUIRED_BRIEF if not brief.get(field)]


def cannibalization(pages: list) -> list:
    seen: dict[str, list] = {}
    for page in pages:
        query = page.get("primary_query")
        if not query:
            continue
        seen.setdefault(query, []).append(page.get("url"))
    return [
        {"query": query, "urls": urls}
        for query, urls in seen.items()
        if len(urls) > 1
    ]
