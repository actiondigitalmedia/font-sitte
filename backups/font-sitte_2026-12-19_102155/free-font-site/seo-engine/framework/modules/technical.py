def audit(pages: list) -> dict:
    findings = []
    for page in pages:
        url = page.get("url", "")
        if page.get("status") not in (200, 301, 302, 304, 404):
            findings.append({"url": url, "check": "status", "detail": page.get("status")})
        if url.startswith("http://"):
            findings.append({"url": url, "check": "https", "detail": "not https"})
        canonical = page.get("canonical")
        if canonical and canonical != url and page.get("indexable", True):
            findings.append({"url": url, "check": "canonical", "detail": canonical})
        if page.get("robots") == "noindex" and page.get("in_sitemap"):
            findings.append({"url": url, "check": "sitemap", "detail": "noindex url in sitemap"})
        hreflang = page.get("hreflang") or []
        targets = {item.get("lang") for item in hreflang}
        if hreflang and page.get("lang") not in targets:
            findings.append({"url": url, "check": "hreflang", "detail": "missing self reference"})
        vitals = page.get("vitals") or {}
        for metric, limit in (("lcp", 2.5), ("inp", 200), ("cls", 0.1)):
            value = vitals.get(metric)
            if value is not None and value > limit:
                findings.append({"url": url, "check": metric, "detail": value})
    return {"findings": findings, "pages": len(pages)}
