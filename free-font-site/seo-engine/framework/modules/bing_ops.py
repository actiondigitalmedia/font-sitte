def summarize(rows: list) -> dict:
    bing_rows = [row for row in rows if row.get("engine") == "bing"]
    return {
        "rows": bing_rows,
        "crawl_issues": [row for row in bing_rows if row.get("crawl_issue")],
        "note": "Bing figures stay labeled bing and are not copied onto Brave",
    }
