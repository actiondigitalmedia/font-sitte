import argparse
import json
import sys
from pathlib import Path

from framework.core.registry import enabled_sites, load_sites, repo_root
from framework.core.site import SiteConfigError
from framework.jobs.daily import run_daily
from framework.jobs.weekly import run_weekly
from framework.schema.validate import load_yaml, validate_data

TEMPLATE = """id: {site_id}
domain: {domain}
enabled: false
type: other
cms: none
publish_adapter: manual
reach: national
markets:
  - country: US
    language: en
gsc_property: ""
bing_site: ""
ga4_property: ""
webmaster:
  indexnow: false
  yandex: false
  naver: false
  baidu: false
adsense_account: ""
competitors: []
brand_terms: []
engines:
  - google
  - bing
  - duckduckgo
  - yahoo
  - ecosia
  - brave
kpis:
  striking_distance_top10:
    target: 0
    window_days: 28
  nonbrand_click_growth:
    target: 0
    window_days: 28
  indexed_ratio:
    target: 0
    window_days: 28
  new_referring_domains:
    target: 0
    window_days: 28
spend_caps:
  serp: 0
  keywords: 0
  backlinks: 0
content:
  voice: ""
  authors: []
  publish_rules: []
notes: |
  Placeholder. CMS is unconfirmed until onboarding. cms none means do not assume a CMS.
  Live calls stay off until a Search Console property is verified and enabled is true.
"""


def _cmd_validate(args) -> int:
    root = Path(args.root)
    sites = load_sites(root / "sites")
    print(f"valid sites: {len(sites)}")
    for site in sites:
        print(f"- {site.id} enabled={site.enabled} cms={site.cms} live={site.live_allowed()}")
    return 0


def _cmd_new_site(args) -> int:
    root = Path(args.root)
    dest = root / "sites" / args.site_id
    if dest.exists():
        print(f"{dest} already exists", file=sys.stderr)
        return 1
    dest.mkdir(parents=True)
    for name in ("keywords", "content", "sitemaps", "links", "ranks", "reports"):
        (dest / name).mkdir()
    (dest / "site.yaml").write_text(
        TEMPLATE.format(site_id=args.site_id, domain=args.domain),
        encoding="utf-8",
    )
    (dest / "notes.md").write_text(f"# {args.site_id}\n\nDisabled until Search Console is bound.\n", encoding="utf-8")
    validate_data(load_yaml(dest / "site.yaml"), str(dest / "site.yaml"))
    print(dest)
    return 0


def _cmd_daily(args) -> int:
    root = Path(args.root)
    if args.fixtures:
        sites = load_sites(Path(args.fixtures))
    else:
        sites = enabled_sites(root / "sites")
    result = run_daily(sites, Path(args.out), dry_run=not args.live)
    print(json.dumps({"reports": result["reports"], "pull_requests": result["pull_requests"]}))
    return 0


def _cmd_weekly(args) -> int:
    root = Path(args.root)
    sites = load_sites(Path(args.fixtures) if args.fixtures else root / "sites")
    if not args.fixtures:
        sites = [site for site in sites if site.live_allowed()]
    out = Path(args.out)
    for site in sites:
        result = run_weekly(site, out, dry_run=not args.live)
        print(result["report"])
    if not sites:
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.md").write_text("# Weekly run\n\nNo enabled site.\n", encoding="utf-8")
    return 0


def _cmd_pins(args) -> int:
    root = Path(args.root)
    pins = json.loads((root / "vendor" / "pins.json").read_text(encoding="utf-8"))
    requirements = (root / "requirements.txt").read_text(encoding="utf-8")
    errors = []
    lock_path = root / "requirements.lock"
    lock_text = lock_path.read_text(encoding="utf-8") if lock_path.is_file() else ""
    if not lock_text.strip():
        errors.append("requirements.lock is missing")
    for line in lock_text.splitlines():
        if line.strip() and "==" not in line:
            errors.append(f"unpinned lock line: {line}")
    for name, version in pins["packages"].items():
        needle = f"{name}=={version}"
        if needle not in requirements:
            errors.append(f"requirements.txt missing {needle}")
        if needle.lower() not in lock_text.lower() and name != "pyyaml":
            errors.append(f"requirements.lock missing {needle}")
    if "PyYAML==6.0.5" not in lock_text:
        errors.append("requirements.lock missing PyYAML==6.0.5")
    mcp = (root / ".cursor" / "mcp.json").read_text(encoding="utf-8")
    claude = (root / ".mcp.json").read_text(encoding="utf-8")
    for blob in (mcp, claude):
        if "mcp-search-console==0.6.0" not in blob or "search-console-mcp@2.1.5" not in blob:
            errors.append("MCP config is missing a pinned launch command")
        if "uvx mcp-search-console\"" in blob or "search-console-mcp\"]" in blob:
            errors.append("MCP config has an unpinned launch")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("pins ok")
    return 0


def main(argv=None) -> int:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--root", default=str(repo_root()))
    parser = argparse.ArgumentParser(prog="framework")
    sub = parser.add_subparsers(dest="cmd", required=True)

    validate = sub.add_parser("validate", parents=[common])
    validate.set_defaults(func=_cmd_validate)

    new_site = sub.add_parser("new-site", parents=[common])
    new_site.add_argument("site_id")
    new_site.add_argument("domain")
    new_site.set_defaults(func=_cmd_new_site)

    daily = sub.add_parser("daily", parents=[common])
    daily.add_argument("--fixtures")
    daily.add_argument("--out", required=True)
    daily.add_argument("--live", action="store_true")
    daily.set_defaults(func=_cmd_daily)

    weekly = sub.add_parser("weekly", parents=[common])
    weekly.add_argument("--fixtures")
    weekly.add_argument("--out", required=True)
    weekly.add_argument("--live", action="store_true")
    weekly.set_defaults(func=_cmd_weekly)

    pins = sub.add_parser("pins", parents=[common])
    pins.set_defaults(func=_cmd_pins)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except SiteConfigError as exc:
        print(str(exc), file=sys.stderr)
        return 1
