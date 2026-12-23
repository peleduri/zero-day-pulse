import json
import re
from datetime import datetime, timezone

import pytest

from pulse import pages
from pulse.report import _csp_hash, generate_html_report

NOW = datetime(2026, 12, 23, 18, 0, tzinfo=timezone.utc)
CVE, OTHER = "CVE-2026-0001", "CVE-2026-0002"
ENTRY = {"first_seen": "2026-12-20T01:00:00+00:00", "last_seen": "2026-12-23T01:00:00+00:00",
         "in_kev": False, "epss": 0.42, "stack_match": ["secret-product"]}
KEV = {CVE: {"date_added": "2026-12-22", "due_date": "2027-01-12", "vendor": "Acme", "product": "Gateway",
             "ransomware": True}}
ROW = {"cve": CVE, "bucket": "earlier", "lead_days": 2, "kev_date_added": "2026-12-22",
       "observed_at": "2026-12-20T01:00:00+00:00"}


def _finding(**kw):
    return {"title": "Acme bug", "link": "https://news.example/a", "source": "News", "is_zero_day": True,
            "published": "2026-12-20", "cve_ids": [CVE], "stack_match": ["secret-product"], **kw}


def _write(tmp_path, cves=None, findings=(), kev=KEV, sb=None):
    done = pages.write_cve_pages(tmp_path, cves if cves is not None else {CVE: ENTRY}, list(findings), kev, sb, NOW)
    folder = tmp_path / "cve"
    return done, {p.name: p.read_text(encoding="utf-8") for p in folder.iterdir() if p.is_file()}


def test_page_and_json(tmp_path):
    done, files = _write(tmp_path, {CVE: ENTRY, OTHER: ENTRY}, [_finding()], sb={"rows": [ROW]})
    assert done == {CVE, OTHER} and len(files) == 4
    html, data = files[f"{CVE}.html"], json.loads(files[f"{CVE}.json"])
    for text in ("In the KEV catalog since 2026-12-22 · due 2027-01-12 · known ransomware use", "Acme Gateway",
                 "EPSS 42%", "2026-12-20", "2 day(s) before CISA", "Data as of 2026-12-23T18:00:00Z",
                 'Acme bug</a> <span class="host">(news.example)</span>', 'href="../index.html"',
                 "not known to be safe"):
        assert text in html
    assert data["kev"] == {"listed": True, "last_known": False, "date_added": "2026-12-22", "due_date": "2027-01-12",
                           "ransomware": True, "forensic_triage": False, "vendor": "Acme", "product": "Gateway"}
    assert (data["epss"], data["first_seen"], data["beat_kev"]["lead_days"]) == (0.42, "2026-12-20", 2)
    assert "not known to be safe" in data["note"]
    assert "Not in the KEV catalog" in files[f"{OTHER}.html"] and "None in the latest run" in files[f"{OTHER}.html"]
    assert "secret-product" not in "".join(files.values())


def test_other_sources_of_the_same_cve_are_named(tmp_path):
    f = _finding(cve_ids=[CVE, OTHER], sources=[
        {"source": "News", "link": None, "cve_ids": [CVE, OTHER]}, {"source": "<b>Blog", "link": None, "cve_ids": [CVE]}])
    _, files = _write(tmp_path, {CVE: ENTRY, OTHER: ENTRY}, [f])
    assert "News, &lt;b&gt;Blog · 2026-12-20" in files[f"{CVE}.html"]
    assert "Blog" not in files[f"{OTHER}.html"]
    assert json.loads(files[f"{CVE}.json"])["findings"][0]["also_reported_by"] == ["<b>Blog"]


@pytest.mark.parametrize("fair, row, text", [
    ("not_beatable", {"bucket": "missed", "lead_days": None}, "Not counted: the CVE was published"),
    ("same_run", {"bucket": "missed", "lead_days": None}, "in the run that also found it in KEV"),
    ("earlier", {"bucket": "earlier", "lead_days": 3}, "3 day(s) before CISA"),
    ("missed", {"bucket": "missed", "lead_days": None}, "No early signal here"),
])
def test_beat_kev_uses_the_fair_result(tmp_path, fair, row, text):
    _, files = _write(tmp_path, sb={"rows": [{**ROW, **row}], "fair_buckets": {CVE: fair}})
    assert text in files[f"{CVE}.html"]
    beat = json.loads(files[f"{CVE}.json"])["beat_kev"]
    assert (beat["result"], beat["fair_result"]) == (row["bucket"], fair)


