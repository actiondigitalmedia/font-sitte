from pathlib import Path

from framework.schema.validate import load_yaml, validate_data


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def iter_site_files(sites_dir: Path):
    if not sites_dir.is_dir():
        return
    for path in sorted(sites_dir.iterdir()):
        if not path.is_dir() or path.name.startswith("_"):
            continue
        manifest = path / "site.yaml"
        if manifest.is_file():
            yield manifest


def load_sites(sites_dir: Path) -> list:
    sites = []
    for manifest in iter_site_files(sites_dir):
        data = load_yaml(manifest)
        site = validate_data(data, str(manifest))
        site.root = str(manifest.parent)
        if site.id != manifest.parent.name:
            from framework.core.site import SiteConfigError

            raise SiteConfigError(
                f"{manifest}: id {site.id} does not match folder {manifest.parent.name}"
            )
        sites.append(site)
    return sites


def enabled_sites(sites_dir: Path) -> list:
    return [site for site in load_sites(sites_dir) if site.live_allowed()]
