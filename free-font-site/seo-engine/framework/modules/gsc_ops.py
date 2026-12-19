def striking_distance(rows: list) -> list:
    found = []
    for row in rows:
        if row.get("engine") not in (None, "google"):
            continue
        position = row.get("position")
        if position is None:
            continue
        if 5 <= position <= 20:
            found.append(row)
    return found


def brand_split(rows: list, brand_terms: list) -> dict:
    brand, nonbrand = [], []
    needles = [term.lower() for term in brand_terms]
    for row in rows:
        query = str(row.get("query") or row.get("keyword") or "").lower()
        if any(term and term in query for term in needles):
            brand.append(row)
        else:
            nonbrand.append(row)
    return {"brand": brand, "nonbrand": nonbrand}


def low_ctr(rows: list, max_ctr: float = 0.02) -> list:
    weak = []
    for row in rows:
        position = row.get("position")
        ctr = row.get("ctr")
        if position is None or ctr is None:
            continue
        if position <= 10 and ctr < max_ctr:
            weak.append(row)
    return weak
