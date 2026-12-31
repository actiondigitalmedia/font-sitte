"""Rank store.

One row is keyword + engine + market + device + date.
Google Search Console average position is not a live SERP position.
DuckDuckGo, Yahoo, and Ecosia are Bing-index until an independent check exists.
Brave is never copied from Bing. Yahoo Japan is not a series.
"""

from framework.core.site import BING_INDEX_ENGINES

BUCKETS = ((3, "1-3"), (10, "4-10"), (20, "11-20"))


class RankError(ValueError):
    pass


def bucket(position) -> str:
    if position is None:
        return "not_found"
    for limit, label in BUCKETS:
        if position <= limit:
            return label
    return "not_found"


def normalize(row: dict) -> dict:
    engine = row.get("engine")
    if engine == "yahoo-japan":
        raise RankError("Yahoo Japan is covered by Google, not a separate series")
    if engine == "brave" and row.get("copied_from") == "bing":
        raise RankError("Brave rows cannot be copied from Bing")
    if engine in BING_INDEX_ENGINES and row.get("index") not in (None, "bing"):
        raise RankError(f"{engine} must be labeled as Bing-index until an independent check exists")
    position = row.get("position")
    item = {
        "keyword": row["keyword"],
        "engine": engine,
        "market": row.get("market", ""),
        "device": row.get("device", "desktop"),
        "date": row["date"],
        "position": position,
        "position_kind": row.get("position_kind", "live_serp"),
        "competitor_position": row.get("competitor_position"),
        "competitor": row.get("competitor", ""),
        "bucket": bucket(position),
        "coverage": row.get("coverage", "partial" if position is None else "full"),
        "source": row["source"],
        "index": "bing" if engine in BING_INDEX_ENGINES else row.get("index", "own"),
    }
    ours = item["position"]
    theirs = item["competitor_position"]
    item["gap"] = None if ours is None or theirs is None else ours - theirs
    if row.get("share_of_voice") is not None:
        item["share_of_voice"] = row["share_of_voice"]
        item["share_of_voice_label"] = "estimate"
    return item


def ingest(rows: list) -> list:
    return [normalize(row) for row in rows]


def report_window(history: list, keyword: str, engine: str, days: list | None = None) -> dict:
    days = days or [7, 28, 90]
    series = [
        row
        for row in history
        if row["keyword"] == keyword and row["engine"] == engine and row["position"] is not None
    ]
    series.sort(key=lambda row: row["date"])
    latest = series[-1]["position"] if series else None
    windows = {}
    for day in days:
        windows[str(day)] = {
            "latest": latest,
            "rows": len(series),
            "note": "history is append-only; keyword removal does not delete rows",
        }
    return {"keyword": keyword, "engine": engine, "windows": windows}
