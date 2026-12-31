def local_checks(site, pages: list) -> dict:
    if site.reach != "local":
        return {"status": "skipped", "reason": "reach is not local"}
    missing = [key for key in ("gbp_location_id", "service_area", "nap") if not site.local.get(key)]
    schema_gaps = [
        page.get("url")
        for page in pages
        if page.get("type") == "location" and "LocalBusiness" not in (page.get("schema") or [])
    ]
    return {"status": "checked", "missing_profile": missing, "schema_gaps": schema_gaps}


def international_checks(site, pages: list) -> dict:
    if site.reach != "international":
        return {"status": "skipped", "reason": "reach is not international"}
    gaps = []
    for page in pages:
        langs = {item.get("lang") for item in page.get("hreflang") or []}
        for market in site.markets:
            code = f"{market['language']}-{market['country']}"
            if code not in langs and market["language"] not in langs:
                gaps.append({"url": page.get("url"), "market": code})
    return {"status": "checked", "hreflang_gaps": gaps}


def ecommerce_checks(site, pages: list) -> dict:
    if site.type != "ecommerce":
        return {"status": "skipped", "reason": "type is not ecommerce"}
    gaps = []
    for page in pages:
        if page.get("type") != "product":
            continue
        schema = page.get("schema") or []
        if "Product" not in schema or "Offer" not in schema:
            gaps.append(page.get("url"))
    return {"status": "checked", "product_schema_gaps": gaps}
