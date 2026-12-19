import json
from pathlib import Path

import pytest

from framework.core.registry import load_sites, repo_root
from framework.core.site import SiteConfigError
from framework.jobs.daily import run_site
from framework.jobs.weekly import run_weekly
from framework.modules.algo_watch import map_items
from framework.modules.competitors import gap_score
from framework.modules.content import cannibalization, check_brief
from framework.modules.links import competitor_gap, diff
from framework.modules.ranks import RankError, bucket, ingest
from framework.modules.reach import ecommerce_checks, international_checks, local_checks
from framework.modules.sitemaps import build
from framework.modules.technical import audit
from framework.providers.bing import BingProvider
from framework.providers.indexnow import IndexNowProvider
from framework.schema.validate import load_yaml, validate_data

ROOT = repo_root()


def test_placeholders_are_disabled_and_valid():
    sites = load_sites(ROOT / "sites")
    ids = {site.id for site in sites}
    assert ids == {"font-sitte"}
    assert all(site.live_allowed() is False for site in sites)
    font = next(site for site in sites if site.id == "font-sitte")
    assert font.publish_adapter == "static-git"
    assert font.origin() == "https://actiondigitalmedia.github.io/font-sitte"


def test_cms_none_rejects_wordpress_adapter():
    data = load_yaml(ROOT / "fixtures" / "demo" / "site.yaml")
    data["publish_adapter"] = "wordpress"
    with pytest.raises(SiteConfigError, match="cms none"):
        validate_data(data)


def test_ranks_keep_brave_separate_from_bing():
    rows = ingest(json.loads((ROOT / "fixtures" / "demo" / "fixtures" / "ranks.json").read_text()))
    brave = [row for row in rows if row["engine"] == "brave"]
    bing = [row for row in rows if row["engine"] == "bing"]
    assert brave[0]["position"] is None
    assert brave[0]["position"] != bing[0]["position"]
    assert rows[2]["engine"] == "duckduckgo"
    assert rows[2]["index"] == "bing"
    with pytest.raises(RankError, match="Brave"):
        ingest([
            {
                "keyword": "k",
                "engine": "brave",
                "date": "2026-12-14",
                "position": 9,
                "copied_from": "bing",
                "source": "bad",
            }
        ])
    with pytest.raises(RankError, match="Yahoo Japan"):
        ingest([
            {
                "keyword": "k",
                "engine": "yahoo-japan",
                "date": "2026-12-14",
                "position": 1,
                "source": "bad",
            }
        ])
    assert bucket(2) == "1-3"
    assert bucket(None) == "not_found"


def test_sitemap_filters_and_marks_baidu_unverified():
    site = load_sites(ROOT / "fixtures")[0]
    urls = json.loads((ROOT / "fixtures" / "demo" / "fixtures" / "urls.json").read_text())
    built = build(site, urls)
    assert "http://demo.example/insecure" not in built["files"]["sitemap.xml"]
    assert "https://demo.example/draft" not in built["files"]["sitemap-baidu.xml"]
    assert "sitemap-baidu.xml" in built["files"]
    assert any("unverified" in note for note in built["notes"])
    assert built["robots"].startswith("Sitemap: https://demo.example/sitemap.xml")


def test_sitemap_uses_path_prefixed_base_url():
    site = next(item for item in load_sites(ROOT / "sites") if item.id == "font-sitte")
    urls = [
        {
            "loc": "https://actiondigitalmedia.github.io/font-sitte/",
            "status": 200,
            "indexable": True,
            "family": "pages",
        },
        {
            "loc": "https://actiondigitalmedia.github.io/font-sitte/fonts/inter/",
            "status": 200,
            "indexable": True,
            "family": "fonts",
        },
    ]
    built = build(site, urls)
    assert "sitemap-pages.xml" in built["files"]
    assert "sitemap-fonts.xml" in built["files"]
    assert "https://actiondigitalmedia.github.io/font-sitte/sitemap-pages.xml" in built["files"]["sitemap.xml"]
    assert built["robots"] == "Sitemap: https://actiondigitalmedia.github.io/font-sitte/sitemap.xml\n"


def test_daily_dry_run_writes_report_and_opens_no_pr(tmp_path):
    site = load_sites(ROOT / "fixtures")[0]
    result = run_site(site, dry_run=True)
    assert result["pr_opened"] is False
    assert result["proposals"]
    assert result["publishes"][0].applied is False
    assert "Pull request not opened" in result["report"]
    assert result["results"]["serp"].coverage == "disabled"
    assert result["results"]["dataforseo"].coverage == "disabled"
    assert result["results"]["gsc"].source.startswith("google-search-console")
    bing = BingProvider().submit_sitemap(site, "https://demo.example/sitemap.xml", dry_run=True)
    assert "not sent" in " ".join(bing.notes)
    ping = IndexNowProvider().ping(site, ["https://demo.example/guide"], dry_run=True)
    assert "not sent" in " ".join(ping.notes)
    assert "brave is not an IndexNow target" in " ".join(ping.notes)


def test_modules_on_fixtures(tmp_path):
    site = load_sites(ROOT / "fixtures")[0]
    pages = json.loads((ROOT / "fixtures" / "demo" / "fixtures" / "pages.json").read_text())
    assert audit(pages)["findings"]
    assert cannibalization(pages)
    assert check_brief({})
    score = gap_score({"questions": ["what is it"]}, [{"questions": ["what is it", "how much"]}])
    assert score["evidence_only"] is True
    assert score["source_copy"] is False
    previous = json.loads((ROOT / "fixtures" / "demo" / "fixtures" / "links-previous.json").read_text())
    current = json.loads((ROOT / "fixtures" / "demo" / "fixtures" / "links.json").read_text())
    compared = diff(previous, current)
    assert compared["risks"]
    links = json.loads((ROOT / "fixtures" / "demo" / "fixtures" / "competitor-links.json").read_text())
    assert competitor_gap(links, site.domain)[0]["domain"] == "directory.example"
    assert international_checks(site, pages)["status"] == "checked"
    assert local_checks(site, pages)["status"] == "skipped"
    assert ecommerce_checks(site, pages)["status"] == "skipped"
    algo = map_items(json.loads((ROOT / "fixtures" / "demo" / "fixtures" / "algo.json").read_text()))
    assert "gsc.period_compare" in algo[0]["checks"]
    weekly = run_weekly(site, tmp_path, dry_run=True)
    assert Path(weekly["report"]).is_file()
    assert weekly["gaps"]
