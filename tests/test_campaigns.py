import json
from datetime import date, datetime, timezone

import pytest

import main as pulse_main
from pulse import breaches, campaigns as cp
from pulse.feeds import load_config
from pulse.filter import attach_cve_ids, filter_zero_days
from pulse.report import generate_html_report, generate_markdown_report

NOW = datetime(2026, 12, 23, 12, tzinfo=timezone.utc)
CFG = {"name": "ARTEX", "aliases": ["artex"], "blurb": "What it is.", "as_of": "2026-12-23",
       "review_by": "2027-02-01", "links": [{"title": "Src", "url": "https://src.test/a"}]}


def _e(title, summary="", **kw):
    return {"title": title, "summary": summary, "id": title, "link": "https://x.test/a", "tags": ["news"],
            "published": "2026-12-22T10:00:00+00:00", "source": "S", **kw}


def _run(monkeypatch, entries, cfg=CFG, now=NOW):
    monkeypatch.setattr(cp, "load_config", lambda: {"campaigns": cfg if isinstance(cfg, list) else [cfg]})
    return cp.collect_campaigns(entries, now=now)


@pytest.mark.parametrize("title,summary,hit", [
    ("FBI warns ARTEX AI hacking tool is powering global cyberattacks", "", True),
    ("Barracuda links cloud breach to ARTEX AI-powered cyberattack", "", True),
    ("European Commission confirms cyberattack, says hackers used AI tool", "CERT-EU had identified ARTEX", True),
    ("European Commission confirms cyberattack, says hackers used AI tool", "", False),
    ("Application logs passwords in cleartext", "", False),
    ("ArtexPot released", "", False),
])
def test_matching(monkeypatch, title, summary, hit):
    entry = _e(title, summary)
    block = _run(monkeypatch, [entry])[0]
    assert [h["title"] for h in block["headlines"]] == ([title] if hit else [])
    assert entry.get("campaigns") == (["ARTEX"] if hit else None)


def test_mention_never_makes_a_finding_or_a_zero_day(monkeypatch):
    plain = _e("FBI warns ARTEX AI hacking tool is powering global cyberattacks")
    cve = _e("ARTEX playbook lists critical CVE-2025-3248")
    _run(monkeypatch, [plain, cve])
    kept = filter_zero_days(attach_cve_ids([plain, cve]))
    assert [f["title"] for f in kept] == [cve["title"]]
    assert kept[0]["is_zero_day"] is False


def test_real_config_keeps_tool_names_out_of_keywords():
    cfg = load_config()
    campaigns = cfg.get("campaigns") or []      # a fork may remove the section
    aliases = {a.lower() for c in campaigns for a in c["aliases"]}
    assert not aliases & {k.lower() for k in cfg["zero_day_keywords"]}
    for c in campaigns:
        assert date.fromisoformat(c["review_by"]) > date.fromisoformat(c["as_of"])
        assert c["links"] and len(c["blurb"].split()) <= 90


@pytest.mark.parametrize("review_by,shown", [
    ("2026-12-23", True), ("2026-12-22", False), (None, False), ("soon", False), (date(2027, 1, 1), True)])
def test_blurb_expires_but_headlines_stay(monkeypatch, review_by, shown):
    block = _run(monkeypatch, [_e("ARTEX news")], {**CFG, "review_by": review_by})[0]
    assert bool(block["blurb"]) is bool(block["links"]) is shown
    assert len(block["headlines"]) == 1


def test_nothing_to_show_means_no_block(monkeypatch):
    assert _run(monkeypatch, [], {**CFG, "review_by": "2020-01-01"}) == []


def test_bad_config_is_skipped(monkeypatch):
    got = _run(monkeypatch, [_e("ARTEX news")], [None, {"name": "x"}, {"aliases": ["y"]}, CFG])
    assert [c["name"] for c in got] == ["ARTEX"]
    for section in (None, "x", {}):
        monkeypatch.setattr(cp, "load_config", lambda s=section: {"campaigns": s})
        assert cp.collect_campaigns([_e("ARTEX news")], now=NOW) == []


def test_duplicates_exclude_terms_and_cap(monkeypatch):
    entries = [_e("ARTEX a"), _e("artex A"), _e("ARTEX b"), _e("ARTEX webinar")]
    block = _run(monkeypatch, entries, {**CFG, "exclude_terms": ["webinar"], "max_headlines": 1})[0]
    assert len(block["headlines"]) == 1
    assert "campaigns" not in entries[3]


def test_rendering_is_escaped_and_tag_is_neutral(monkeypatch):
    bad = _e("<script>x</script> ARTEX @bob [a](https://evil.test)", link="javascript:alert(1)")
    block = _run(monkeypatch, [bad])
    finding = {"title": "t", "campaigns": ["ARTEX"], "cve_ids": ["CVE-2026-1111"]}
    md = generate_markdown_report([finding], "now", campaigns=block)
    html = generate_html_report([finding], "now", campaigns=block)
    for out in (md, html):
        assert "Threat context" in out and "What it is." in out and "https://src.test/a" in out
        assert "<script>x" not in out and "javascript:" not in out
    assert "@bob" not in md and "](" not in md
    assert "**Mentions:** ARTEX" in md
    assert ">Mentions ARTEX</span>" in html


def test_no_section_when_empty():
    assert "Threat context" not in generate_markdown_report([], "now")
    assert "Threat context" not in generate_html_report([], "now")


def test_main_writes_breaches_and_campaigns(monkeypatch, tmp_path):
    """End to end with every network call stubbed."""
    def offline(*a, **kw):
        raise RuntimeError("offline")
    monkeypatch.setattr("pulse.fetch.get", offline)
    monkeypatch.setattr(breaches.time, "sleep", lambda s: None)
    monkeypatch.setattr("pulse.feeds.collect_all_feeds", lambda **kw: [
        _e("Acme confirms data breach"), _e("FBI warns about ARTEX"),
        _e("ARTEX hits critical CVE-2025-3248")])
    monkeypatch.setattr("pulse.campaigns.load_config", lambda: {"campaigns": [{**CFG, "review_by": "2999-01-01"}]})
    monkeypatch.setattr("pulse.breaches.load_config", lambda: {"breach_disclosures": {
        "sec_enabled": False, "incident_terms": ["data breach"], "disclosure_terms": ["confirms"]}})
    assert pulse_main.main([
        "--output-dir", str(tmp_path / "reports"), "--state-file", str(tmp_path / "s.json"),
        "--signals-file", str(tmp_path / "f.json"), "--scoreboard-file", str(tmp_path / "k.jsonl"),
        "--health-file", str(tmp_path / "h.json"), "--history-file", str(tmp_path / "h.jsonl")]) == 0
    data = json.loads((tmp_path / "docs" / "latest.json").read_text())
    assert [b["title"] for b in data["breaches"]] == ["Acme confirms data breach"]
    assert len(data["campaigns"][0]["headlines"]) == 2
    assert data["findings"][0]["campaigns"] == ["ARTEX"]
    assert "Threat context" in (tmp_path / "reports" / "latest.md").read_text()
    events = json.loads((tmp_path / "docs" / "history.json").read_text())["events"]
    assert [(e["kind"], e["source"]) for e in events] == [("breach_listed", "news")]
    assert (tmp_path / "docs" / "cve" / "CVE-2025-3248.html").is_file()
    assert 'href="cve/CVE-2025-3248.html"' in (tmp_path / "docs" / "index.html").read_text()
    assert sorted(p.name for p in (tmp_path / "docs" / "feeds").iterdir()) == [
        "breaches.xml", "changes.xml", "findings.xml"]
