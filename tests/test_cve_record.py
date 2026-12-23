"""Affected and fixed versions, and the shared CVE record reader (offline)."""
from types import SimpleNamespace
from unittest import mock

import pytest

from pulse import cve_record as cr
from pulse import feeds
from pulse import scoreboard as sb
from pulse.filter import filter_zero_days
from pulse.report import generate_html_report, generate_markdown_report


def _record(*affected, **cna):
    return {"cveMetadata": {"datePublished": "2026-12-01T00:00:00Z"},
            "containers": {"cna": {"affected": list(affected), **cna}}}


def _aff(*versions, vendor="Acme", product="Gateway", **kw):
    return {"vendor": vendor, "product": product, "versions": list(versions), **kw}


AXIOS = _aff({"version": "1.7.6", "lessThan": "1.21.0", "versionType": "semver", "status": "affected"},
             vendor="axios", product="axios")     # from CVE-2026-139876


@pytest.fixture
def net(monkeypatch):
    """Stub network: ``net.records`` maps CVE id -> record or exception."""
    ns = SimpleNamespace(records={}, calls=[])

    def get(url, **kw):
        cve = url.rsplit("/", 1)[1]
        ns.calls.append(cve)
        rec = ns.records.get(cve, RuntimeError("down"))
        if isinstance(rec, Exception):
            raise rec
        return mock.Mock(json=lambda: rec)

    monkeypatch.setattr("pulse.fetch.get", get)
    return ns


@pytest.mark.parametrize("version, affected, fixed", [
    ({"version": "1.7.6", "lessThan": "1.21.0"}, ">= 1.7.6, < 1.21.0", "1.21.0"),
    ({"version": "0", "lessThan": "Zurich Patch 12"}, "< Zurich Patch 12", "Zurich Patch 12"),
    ({"version": "2.0", "lessThanOrEqual": "2.9"}, ">= 2.0, <= 2.9", ""),
    ({"version": "2.0", "lessThan": "*"}, ">= 2.0", ""),
    ({"version": "11.1.0", "lessThan": "11.2", "changes": [{"at": "11.1.4-h7", "status": "unaffected"}]},
     ">= 11.1.0, < 11.2", "11.1.4-h7"),
    ({"version": "7.4.1"}, "7.4.1", ""),
    ({"version": ">= 16.1.2, < 16.1.3"}, ">= 16.1.2, < 16.1.3", "16.1.3"),
    ({"version": "<= 16.1.3"}, "<= 16.1.3", ""),
    ({"version": "*"}, "all versions", ""),
])
def test_version_ranges(version, affected, fixed):
    assert cr.packages_from_record(_record(_aff({**version, "status": "affected"}))) == [
        {"ecosystem": "", "name": "Acme Gateway", "affected": affected, "fixed": fixed}]


def test_record_without_usable_versions_gives_nothing():
    for bad in ({}, [], {"containers": []}, {"containers": {"cna": {"affected": "x"}}},
                _record(_aff({"version": "n/a", "status": "affected"}, vendor="n/a", product="n/a")),
                _record(_aff({"version": "3", "status": "unaffected"})),
                _record(_aff({"version": 5, "status": "affected"}, None))):
        assert cr.packages_from_record(bad if isinstance(bad, dict) else {}) == []


def test_everything_from_outside_is_capped():
    many = _record(*[_aff({"version": "1" * 999, "status": "affected"}, product=f"P{i}") for i in range(70)])
    f = {}
    cr.set_packages(f, cr.packages_from_record(many) * 2)      # repeats do not count
    pkgs = f["packages"]
    assert len(pkgs) == cr.MAX_PACKAGES and f["packages_left_out"] == 70 - cr.MAX_PACKAGES
    assert f"{70 - 3} more in the advisory" in generate_html_report([{"title": "t", **f}], "now")
    assert all(len(v) <= cr.MAX_FIELD_LEN for p in pkgs for v in p.values())


def test_github_packages(monkeypatch):
    vulns = [{"package": {"ecosystem": "npm", "name": "axios"}, "vulnerable_version_range": ">= 1.7.6, < 1.21.0",
              "first_patched_version": "1.21.0"},
             {"package": {"ecosystem": "npm", "name": "old"}, "vulnerable_version_range": "<= 0.9",
              "first_patched_version": None}, {"package": None}, "junk"]
    advs = [{"ghsa_id": "GHSA-1", "cve_id": "CVE-2026-0001", "published_at": "2999-01-01T00:00:00Z",
             "vulnerabilities": vulns}, {"ghsa_id": "GHSA-2", "published_at": "2999-01-01T00:00:00Z"}]
    monkeypatch.setattr("pulse.fetch.get", lambda *a, **k: mock.Mock(json=lambda: advs))
    first, second = feeds.fetch_github_advisories(24)
    assert first["packages"] == [
        {"ecosystem": "npm", "name": "axios", "affected": ">= 1.7.6, < 1.21.0", "fixed": "1.21.0"},
        {"ecosystem": "npm", "name": "old", "affected": "<= 0.9", "fixed": ""}]
    assert second["packages"] == []


