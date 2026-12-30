"""Fetch Google Fonts metadata from the public fonts.google.com endpoint."""

from __future__ import annotations

import json
from typing import Any

import requests

from utils import (
    RAW_DIR,
    as_tag_list,
    is_commercial_ok,
    normalize_category,
    normalize_license,
    now_iso,
    parse_google_variant_key,
    save_json,
    slugify,
    variant_label,
)

GOOGLE_METADATA_URL = "https://fonts.google.com/metadata/fonts"
LICENSE_DIRS = {"ofl": "OFL", "apache": "Apache-2.0", "ufl": "UFL"}


def _parse_metadata_response(text: str) -> dict[str, Any]:
    # Google prefixes JSON with )]}' to prevent XSSI
    if text.startswith(")]}'"):
        text = text.split("\n", 1)[-1]
    return json.loads(text)


def _dir_key(name: str) -> str:
    """google/fonts folder names are the family name lowercased with spaces/punctuation removed."""
    return "".join(ch for ch in name.lower() if ch.isalnum())


def fetch_license_dirs() -> dict[str, str]:
    """Map folder key -> license dir ('ofl' | 'apache' | 'ufl') from the google/fonts repo tree."""
    import os
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    api = "https://api.github.com/repos/google/fonts/git/trees"
    root = requests.get(f"{api}/main", headers=headers, timeout=60)
    root.raise_for_status()
    out: dict[str, str] = {}
    for node in root.json().get("tree", []):
        if node.get("path") in LICENSE_DIRS and node.get("type") == "tree":
            sub = requests.get(f"{api}/{node['sha']}", headers=headers, timeout=120)
            sub.raise_for_status()
            for child in sub.json().get("tree", []):
                if child.get("type") == "tree":
                    out[child["path"]] = node["path"]
    return out


def _license_dir(family: dict[str, Any], dirs: dict[str, str]) -> tuple[str, str]:
    """Return (license dir, folder key). Unknown families fall back to ofl (most of the catalog)."""
    key = _dir_key(family.get("family", ""))
    return dirs.get(key, "ofl"), key


LICENSE_URLS = {
    "OFL": "https://openfontlicense.org",
    "Apache-2.0": "https://www.apache.org/licenses/LICENSE-2.0",
    "UFL": "https://ubuntu.com/legal/font-licence",
}


def fetch_raw() -> dict[str, Any]:
    resp = requests.get(GOOGLE_METADATA_URL, timeout=120)
    resp.raise_for_status()
    data = _parse_metadata_response(resp.text)
    payload = {
        "fetched_at": now_iso(),
        "source": "google-fonts",
        "url": "https://fonts.google.com",
        "family_count": len(data.get("familyMetadataList", [])),
        "families": data.get("familyMetadataList", []),
    }
    try:
        payload["license_dirs"] = fetch_license_dirs()
    except Exception as exc:  # keep the run going; links fall back to ofl/
        print(f"  ! google/fonts license map unavailable: {exc}")
        payload["license_dirs"] = {}
    save_json(RAW_DIR / "google-fonts.json", payload)
    return payload


def to_catalog_entries(raw: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    if raw is None:
        from utils import load_json

        raw = load_json(RAW_DIR / "google-fonts.json")

    entries: list[dict[str, Any]] = []
    dirs = raw.get("license_dirs") or {}
    for family in raw.get("families", []):
        name = family.get("family", "").strip()
        if not name:
            continue

        slug = slugify(name)
        lic_dir, dir_key = _license_dir(family, dirs)
        license_type = LICENSE_DIRS[lic_dir]
        fonts_meta = family.get("fonts", {}) or {}
        variants = []
        for key in sorted(fonts_meta.keys(), key=lambda k: (parse_google_variant_key(k)[0], parse_google_variant_key(k)[1])):
            weight, style = parse_google_variant_key(key)
            variants.append({
                "name": variant_label(weight, style),
                "weight": weight,
                "style": style,
                "files": {},
            })

        axes = family.get("axes") or []
        designers = [d.get("name", d) if isinstance(d, dict) else str(d) for d in family.get("designers", [])]

        entries.append({
            "id": slug,
            "family_name": name,
            "license_type": license_type,
            "license_url": LICENSE_URLS.get(license_type, "https://openfontlicense.org"),
            "commercial_use": is_commercial_ok(license_type),
            "source": "google-fonts",
            "source_url": f"https://fonts.google.com/specimen/{name.replace(' ', '+')}",
            "foundry": "Google Fonts",
            "designers": designers,
            "category": normalize_category(family.get("category")),
            "subsets": [s for s in family.get("subsets", []) if s != "menu"],
            "tags": as_tag_list(family.get("stroke")),
            "featured": False,
            "featured_lists": [],
            "variable": bool(axes),
            "axes": [
                {
                    "tag": a.get("tag"),
                    "min": a.get("min"),
                    "max": a.get("max"),
                    "default": a.get("defaultValue"),
                }
                for a in axes
            ],
            "popularity": family.get("popularity"),
            "date_added": family.get("dateAdded"),
            "last_modified": family.get("lastModified"),
            "preview_text": "The quick brown fox jumps over the lazy dog",
            "download_url": f"https://github.com/google/fonts/tree/main/{lic_dir}/{dir_key}",
            "github_url": f"https://github.com/google/fonts/tree/main/{lic_dir}/{dir_key}",
            "variants": variants,
        })

    return entries


if __name__ == "__main__":
    raw_data = fetch_raw()
    entries = to_catalog_entries(raw_data)
    print(f"Google Fonts: {len(entries)} families")
