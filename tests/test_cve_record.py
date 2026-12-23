"""Affected and fixed versions, and the shared CVE record reader (offline)."""
import json
import time
from pathlib import Path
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
     ">= 11.1.0, < 11.2", "11.2"),
    ({"version": "5.0", "lessThan": "5.*"}, ">= 5.0, < 6", ""),
    ({"version": "5.0", "lessThanOrEqual": "5.x.*"}, ">= 5.0, up to 5.x.*", ""),
    ({"version": "7.4.1"}, "7.4.1", ""),
    ({"version": ">= 16.1.2, < 16.1.3"}, ">= 16.1.2, < 16.1.3", "16.1.3"),
    ({"version": "<= 16.1.3"}, "<= 16.1.3", ""),
    ({"version": "*"}, "all versions", ""),
])
def test_version_ranges(version, affected, fixed):
    (p,) = cr.packages_from_record(_record(_aff({**version, "status": "affected"})))
    assert (p["affected"], p["fixed"]) == (affected, fixed)


# ── real records: ``affected`` as published, read on 2026-12-23 ───────────────

REAL = json.loads((Path(__file__).parent / "fixtures" / "cve_affected.json").read_text())


def _real(cve):
    return {p["name"]: p for p in cr.packages_from_record({"containers": {"cna": {"affected": REAL[cve]}}}, cve)}


def test_a_branch_hotfix_is_never_named_as_the_fix():
    p = _real("CVE-2026-0322")["Palo Alto Networks PAN-OS"]
    assert ">= 10.2.0, < 10.2.18-h12" in p["affected"]
    assert p["fixed"] == "12.2.4; 12.1.10-h2; 11.2.16; 11.1.16-h3; 10.2.18-h12" and p["branch_fixes"] is True
    page = generate_html_report([{"title": "t", "cve_ids": ["CVE-2026-0322"], "packages": [p]}], "now")
    assert "10.2.7-h38" not in page and "some branches have earlier fixes, see the advisory" in page
    f5 = _real("CVE-2026-145717")["F5 BIG-IP"]          # only hotfixes, in ranges without an end
    assert f5["fixed"] == "" and f5["branch_fixes"] is True


def test_versions_without_a_fix_never_share_a_line_with_a_fix():
    got = [(p["affected"], p["fixed"]) for p in cr.packages_from_record(
        {"containers": {"cna": {"affected": REAL["CVE-2026-41709"]}}}) if p["name"] == "VMware Cloud Foundation"]
    assert got == [("9.1.x.x; 9.0.x.x", ""), (">= 5.x, < 5.2.4", "5.2.4")]


def test_default_status_affected_means_the_gaps_between_fixed_branches():
    p = _real("CVE-2026-46300")["Linux"]
    assert p["affected"].startswith(">= 3.9, < 5.10.257; >= 5.11, < 5.15.208; >= 5.16, < 6.1.174; ")
    assert p["fixed"].startswith("5.10.257; 5.15.208; 6.1.174; ") and p["fixed"].endswith("; …")
    # Ivanti lists only the unaffected versions
    p = _real("CVE-2026-104935")["Ivanti Connect Secure"]
    assert (p["affected"], p["fixed"]) == ("all versions except the fixed ones", "25.1.3.0; 25.1.3.1; 22.8R2.5; 22.7R2.14")
    # Synology's ends are affected by the record's own rule, so nothing is claimed
    assert _real("CVE-2024-10441") == {}


def test_a_fix_that_another_range_lists_as_affected_is_no_fix():
    two = _aff({"version": "1.0", "lessThan": "2.0", "status": "affected"},
               {"version": "2.0", "lessThan": "2.0.5", "status": "affected"})
    (p,) = cr.packages_from_record(_record(two))
    assert (p["affected"], p["fixed"]) == (">= 1.0, < 2.0; >= 2.0, < 2.0.5", "2.0.5")
    # Linux 5.10 ends one range of CVE-2026-53266 and starts another, in a second list
    out = cr.packages_from_record({"containers": {"cna": {"affected": REAL["CVE-2026-53266"]}}})
    assert not [q for q in out if "5.10" in q["fixed"].split("; ")]
    # pre-releases are not compared by number, and one fix per release line stays
    assert not cr.covers("<= 2.0.0-rc.1", "2.0.0") and not cr.covers("< 2.0.0", "2.0.0-rc.1")
    assert "13.1-64.23" in _real("CVE-2026-88771")["Citrix NetScaler ADC"]["fixed"]


def test_a_huge_record_is_read_quickly():
    ranges = [{"version": f"{i}.0", "lessThan": f"{i}.5", "status": "affected"} for i in range(1, 300)]
    started = time.monotonic()
    out = cr.packages_from_record(_record(*[_aff(*ranges)] * 1000, _aff(*ranges * 2, product="Other")))
    assert time.monotonic() - started < 20 and out[0]["fixed"].startswith("1.5; 2.5; ")