def test_an_advisory_with_many_packages_is_kept_whole_or_counted(monkeypatch):
    def adv(n):
        return {"ghsa_id": "GHSA-1", "summary": "critical", "cve_id": "CVE-2026-0001", "published_at": "2999-01-01T00:00:00Z",
                "vulnerabilities": [{"package": {"ecosystem": "npm", "name": f"p{i}"}, "vulnerable_version_range": "< 2"}
                                    for i in range(n)]}
    monkeypatch.setattr("pulse.fetch.get", lambda *a, **k: mock.Mock(json=lambda: [adv(12), adv(60)]))
    small, big = feeds.fetch_github_advisories(24)
    assert len(small["packages"]) == 12 and "packages_left_out" not in small
    news = {"title": "Zero-day", "cve_ids": ["CVE-2026-0001"], "source": "News"}
    (merged,) = filter_zero_days([news, big])
    assert len(merged["packages"]) == 50 and merged["packages_left_out"] == 10


def test_merged_advisory_keeps_its_versions():
    pkgs = [{"ecosystem": "npm", "name": "axios", "affected": "< 2", "fixed": "2"}]
    news = {"title": "Axios zero-day", "cve_ids": ["CVE-2026-0001"], "source": "News"}
    ghsa = {"title": "Axios critical bug", "cve_ids": ["CVE-2026-0001"], "source": "GitHub", "packages": pkgs}
    out = filter_zero_days([news, ghsa])
    assert [f["title"] for f in out] == ["Axios zero-day"] and out[0]["packages"] == pkgs


def test_lookup_is_shared_with_beat_kev(net):
    net.records["CVE-2026-0001"] = _record(AXIOS)
    row = {"cve": "CVE-2026-0001", "kev_date_added": "2026-12-16", "cve_year": 2026, "bucket": "missed"}
    records = cr.CveRecords()
    notes = sb.update_annotations([row], sb._parse_day("2026-11-18"), {}, records)
    f = {"cve_ids": ["CVE-2026-0001"]}
    cr.annotate_records([f], records)
    assert notes["CVE-2026-0001"]["cve_published"] == "2026-12-01"
    assert f["packages"][0]["fixed"] == "1.21.0"
    assert net.calls == ["CVE-2026-0001"]


def test_one_limit_for_all_callers(net):
    findings = [{"cve_ids": [f"CVE-2026-{i:04d}", f"CVE-2025-{i:04d}"]} for i in range(100)]
    net.records = {c: _record() for f in findings for c in f["cve_ids"]}
    cr.annotate_records(findings, cr.CveRecords())
    assert net.calls == [f["cve_ids"][0] for f in findings[:cr.LOOKUPS_PER_RUN]]
    assert not any("packages" in f for f in findings)


def test_outage_stops_early_but_unknown_ids_do_not(net):
    findings = [{"cve_ids": [f"CVE-2026-{i:04d}"]} for i in range(10)]
    cr.annotate_records(findings, cr.CveRecords())
    assert len(net.calls) == cr.STOP_AFTER
    net.calls.clear()
    not_found = RuntimeError("404")
    not_found.response = SimpleNamespace(status_code=404)
    net.records = {f["cve_ids"][0]: not_found for f in findings}
    net.records["CVE-2026-0009"] = _record(AXIOS)
    cr.annotate_records(findings, cr.CveRecords())
    assert len(net.calls) == 10 and "packages" in findings[9]


def test_card_says_check_and_escapes():
    f = {"title": "t", "cve_ids": ["CVE-2026-0001"], "packages": [
        {"ecosystem": "npm", "name": "<b>axios</b>", "affected": ">= 1.7.6, < 1.21.0", "fixed": "1.21.0"},
        {"name": "b", "affected": "<= 2"}, {"name": "c"}, {"name": "d"}, {"name": "e"}]}
    html, md = generate_html_report([f], "now"), generate_markdown_report([f], "now")
    assert "Affected / Fixed (check your version):" in html and "Affected / Fixed (check your version):" in md
    assert "npm &lt;b&gt;axios&lt;/b&gt;: &gt;= 1.7.6, &lt; 1.21.0 → fixed in 1.21.0" in html
    assert "<b>axios" not in html + md
    for out in (html, md):
        assert "no fixed version listed" in out and "2 more in the advisory" in out
        assert "vulnerable version" not in out.lower()
    assert "Affected / Fixed" not in generate_html_report([{"title": "t", "packages": "junk"}], "now")
