"""A run at every limit at once must still publish: each capped output gives something up."""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import pytest

import main as main_mod
from pulse import exploited_lists, report, scoreboard as sb
from pulse.cve_record import MAX_PACKAGES, package, set_packages
from scripts import validate_artifact as va

NOW = datetime.now(timezone.utc)
WIDE = "\U0001f600"         # 1 character, 12 bytes in JSON
SOURCES = 12
KNOWN = [f"CVE-{NOW.year}-{i}" for i in range(20000, 21000)]


def _entries():
    out = []
    for s in range(SOURCES):
        for i in range(300):
            n = s * 300 + i
            e = {"title": f"Acme CVE bug exploited in attacks, hackers breach Acme{n} {n} data breach confirms " + WIDE * 900,
                 "summary": "&" * 2000, "id": "x" * 2000, "link": f"https://n{s}.example/{n}?" + "&" * 1950,
                 "published": NOW.isoformat(), "source": f"S{s}", "tags": ["news"],
                 "cve_ids": [KNOWN[n]] if n < 1000 else [] if n % 3 == 0 else [f"CVE-{NOW.year}-{30000 + n}"]}
            if n < 60:
                set_packages(e, [package("npm", f"{k}" + WIDE * 190, "&" * 199, "&" * 199, e["cve_ids"][0]) for k in range(70)])
            out.append(e)
    return out


@pytest.fixture(scope="module")
def tree(tmp_path_factory):
    """One run of main.py on far more text than can be published."""
    d = tmp_path_factory.mktemp("big")
    s = d / "state"
    s.mkdir()
    old = (NOW - timedelta(days=60)).date()
    seen = (NOW - timedelta(days=2)).isoformat()
    sources = [f"source with a long name {i} " + "x" * 60 for i in range(34)]
    (s / "last_run.json").write_text(json.dumps({"cves": {c: {
        "first_seen": seen, "last_seen": seen, "in_kev": False, "epss": 0.01, "sources": sources} for c in KNOWN}}))
    (s / "kev_scoreboard.jsonl").write_text(json.dumps({"go_live": old.isoformat()}) + "\n" + "".join(
        json.dumps({"cve": f"CVE-2024-{i}", "kev_date_added": old.isoformat(), "vendor": "V" * 200, "product": "P" * 200,
                    "bucket": "earlier", "lead_days": 3, "link": "https://l.example/" + "x" * 480}) + "\n"
        for i in range(10000, 16000)))
    (s / "first_signal.json").write_text(json.dumps({f"CVE-2025-{i}": {
        "observed_at": seen, "source": f"S{i % 40}", "link": "https://l.example/" + "x" * 1900} for i in range(10000, 16000)}))
    kev = [{"cveID": c, "dateAdded": NOW.date().isoformat(), "vendorProject": WIDE * 900, "product": WIDE * 900,
            "dueDate": NOW.date().isoformat()} for c in KNOWN]
    claims = {f"CVE-2025-{i}": {"by": exploited_lists.ENISA, "date": "2025-12-01",
                                "link": exploited_lists.ENTRY_URL + "d3c1ab18-d881-4e6a-95b3-9538aa6be790"} for i in range(10000, 16000)}

    def get(url, **k):
        if url.startswith("https://api.first.org/"):
            rows = [{"cve": c, "epss": "0.9", "percentile": "0.9"} for c in url.split("cve=")[1].split(",")]
            return mock.Mock(json=lambda: {"data": rows})
        if k.get("params", {}).get("type") == "malware":
            page = int(k["params"].get("after", 0))
            ids = [f"GHSA-2222-22{a}{b}-222{c}" for a in "23456" for b in "2345" for c in "23456"]
            advisories = [{"type": "malware", "ghsa_id": ghsa, "published_at": NOW.isoformat(), "vulnerabilities": [
                {"package": {"ecosystem": "npm", "name": f"{page}-{i}" + '"' * 300},
                 "vulnerable_version_range": '"' * 300} for i in range(50)]} for ghsa in ids]
            return mock.Mock(json=lambda: advisories, links={"next": {"url": f"https://x.test/?after={page + 1}"}})
        raise RuntimeError("offline")

    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("GITHUB_RUN_ID", "1")
        mp.setattr("pulse.fetch.get", get)
        mp.setattr("pulse.breaches.time.sleep", lambda s: None)
        mp.setattr("pulse.feeds.collect_all_feeds", lambda **k: _entries())
        mp.setattr("pulse.intel.load_kev_catalog", lambda: (kev, {k["cveID"]: {"due_date": k["dueDate"], "vendor": k["vendorProject"]} for k in kev}))
        mp.setattr(exploited_lists, "load_claims", lambda *a, **k: claims)
        mp.setattr("pulse.filter.load_my_stack", lambda: ["acme"])
        mp.setattr("pulse.breaches.load_config", lambda: {"breach_disclosures": {
            "sec_enabled": False, "incident_terms": ["data breach"], "disclosure_terms": ["confirms"]}})
        mp.setattr("pulse.campaigns.load_config", lambda: {"campaigns": [
            {"name": f"C{i}", "aliases": ["acme"], "max_headlines": 1000} for i in range(5)]})
        assert main_mod.main(["--output-dir", str(d / "reports"), "--state-file", str(s / "last_run.json"),
                              "--signals-file", str(s / "first_signal.json"), "--scoreboard-file", str(s / "kev_scoreboard.jsonl"),
                              "--health-file", str(s / "feed_health.json"), "--history-file", str(s / "history.jsonl")]) == 0
    return d


def test_the_gate_accepts_the_run(tree, tmp_path):
    assert va.main(["pack", str(tree), str(tmp_path / "out"), "--run-id", "1"]) == 0
    assert sum(p.stat().st_size for p in (tmp_path / "out").rglob("*") if p.is_file()) < va.MAX_TOTAL


@pytest.mark.parametrize("name", [*va.FILES, *va.DIRS])
def test_every_capped_output_is_there_and_under_its_cap(tree, name):
    """A new file on the gate's list has to survive a run of this size too."""
    if name == "state/kev_annotations.json":
        pytest.skip("only dates, one per scoreboard row; the network is down here")
    p = tree / name
    if name == "docs/agent/v1" and not p.exists():
        pytest.skip("not in this version")
    files = list(p.iterdir()) if name in va.DIRS else [p]
    assert files and all(f.stat().st_size <= va.rule(f.relative_to(tree).as_posix())[1] for f in files)


def test_what_is_left_out_is_said(tree):
    data = json.loads((tree / "docs" / "latest.json").read_text())
    assert data["findings"] and data["findings_left_out"] + len(data["findings"]) == data["total"]
    for page in ("reports/latest.md", "docs/index.html"):
        assert "more findings are not shown here" in (tree / page).read_text()
    assert json.loads((tree / "docs" / "scoreboard.json").read_text())["rows_left_out"] > 0
    malware = json.loads((tree / "docs" / "malware.json").read_text())
    assert malware["reports"] and malware["reports_left_out"] + len(malware["reports"]) == malware["total"]
    assert malware["complete"] is False
    row = json.loads((tree / "state" / "kev_scoreboard.jsonl").read_text().splitlines()[-1])
    assert len(json.dumps(row["vendor"])) <= 202


def test_a_normal_run_loses_nothing():
    items = [{"title": "t" * 300, "summary": "s" * 2000}] * 1000
    assert report.within(items, report.LATEST_JSON_LIMIT) is items
    assert sb._stored_link("https://n.example/" + "x" * 300) and sb._stored_link("https://n.example/" + "x" * 600) is None
