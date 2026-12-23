import json
from datetime import datetime, timedelta, timezone

import pytest

from pulse import history as ph
from pulse.report import generate_changes_markdown, generate_html_report
from pulse.state import diff_state, load_state, save_state

NOW = datetime(2026, 12, 23, 18, 0, tzinfo=timezone.utc)
CVE = "CVE-2026-0001"
KEV = {"kind": "entered_kev", "cve": CVE, "title": "Hostile title", "link": "https://evil.example/",
       "kev_date_added": "2026-12-23", "kev_due_date": "2027-01-13", "kev_ransomware": False}
STACK = {"kind": "new_stack_hit", "cve": CVE, "title": "t", "stack_match": ["secret-product"]}


def _epss(old, new):
    return {"kind": "epss_crossed", "cve": CVE, "threshold": 0.1, "old_epss": old, "new_epss": new}


def _news(title="Acme hacked", **kw):
    return {"kind": "news", "title": title, "link": "https://news.example/a", **kw}


@pytest.fixture
def run(tmp_path):
    def _run(changes=(), breaches=(), run_id="1", now=NOW):
        return ph.record_history(list(changes), list(breaches), run_id, tmp_path / "docs",
                                 str(tmp_path / "h.jsonl"), now)
    _run.file, _run.docs = tmp_path / "h.jsonl", tmp_path / "docs" / "history.json"
    return _run


def test_events_hold_ids_numbers_and_flags_only(run):
    run([KEV, _epss(0.04, 0.2), STACK], [_news(), {"kind": "hibp", "title": "X", "accounts": 5,
                                                  "link": "https://haveibeenpwned.com/Breach/X"}])
    lines = [json.loads(x) for x in run.file.read_text().splitlines()]
    assert lines[0] == {"date": "2026-12-23T18:00:00Z", "run_id": "1", "kind": "entered_kev", "cve": CVE,
                        "kev_date_added": "2026-12-23", "kev_due_date": "2027-01-13", "kev_ransomware": False}
    assert [x["kind"] for x in lines] == ["entered_kev", "epss_crossed", "new_stack_hit"] + ["breach_listed"] * 2
    assert lines[4]["accounts"] == 5
    public = json.loads(run.docs.read_text())
    assert public["events"] == lines[::-1]
    for text in (run.file.read_text(), run.docs.read_text()):
        for private in ("secret-product", "Hostile", "evil.example", "Acme"):
            assert private not in text


def test_repeated_run_adds_nothing(run):
    first = run([KEV, _epss(0.04, 0.2), STACK], [_news()])
    # same run again (scores may have moved), then a later run whose state was never saved
    assert run([KEV, _epss(0.04, 0.3), STACK], [_news()]) == first
    later = NOW + timedelta(hours=6)
    assert run([KEV, _epss(0.04, 0.2), STACK], [_news(link="https://other.example/")], "2", later) == first


SEC = {"kind": "sec", "title": "Acme reported", "link": "https://www.sec.gov/Archives/edgar/data/1/a-index.htm"}


def test_merged_reports_are_listed_once_whoever_leads(run):
    a, b, c = _news("Acme hacked"), _news("Hackers breach Acme"), _news("Acme notifies users")
    first = run(breaches=[{**a, "also": [b]}])
    assert [e["also"] for e in first] == [[ph.breach_id(b)]]
    assert len(run(breaches=[{**b, "also": [c]}], run_id="2")) == 1   # a left the window
    assert len(run(breaches=[c], run_id="3")) == 1                    # then b did
    # a filing is news of its own, once; its headlines are not news again
    assert [e["source"] for e in run(breaches=[{**SEC, "also": [c]}], run_id="4")] == ["news", "sec"]
    assert len(run(breaches=[SEC, a], run_id="5")) == 2
    other = {**SEC, "link": "https://www.sec.gov/Archives/edgar/data/1/b-index.htm"}
    assert len(run(breaches=[other], run_id="6")) == 3


def test_real_second_events_are_kept(run):
    run([_epss(0.04, 0.2), {"kind": "ransomware_flag", "cve": CVE, "kev_ransomware": True}])
    run([_epss(0.05, 0.3), {"kind": "ransomware_flag", "cve": CVE, "kev_ransomware": False}], run_id="2")
    assert len(run([{"kind": "ransomware_flag", "cve": CVE, "kev_ransomware": True}], run_id="3")) == 5


def test_pruned_by_age_and_cap(run, monkeypatch):
    run([KEV])
    assert len(run([], run_id="2", now=NOW + timedelta(days=30))) == 1
    assert run([], run_id="3", now=NOW + timedelta(days=30, seconds=1)) == []
    monkeypatch.setattr(ph, "HISTORY_CAP", 3)
    events = run([{**KEV, "cve": f"CVE-2026-{n}"} for n in range(1000, 1005)], run_id="4")
    assert [e["cve"] for e in events] == ["CVE-2026-1002", "CVE-2026-1003", "CVE-2026-1004"]


