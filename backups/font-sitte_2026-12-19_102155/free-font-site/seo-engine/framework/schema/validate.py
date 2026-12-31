import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

from framework.core.site import (
    BING_INDEX_ENGINES,
    CMS_ADAPTERS,
    MARKET_ENGINES,
    Site,
    SiteConfigError,
)

SCHEMA_PATH = Path(__file__).with_name("site.schema.json")


def load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def load_yaml(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SiteConfigError(f"{path} must be a mapping")
    return data


def validate_data(data: dict, path: str = "site.yaml") -> Site:
    validator = Draft202012Validator(load_schema())
    errors = sorted(validator.iter_errors(data), key=lambda err: list(err.path))
    if errors:
        detail = "; ".join(err.message for err in errors)
        raise SiteConfigError(f"{path}: {detail}")

    cms = data["cms"]
    adapter = data["publish_adapter"]
    if adapter not in CMS_ADAPTERS[cms]:
        allowed = ", ".join(sorted(CMS_ADAPTERS[cms]))
        raise SiteConfigError(
            f"{path}: cms {cms} cannot use publish_adapter {adapter}. Use one of: {allowed}"
        )

    if data["reach"] == "local":
        local = data.get("local") or {}
        missing = [key for key in ("gbp_location_id", "service_area", "nap") if not local.get(key)]
        if missing:
            raise SiteConfigError(f"{path}: local reach requires {', '.join(missing)}")

    countries = {market["country"].lower() for market in data["markets"]}
    for engine in data["engines"]:
        if engine in MARKET_ENGINES and not (countries & MARKET_ENGINES[engine]):
            raise SiteConfigError(
                f"{path}: engine {engine} needs a matching market country"
            )
        if engine in BING_INDEX_ENGINES and "bing" not in data["engines"]:
            raise SiteConfigError(f"{path}: {engine} is a Bing-index engine and needs bing")

    if "yahoo-japan" in data["engines"]:
        raise SiteConfigError(f"{path}: Yahoo Japan is covered by Google, not a separate engine")

    webmaster = data["webmaster"]
    if webmaster["baidu"] and "baidu" not in data["engines"]:
        raise SiteConfigError(f"{path}: Baidu webmaster flag requires the baidu engine")
    if webmaster["yandex"] and "yandex" not in data["engines"]:
        raise SiteConfigError(f"{path}: Yandex webmaster flag requires the yandex engine")
    if webmaster["naver"] and "naver" not in data["engines"]:
        raise SiteConfigError(f"{path}: Naver webmaster flag requires the naver engine")

    return Site(
        id=data["id"],
        domain=data["domain"],
        enabled=data["enabled"],
        type=data["type"],
        cms=data["cms"],
        publish_adapter=adapter,
        reach=data["reach"],
        markets=data["markets"],
        engines=list(data["engines"]),
        kpis=data["kpis"],
        spend_caps=data["spend_caps"],
        webmaster=webmaster,
        content=data["content"],
        local=data.get("local") or {},
        gsc_property=data.get("gsc_property") or "",
        bing_site=data.get("bing_site") or "",
        ga4_property=data.get("ga4_property") or "",
        adsense_account=data.get("adsense_account") or "",
        competitors=list(data.get("competitors") or []),
        brand_terms=list(data.get("brand_terms") or []),
        notes=data.get("notes") or "",
        base_url=(data.get("base_url") or "").rstrip("/"),
    )