def test_a_long_list_is_never_cut_inside_a_version():
    many = _aff(*[{"version": f"{i}.0", "lessThan": f"{i}.{'9' * 60}", "status": "affected"} for i in range(1, 6)])
    (p,) = cr.packages_from_record(_record(many))
    assert all(len(p[k]) <= cr.MAX_FIELD_LEN and p[k].endswith("; …") for k in ("affected", "fixed"))
    assert all(x == "…" or x.endswith("9" * 60) for x in p["fixed"].split("; "))
    assert cr.packages_from_record(_record(_aff({"version": "1.0", "lessThan": "2" * 250, "status": "affected"}))) == []
    assert cr.package("npm", "a", "< 2", "2" * 250)["fixed"] == ""


def test_record_without_usable_versions_gives_nothing():
    for bad in ({}, [], {"containers": []}, {"containers": {"cna": {"affected": "x"}}},
                _record(_aff({"version": "n/a", "status": "affected"}, vendor="n/a", product="n/a")),
                _record(_aff({"version": "3", "status": "unaffected"})),
                _record(_aff({"version": 5, "status": "affected"}, None))):
        assert cr.packages_from_record(bad if isinstance(bad, dict) else {}) == []


def test_everything_from_outside_is_capped():
    many = _record(*[_aff({"version": "1" * 150, "status": "affected"}, product=f"P{i}") for i in range(70)])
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
        {"ecosystem": "npm", "name": "axios", "affected": ">= 1.7.6, < 1.21.0", "fixed": "1.21.0", "cve": "CVE-2026-0001"},
        {"ecosystem": "npm", "name": "old", "affected": "<= 0.9", "fixed": "", "cve": "CVE-2026-0001"}]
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
    assert net.calls == [c for f in findings for c in f["cve_ids"]][:cr.LOOKUPS_PER_RUN]
    assert not any("packages" in f for f in findings)


def test_lookups_go_first_where_they_can_change_the_section(net):
    known = [{"title": "k", "in_kev": True, "cve_ids": [f"CVE-2026-{i:04d}"]} for i in range(cr.LOOKUPS_PER_RUN)]
    new = [{"title": "n", "cve_ids": [f"CVE-2025-{i:04d}"]} for i in range(20)]
    net.records = {f["cve_ids"][0]: _record(AXIOS) for f in known + new}
    cr.annotate_records(known + new, cr.CveRecords())
    assert net.calls[:20] == [f["cve_ids"][0] for f in new] and len(net.calls) == cr.LOOKUPS_PER_RUN
    assert not any("ssvc_unchecked" in f for f in known + new) and "packages" in known[0]


def test_what_was_not_checked_is_said(net):
    not_found = RuntimeError("404")
    not_found.response = SimpleNamespace(status_code=404)
    new = [{"title": f"n{i}", "cve_ids": [f"CVE-2025-{i:04d}"]} for i in range(5)] + [{"title": "no id"}]
    net.records = {f["cve_ids"][0]: _record(AXIOS) for f in new[:-1]} | {"CVE-2025-0001": not_found}
    cr.annotate_records(new, cr.CveRecords(limit=3))
    assert [bool(f.get("ssvc_unchecked")) for f in new] == [False, False, False, True, True, False]
    for out in (generate_html_report(new, "now"), generate_markdown_report(new, "now")):
        assert "could not be checked for 2 of 5 with a CVE" in out.replace("&#x27;", "'")
    assert "could not be checked" not in generate_markdown_report(new[:3], "now")


def test_each_version_line_names_its_cve(net):
    a, b = "CVE-2026-0001", "CVE-2026-0002"
    net.records = {a: _record(AXIOS), b: _record(_aff({"version": "0", "lessThan": "3.0", "status": "affected"}))}
    f = {"title": "two bugs", "cve_ids": [a, b]}
    cr.annotate_records([f], cr.CveRecords())
    assert [(p["cve"], p["fixed"]) for p in f["packages"]] == [(a, "1.21.0"), (b, "3.0")]
    page = generate_markdown_report([f], "now")
    assert f"{a}, axios: " in page and f"{b}, Acme Gateway: " in page
    assert f"{a}, " not in generate_markdown_report([{**f, "cve_ids": [a]}], "now")


def test_two_advisories_for_one_cve_keep_all_packages():
    def adv(name, n, left=0):
        e = {"title": f"critical bug in {name}", "cve_ids": ["CVE-2026-0001"], "source": "GitHub"}
        cr.set_packages(e, [cr.package("npm", f"{name}{i}", "< 2", "2", "CVE-2026-0001") for i in range(n)], left)
        return e
    (f,) = filter_zero_days([adv("foo", 1), adv("foo-server", 1)])
    assert [p["name"] for p in f["packages"]] == ["foo0", "foo-server0"] and "packages_left_out" not in f
    (f,) = filter_zero_days([adv("a", 40, 3), adv("b", 20, 4)])
    assert len(f["packages"]) == 50 and f["packages_left_out"] == 3 + 4 + 10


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