def test_corrupt_lines_and_unknown_fields_are_dropped(run):
    good = {"date": "2026-12-23T00:00:00Z", "run_id": "1", "kind": "new_stack_hit", "cve": CVE}
    bad = ["{oops", "[]", "[" * 100_000, json.dumps({**good, "date": "x"}),
           json.dumps({**good, "date": "0001-01-01T00:00:00+14:00"}), json.dumps({**good, "date": "9999-12-31T23:59:59-14:00"}), json.dumps({**good, "kind": "x"}),
           json.dumps({**good, "kind": []}), json.dumps({**good, "cve": "CVE-2026-0001/../x"}),
           json.dumps({**good, "cve": "CVE-٢٠٢٦-٠٠٠١"}), json.dumps({**good, "kind": "breach_listed"})]
    run.file.write_text("\n".join(bad + [json.dumps({**good, "stack_match": ["secret"]})]) + "\n", encoding="utf-8")
    assert run(run_id="2") == [good]
    assert run.file.read_text() == json.dumps(good, sort_keys=True) + "\n"


def test_default_path_and_env(monkeypatch):
    monkeypatch.setenv("PULSE_HISTORY_PATH", "/tmp/x.jsonl")
    assert ph.history_path() == "/tmp/x.jsonl" and ph.history_path("y") == "y"
    monkeypatch.delenv("PULSE_HISTORY_PATH")
    assert ph.history_path() == "state/history.jsonl"


# ── KEV ransomware flag (pulse.state) ────────────────────────────────────────

def _diff(state, flag, listed=True, tmp=None):
    kev = {CVE: {"ransomware": flag}} if listed else {}
    new, changes = diff_state(state, [], None if flag is None else kev, {}, [], now=NOW)
    if tmp:
        save_state(new, tmp)
        new = load_state(tmp)
    return new, [(c["kind"], c.get("kev_ransomware")) for c in changes]


def test_ransomware_flag_change_is_reported_once(tmp_path):
    tmp = str(tmp_path / "s.json")
    old = {"stack_terms_hash": None, "cves": {CVE: {
        "first_seen": NOW.isoformat(), "last_seen": NOW.isoformat(), "in_kev": True, "epss": None,
        "stack_match": [], "stack_terms_hash": None}}}
    state, changes = _diff(old, False, tmp=tmp)
    assert changes == []                                  # older state file: baseline
    state, changes = _diff(state, None, tmp=tmp)
    assert changes == []                                  # catalog failed: value kept
    state, changes = _diff(state, True, tmp=tmp)
    assert changes == [("ransomware_flag", True)]
    state, changes = _diff(state, True, tmp=tmp)
    assert changes == []
    assert _diff(state, False)[1] == [("ransomware_flag", False)]
    state, changes = _diff(state, False, listed=False)
    assert changes == []
    assert _diff(state, True)[1] == [("entered_kev", True)]  # not also a flag change


def test_ransomware_change_is_rendered():
    c = {"kind": "ransomware_flag", "cve": CVE, "kev_ransomware": True}
    for out in (generate_changes_markdown([c]), generate_html_report([], "now", changes=[c])):
        assert f"{CVE} KEV ransomware flag changed: known ransomware use" in out


def test_a_cve_that_is_new_here_and_new_in_kev_is_in_the_history():
    """Run 775: four KEV additions, none of them watched before, and an empty change list."""
    from pulse.history import straight_to_kev
    now = datetime(2026, 12, 23, 18, 39, tzinfo=timezone.utc)
    kev = {"CVE-2026-156441": {"date_added": "2026-12-23", "due_date": "2026-12-26", "ransomware": False},
           "CVE-2026-111497": {"date_added": "2026-10-20", "due_date": "2026-11-10", "ransomware": False},
           "CVE-2026-138442": {"date_added": "2026-12-22", "due_date": "2026-12-25", "ransomware": True},
           "CVE-2026-1": {"date_added": None}}
    old = {"cves": {"CVE-2026-138442": {}}}
    new = {"cves": {c: {} for c in (*kev, "CVE-2026-99999")}}
    assert straight_to_kev(old, new, kev, now) == [
        {"kind": "entered_kev", "cve": "CVE-2026-156441", "kev_date_added": "2026-12-23",
         "kev_due_date": "2026-12-26", "kev_ransomware": False}]
    assert straight_to_kev(None, new, kev, now) == [] == straight_to_kev(old, new, None, now)


from tests.test_critical_path import NOW as RUN_TIME, _kev, site  # noqa: E402,F401  (fixture)


def test_a_full_run_records_a_new_kev_entry_without_a_tracker_comment(site):
    new = f"CVE-{RUN_TIME.year}-44444"
    assert site.run() == 0
    site.net.kev.append(_kev(new))
    assert site.run() == 0
    assert [e["cve"] for e in site.load("docs/history.json")["events"] if e["kind"] == "entered_kev"] == [new]
    assert new in (site.root / "docs/feeds/changes.xml").read_text()
    assert new not in [c["cve"] for c in site.load("reports/changes.json")["changes"]]
