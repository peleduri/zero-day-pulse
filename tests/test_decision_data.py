"""CISA decision data: forensic triage, due-date countdown and SSVC (offline)."""
from datetime import date
from unittest import mock

import pytest

from pulse import cve_record as cr
from pulse import intel, report

CISA = {"orgId": cr.CISA_ADP_ORG_ID, "shortName": "CISA-ADP"}


def _metric(exploitation="active", automatable="yes", impact="total", when="2026-12-22T18:42:02Z"):
    # shape of CISA's container in the record of CVE-2026-138442
    return {"other": {"type": "ssvc", "content": {
        "role": "CISA Coordinator", "version": "2.0.3", "timestamp": when,
        "options": [{"Exploitation": exploitation}, {"Automatable": automatable}, {"Technical Impact": impact}]}}}


def _record(*metrics, provider=CISA):
    return {"containers": {"cna": {}, "adp": [
        {"title": "CVE Program Container", "references": []},
        {"title": "CISA ADP Vulnrichment", "providerMetadata": provider,
         "metrics": [*metrics, {"other": {"type": "kev", "content": {"dateAdded": "2026-12-22"}}}]}]}}


ACTIVE = {"exploitation": "active", "automatable": "yes", "technical_impact": "total"}


def test_ssvc_from_the_cisa_container():
    assert cr.ssvc_from_record(_record(_metric())) == ACTIVE


def test_newest_assessment_wins():
    old, new = _metric("poc", when="2026-12-18T00:00:00Z"), _metric()
    assert cr.ssvc_from_record(_record(old, new)) == cr.ssvc_from_record(_record(new, old)) == ACTIVE


@pytest.mark.parametrize("record", [
    {}, {"containers": []}, {"containers": {"adp": "x"}}, _record(),
    _record(_metric(), provider={"orgId": "someone-else", "shortName": "CISA-ADP"}),   # the name is not proof
    _record(_metric("exploited")), _record(_metric(impact=None)),
    _record({"other": {"type": "ssvc", "content": {"options": [{"Exploitation": "active"}]}}}),
])
def test_anything_else_gives_no_ssvc(record):
    assert cr.ssvc_from_record(record) is None


def test_most_urgent_cve_is_shown_never_a_mix(monkeypatch):
    recs = {"CVE-2026-0001": _record(_metric("none", "yes", "total")),
            "CVE-2026-0002": _record(_metric("poc", "no", "partial"))}
    monkeypatch.setattr("pulse.fetch.get", lambda url, **k: mock.Mock(json=lambda: recs[url.rsplit("/", 1)[1]]))
    f = {"cve_ids": list(recs), "packages": [{"name": "kept"}]}
    cr.annotate_records([f], cr.CveRecords())
    assert f["ssvc"] == {"exploitation": "poc", "automatable": "no", "technical_impact": "partial"}
    assert f["packages"] == [{"name": "kept"}]


def test_forensic_triage_from_the_catalog(monkeypatch):
    vulns = [{"cveID": "CVE-2026-0001", "dueDate": "2026-12-01", "forensicTriage": "No"},
             {"cveID": "CVE-2026-0002", "dueDate": "2026-12-25", "forensicTriage": "Yes"},
             {"cveID": "CVE-2021-0003", "dueDate": "2021-12-25"}]
    monkeypatch.setattr("pulse.fetch.get", lambda *a, **k: mock.Mock(json=lambda: {"vulnerabilities": vulns}))
    lookup = intel.load_kev_catalog()[1]
    ids = [["CVE-2026-0001"], ["CVE-2026-0001", "CVE-2026-0002"], ["CVE-2021-0003"], ["CVE-2026-9999"]]
    entries = intel.annotate_kev([{"cve_ids": c} for c in ids], lookup)
    assert [e["kev_forensic_triage"] for e in entries] == [False, True, False, False]


@pytest.mark.parametrize("due, text, overdue", [
    ("2026-12-26", "3 days left", False), ("2026-12-24", "1 day left", False), ("2026-12-23", "due today", False),
    ("2026-12-22", "overdue by 1 day", True), ("2026-11-10", "overdue by 43 days", True)])
def test_countdown_always_comes_with_the_date(monkeypatch, due, text, overdue):
    monkeypatch.setattr(report, "_today", lambda: date(2026, 12, 23))
    f = {"title": "t", "in_kev": True, "kev_due_date": due, "kev_forensic_triage": True, "ssvc": ACTIVE}
    html = report.generate_html_report([f], "now").split("<body>")[1]
    md = report.generate_markdown_report([f], "now")
    assert f"KEV due {due} · {text}" in html
    assert ("badge-overdue" in html) is overdue
    assert f"due {due} ({'⏰ ' if overdue else ''}{text})" in md
    for out in (html, md):
        assert "CISA asks to check for compromise" in out
        assert "exploitation active · automatable yes · technical impact total" in out


def test_nothing_is_shown_without_the_data():
    for f in ({"title": "t"}, {"title": "t", "ssvc": "x", "in_kev": True, "kev_due_date": "soon"}):
        out = report.generate_html_report([f], "now").split("<body>")[1] + report.generate_markdown_report([f], "now")
        assert not any(s in out for s in ("SSVC", "overdue", "days left", "check for compromise"))