def test_versions_ssvc_and_claims_of_this_cve_only(tmp_path):
    facts = {"packages": [{"ecosystem": "npm", "name": "<b>acme", "affected": "< 2.0", "fixed": "2.0"}],
             "ssvc": {"exploitation": "active", "automatable": "yes", "technical_impact": "total"},
             "exploited_claims": [{"by": "ENISA / EU CSIRTs network", "date": "2026-12-01"}]}
    kev = {CVE: {**KEV[CVE], "forensic_triage": True}}
    _, files = _write(tmp_path, findings=[_finding(**facts, packages_left_out=4)], kev=kev)
    page, data = files[f"{CVE}.html"], json.loads(files[f"{CVE}.json"])
    for text in ("npm &lt;b&gt;acme: &lt; 2.0 → fixed in 2.0", "Check your version", "4 more in the advisory",
                 "exploitation active", "ENISA / EU CSIRTs network (2026-12-01)", "CISA asks to check for compromise"):
        assert text in page
    assert {k: data[k] for k in facts} == facts and data["packages_left_out"] == 4
    # with two CVEs in one finding, a version line names its CVE and SSVC may be about the other one
    both = _finding(cve_ids=[CVE, OTHER], ssvc=facts["ssvc"], packages=[
        {"name": "one", "affected": "< 1", "fixed": "1", "cve": CVE}, {"name": "two", "affected": "< 2", "fixed": "2", "cve": OTHER}])
    _, files = _write(tmp_path, {CVE: ENTRY, OTHER: ENTRY}, [both])
    assert "one: &lt; 1" in files[f"{CVE}.html"] and "two: " not in files[f"{CVE}.html"] and "exploitation active" not in files[f"{CVE}.html"]
    _, files = _write(tmp_path, {CVE: ENTRY, OTHER: ENTRY}, [_finding(cve_ids=[CVE, OTHER], **facts)])
    assert "fixed in" not in files[f"{OTHER}.html"] and "packages" not in json.loads(files[f"{OTHER}.json"])


def test_a_page_is_cut_before_the_publish_gate_would_refuse_it(tmp_path, monkeypatch):
    pkgs = [{"ecosystem": "npm", "name": f"{i}" + "\U0001f600" * 190, "affected": "\U0001f600" * 199, "fixed": "&" * 199, "cve": CVE}
            for i in range(50)]
    f = _finding(title="\U0001f600" * 300, packages=pkgs, packages_left_out=7)
    _, files = _write(tmp_path, findings=[f] * 12)
    data = json.loads(files[f"{CVE}.json"])
    assert all(len(t.encode()) <= pages.MAX_PAGE_BYTES for t in files.values())
    assert 0 < len(data["packages"]) < 50 and data["packages_left_out"] >= 57 - len(data["packages"])
    monkeypatch.setattr(pages, "MAX_FOLDER_BYTES", 0)
    data = json.loads(_write(tmp_path, findings=[f])[1][f"{CVE}.json"])
    assert data["packages"] == data["findings"] == [] and data["findings_left_out"] == 1 and data["epss"] == 0.42


def test_catalog_failure_is_not_reported_as_unlisted(tmp_path):
    cves = {CVE: {**ENTRY, "in_kev": None}, OTHER: {**ENTRY, "in_kev": True}}
    _, files = _write(tmp_path, cves, kev=None)
    assert "Unknown: the catalog could not be read" in files[f"{CVE}.html"]
    assert "In KEV when last checked. The catalog could not be read in this run" in files[f"{OTHER}.html"]


@pytest.mark.parametrize("bad", ["CVE-2026-0001/../../x", "../CVE-2026-0001", "CVE-2026-001", "cve-2026-0001",
                                 "CVE-2026-0001\n", "CVE-٢٠٢٦-٠٠٠١", "CVE-2026-" + "1" * 20, "CVE-2026-0001.html"])
def test_only_strict_ids_become_files(tmp_path, bad):
    assert _write(tmp_path / "docs", {bad: ENTRY}) == (set(), {})
    assert [p.name for p in tmp_path.rglob("*")] in (["docs", "cve"], ["cve", "docs"])


def test_unwatched_pages_are_removed_and_other_files_kept(tmp_path):
    _write(tmp_path, {CVE: ENTRY, OTHER: ENTRY})
    for name in ("index.html", "notes.txt", "CVE-2026-0002.html.bak"):
        (tmp_path / "cve" / name).write_text("x")
    _, files = _write(tmp_path, {CVE: ENTRY})
    assert set(files) == {f"{CVE}.html", f"{CVE}.json", "index.html", "notes.txt", "CVE-2026-0002.html.bak"}


def test_count_is_capped_and_one_bad_entry_is_skipped(tmp_path, monkeypatch):
    monkeypatch.setattr(pages, "WATCH_CAP", 3)
    done, _ = _write(tmp_path, {f"CVE-2026-{n}": ENTRY for n in range(1000, 1010)})
    assert done == {"CVE-2026-1007", "CVE-2026-1008", "CVE-2026-1009"}
    assert _write(tmp_path, {CVE: None, OTHER: ENTRY})[0] == {OTHER}


def test_hostile_text_is_inert_and_csp_matches(tmp_path):
    bad = '"><script>alert(1)</script>\u202e'
    f = _finding(title=bad, source=bad, link="javascript:alert(1)")
    _, files = _write(tmp_path, findings=[f], kev={CVE: {**KEV[CVE], "vendor": bad, "due_date": bad}})
    html = files[f"{CVE}.html"]
    assert "<script" not in html and "javascript:" not in "".join(files.values()) and "\u202e" not in html
    csp = re.search(r'Content-Security-Policy" content="([^"]*)"', html)[1]
    css = re.search(r"<style>(.*?)</style>", html, re.S)[1]
    assert csp.startswith("default-src 'none'") and _csp_hash(css) in csp and "unsafe" not in csp
    assert ":root" in css and "code {" in css
    assert not re.search(r"\sstyle=|\son\w+=", html)


def test_dashboard_links_only_to_existing_pages():
    f = _finding(cve_ids=[CVE, OTHER])
    html = generate_html_report([f], "now", cve_pages={CVE})
    assert f'<a href="cve/{CVE}.html"><code class="cve">{CVE}</code></a>' in html
    assert f'<code class="cve">{OTHER}</code>' in html and f"cve/{OTHER}" not in html
    assert 'href="cve/' not in generate_html_report([f], "now")
