import os
import re
from datetime import datetime, timedelta, timezone

import defusedxml.ElementTree as ET
import pytest

from pulse import syndication as syn
from pulse.feeds import load_config
from pulse.history import add_events, breach_event
from pulse.report import generate_html_report

NOW = datetime(2026, 12, 23, 18, 0, tzinfo=timezone.utc)
H6 = timedelta(hours=6)
CVE = "CVE-2026-0001"
KEV = {CVE: {"due_date": "2027-01-12"}}
A = "{http://www.w3.org/2005/Atom}"


def _hot(cve=CVE, **kw):
    return {"title": "Acme zero-day", "link": "https://news.example/a", "source": "News",
            "published": "2026-12-20T00:00:00+00:00", "cve_ids": [cve] if cve else [], "exploited_now": True, **kw}


def _breach(title="Acme hacked", **kw):
    return {"kind": "news", "title": title, "link": "https://news.example/b", "source": "News",
            "published": "2026-12-22", "detail": "", **kw}


def _event(kind="entered_kev", cve=CVE, date="2026-12-23T18:00:00Z", **kw):
    return {"date": date, "run_id": "1", "kind": kind, "cve": cve, **kw}


@pytest.fixture
def publish(tmp_path, monkeypatch):
    monkeypatch.setattr(syn, "load_config", lambda: {})      # the defaults, whatever a fork ships
    def _publish(findings=(), breaches=(), history=(), now=NOW, kev=None, cves=None):
        if history is not None:       # as main.py does: this run's breaches are recorded first
            history = add_events(list(history), [
                {**breach_event(b), "date": now.isoformat(), "run_id": "local"} for b in breaches], now)
        syn.write_feeds(tmp_path, list(findings), list(breaches), history,
                        kev, cves or {}, now)
        return {p.stem: _check(p) for p in (tmp_path / "feeds").glob("*.xml")}
    _publish.dir = tmp_path / "feeds"
    return _publish


def _check(path):
    """Parse one feed, check what RFC 4287 requires, return its entries."""
    text = path.read_text(encoding="utf-8")
    assert text.startswith("<?xml") and "<!" not in text
    root = ET.fromstring(text.encode())
    assert root.tag == f"{A}feed"
    stamp = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")
    for tag in ("id", "title", "updated"):
        assert len(root.findall(A + tag)) == 1 and root.findtext(A + tag)
    assert root.findtext(f"{A}author/{A}name")
    links = {l.get("rel"): l.get("href") for l in root.findall(A + "link")}
    assert links["self"] == f"{links['alternate']}feeds/{path.name}"
    out = []
    for e in root.findall(A + "entry"):
        for tag in ("id", "title", "updated", "published", "link", "summary"):
            assert len(e.findall(A + tag)) == 1, tag
        assert e.find(A + "title").get("type") == e.find(A + "summary").get("type") == "text"
        assert stamp.fullmatch(e.findtext(A + "updated"))
        assert e.find(A + "link").get("rel") == "alternate" and e.find(A + "content") is None
        assert not list(e.find(A + "title")) and not list(e.find(A + "summary"))
        out.append({"id": e.findtext(A + "id"), "title": e.findtext(A + "title"), "link": e.find(A + "link").get("href"),
                    "updated": e.findtext(A + "updated"), "summary": e.findtext(A + "summary")})
    assert len({e["id"] for e in out}) == len(out) <= syn.ENTRY_CAP
    assert all(re.fullmatch(r"tag:[^\s]+", e["id"]) for e in out)
    if out:
        assert root.findtext(A + "updated") == max(e["updated"] for e in out)
    return out


def test_empty_feeds_are_valid(publish):
    assert publish() == {"findings": [], "changes": [], "breaches": []}


def test_items_keep_their_id_and_date_across_runs(publish):
    first = publish([_hot()], [_breach()], [_event()], kev=KEV)
    assert first["findings"][0]["title"] == f"[KEV] {CVE}: Acme zero-day"
    assert "In CISA KEV, due 2027-01-12" in first["findings"][0]["summary"]
    # next run: another outlet leads, a new item appears, the old breach is gone from the run
    new = _hot("CVE-2026-0002", published="2026-12-01")
    second = publish([_hot(title="Other headline", link="https://other.example/"), new], [],
                     [_event()], NOW + H6, KEV)
    assert second["findings"][1] == first["findings"][0]
    assert second["findings"][0]["updated"] == "2026-12-24T00:00:00Z"   # listed now, though published long ago
    assert second["breaches"] == first["breaches"] and second["changes"] == first["changes"]


def test_findings_feed_holds_exploited_items_only(publish):
    advisory = {"title": "Bug", "cve_ids": ["CVE-2026-0005"], "is_high_severity": True, "link": "https://a.example/"}
    topic = {"title": "Unpatched", "cve_ids": ["CVE-2026-0006"], "is_zero_day": True, "exploited_now": False}
    many = [f"CVE-2026-{n}" for n in range(1000, 1005)]
    kev_roundup = _hot(cve_ids=many + [CVE], in_kev=True, title="Round-up")
    article = _hot(None, title="No CVE yet", link="https://news.example/n")
    zd_roundup = _hot(cve_ids=many, title="Patch day", link="https://news.example/p")
    ids = [e["id"].rsplit("/", 1)[1] for e in
           publish([advisory, topic, kev_roundup, article, zd_roundup], kev=KEV)["findings"]]
    assert ids.count(CVE) == 1 and len(ids) == 3
    assert sum(bool(re.fullmatch("[0-9a-f]{16}", i)) for i in ids) == 2


NEW = "CVE-2026-0002"


def _ids(entries):
    return [e["id"].rsplit("/", 1)[1] for e in entries]


def test_a_new_exploited_cve_next_to_an_old_kev_one_is_announced(publish):
    both = {"cve_ids": [CVE, NEW], "in_kev": True}
    got = publish([_hot(title="Attackers exploit Acme and an old bug: exploited in attacks", **both)], kev=KEV)["findings"]
    assert sorted(_ids(got)) == [CVE, NEW]
    assert [e["title"][:12] for e in sorted(got, key=lambda e: e["id"])] == ["[KEV] CVE-20", "[Exploited] "]


def test_a_fixed_cve_next_to_a_kev_one_is_not_called_exploited(publish):
    got = publish([_hot(title="Acme patches two bugs", cve_ids=[CVE, NEW], in_kev=True)], kev=KEV)["findings"]
    assert _ids(got) == [CVE]


def test_which_of_two_cves_cisa_means_is_not_guessed(publish):
    f = _hot(title="Acme patches two bugs", cve_ids=[NEW, "CVE-2026-0003"], ssvc={"exploitation": "active"})
    (e,) = publish([f])["findings"]
    assert re.fullmatch("[0-9a-f]{16}", _ids([e])[0]) and "Marked as actively exploited by CISA" in e["summary"]


def test_kev_down_announces_nothing_new_and_says_so(publish):
    f = _hot(title="Two bugs", cve_ids=[CVE, NEW], in_kev=True)
    first = publish([f], kev=KEV)["findings"]
    down = {**f, "in_kev": False, "kev_last_known": True}
    cves = {CVE: {"in_kev": True}, "CVE-2026-0003": {"in_kev": True}}
    assert publish([down], now=NOW + H6, kev=None, cves=cves)["findings"] == first
    alone = _hot("CVE-2026-0003", title="Old bug", kev_last_known=True)
    (e,) = [e for e in publish([alone], now=NOW + H6, kev=None, cves=cves)["findings"] if e not in first]
    assert e["title"].startswith("[KEV]") and "In KEV when last checked" in e["summary"]


def test_an_item_that_flaps_is_announced_once(publish):
    """SSVC comes from a lookup that can fail, so exploited_now can go away and come back."""
    pkgs = [{"ecosystem": "npm", "name": "acme", "affected": "< 2", "fixed": "2"}]
    f = _hot(title="Acme bug", ssvc={"exploitation": "active"}, packages=pkgs)
    first = publish([f])["findings"]
    assert "npm acme: ‹ 2 → fixed in 2" in first[0]["summary"]
    assert publish([{**f, "exploited_now": False}], now=NOW + H6)["findings"] == first
    assert publish([f], now=NOW + 2 * H6)["findings"] == first
    assert publish([{**f, "in_kev": True}], now=NOW + 3 * H6, kev=KEV)["findings"] == first


def test_a_busy_month_does_not_announce_an_item_twice(publish):
    """12 exploited items a day, and one CVE that is reported again every four days."""
    seen = set()
    for day in range(29):
        run = [_hot(f"CVE-2026-{20000 + 12 * day + k}", source=f"S{k}") for k in range(12)]
        run += [_hot("CVE-2026-99999", source="Z")] if day % 4 == 0 else []
        entries = publish(run, now=NOW + timedelta(days=day))["findings"]
        seen |= {e["updated"] for e in entries if e["id"].endswith("CVE-2026-99999")}
    assert len(seen) == 1


@pytest.mark.parametrize("url, uri", [
    ("https://n.example/a|b{c}[d]\\^`", "https://n.example/a%7Cb%7Bc%7D%5Bd%5D%5C%5E%60"),
    ("https://n.example/100%/%41?q=ü#a#b", "https://n.example/100%25/%41?q=%C3%BC#a%23b"),
    ("https://n.example/x\ufffe", "https://n.example/x%EF%BF%BE"), ("https://n.example", "https://n.example")])
def test_links_are_valid_uris(publish, url, uri):
    assert syn._uri(url) == uri == syn._uri(uri)
    if syn.safe_url(url):
        first = publish([_hot(link=url)])["findings"]
        assert first[0]["link"] == uri
        assert publish([_hot(link=url)], now=NOW + H6)["findings"] == first


def test_burst_is_spread_out_and_never_repeated(publish, monkeypatch):
    monkeypatch.setattr(syn, "ENTRY_CAP", 10)
    monkeypatch.setattr(syn, "MAX_NEW_PER_RUN", 4)
    publish()
    burst = [_hot(f"CVE-2026-{n}", source=f"S{n % 5}") for n in range(1000, 1030)]
    dates = {}
    for i in range(1, 6):
        entries = publish(burst, now=NOW + i * H6)["findings"]
        assert len(entries) == min(10, 4 * i)
        for e in entries:
            assert dates.setdefault(e["id"], e["updated"]) == e["updated"]
    # they leave the run: room for others again, and old entries expire
    assert len(publish([_hot()], now=NOW + 6 * H6)["findings"]) == 10
    assert len(publish([_hot()], now=NOW + timedelta(days=40))["findings"]) == 1


def test_one_source_cannot_crowd_out_the_rest(publish):
    publish()
    flood = [_hot(f"CVE-2026-{n}", source="Flood") for n in range(1000, 1300)]
    for i in range(1, 9):
        entries = publish(flood, now=NOW + i * H6)["findings"]
    assert len(entries) == syn.MAX_PER_SOURCE
    # listed in the same run although the flood sorts first
    entries = publish(flood + [_hot()], now=NOW + 9 * H6)["findings"]
    assert entries[0]["id"].endswith(CVE)
    many = [_hot(f"CVE-2026-{n}", source=f"S{n % 9}") for n in range(2000, 2100)]
    entries = publish(flood + many + [_hot("CVE-2026-0009", source="Quiet")], now=NOW + 10 * H6)["findings"]
    assert any(e["id"].endswith("CVE-2026-0009") for e in entries)


def test_merged_reports_keep_one_entry(publish):
    a, b = _breach(), _breach("Hackers breach Acme", source="Other")
    history = add_events([], [{**breach_event({**a, "also": [b]}), "date": NOW.isoformat(), "run_id": "1"}], NOW)
    first = publish(breaches=[{**a, "also": [b]}], history=history)["breaches"]
    assert "also: Other" in first[0]["summary"]
    assert publish(breaches=[b], history=history, now=NOW + H6)["breaches"] == first


def test_other_sources_are_named(publish):
    f = _hot(sources=[{"source": "News", "cve_ids": [CVE]}, {"source": "Blog", "cve_ids": [CVE]}])
    assert publish([f])["findings"][0]["summary"].endswith("Source: News (news.example) · also: Blog")


@pytest.mark.skipif(os.environ.get("GITHUB_REPOSITORY") != "peleduri/zero-day-pulse",
                    reason="checks this project's own settings; forks change them")
def test_shipped_site_is_the_default():
    assert load_config()["site"] == {"url": syn.DEFAULT_URL, "feed_tag": syn.DEFAULT_TAG}


def test_site_settings(publish, monkeypatch):
    default = publish([_hot()])["findings"][0]["id"]
    assert default == f"{syn.DEFAULT_TAG}finding/{CVE}"
    monkeypatch.setattr(syn, "load_config", lambda: {"site": {
        "url": "https://fork.example/p", "feed_tag": "tag:fork.example,2027:p"}})
    fork = publish([_hot(link=None)], now=NOW + H6)["findings"]
    assert [(e["id"], e["link"]) for e in fork] == [(f"tag:fork.example,2027:p/finding/{CVE}", "https://fork.example/p/")]
    for bad in ({}, {"site": None}, {"site": []}, {"site": {"url": "javascript:x", "feed_tag": "x\"><y"}},
                {"site": {"url": None, "feed_tag": 5}}):
        monkeypatch.setattr(syn, "load_config", lambda: bad)
        assert syn.load_site() == syn.Site()


@pytest.mark.parametrize("damage", [None, "not xml", '<!DOCTYPE x [<!ENTITY a "b">]><feed>&a;</feed>'])
def test_lost_feed_does_not_notify_again(publish, damage):
    cves = {CVE: {"first_seen": "2026-12-10T00:00:00+00:00"}}
    publish([_hot()], [_breach()], cves=cves)
    for name in ("findings", "breaches"):
        p = publish.dir / f"{name}.xml"
        p.unlink() if damage is None else p.write_text(damage)
    again = publish([_hot()], [_breach(), _breach("Future", published="2099-01-01")], cves=cves, now=NOW + H6)
    assert again["findings"][0]["updated"] == "2026-12-10T00:00:00Z"
    assert [e["updated"] for e in again["breaches"]] == ["2026-12-24T00:00:00Z", "2026-12-22T00:00:00Z"]


def test_hostile_text_and_links(publish):
    bad = "]]><script>x</script> & \"q\" \u202e\ufffe\uffff\x00\x0b\ud800 <a href='https://evil.example'>y</a>"
    for link in ("javascript:alert(1)", "https://cisa.gov@evil.example/", 'https://a.example/"><b>', None):
        feeds = publish([_hot(title=bad, source=bad, link=link)],
                        [_breach(title=bad, detail=bad, source=bad, link=link)])
        assert all(e["link"] == syn.DEFAULT_URL for e in feeds["findings"] + feeds["breaches"])
    feeds = publish([_hot()], [], now=NOW + H6)     # text read back is still clean
    for e in feeds["findings"] + feeds["breaches"]:
        assert not re.search("[<>\u202e\ufffe\uffff]", e["title"] + e["summary"])
    assert "‹script›x‹/script› & \"q\"" in feeds["findings"][0]["title"]
    raw = (publish.dir / "findings.xml").read_text(encoding="utf-8")
    assert "&amp;" in raw and "&amp;amp;" not in raw


def test_changes_link_to_nvd_and_leave_out_stack_hits(publish):
    events = [_event("breach_listed", None, id="0" * 16, source="news"),
              _event("new_stack_hit", "CVE-2026-0003"), _event(),
              _event("ransomware_flag", "CVE-2026-0002", kev_ransomware=True)]
    got = publish(history=events)["changes"]
    assert [e["title"] for e in got] == ["CVE-2026-0002 KEV ransomware flag changed: known ransomware use",
                                         f"{CVE} entered KEV"]
    assert [e["link"] for e in got] == ["https://nvd.nist.gov/vuln/detail/CVE-2026-0002",
                                        f"https://nvd.nist.gov/vuln/detail/{CVE}"]


def test_one_failure_keeps_that_feed_and_writes_the_others(publish, monkeypatch):
    before = publish([_hot()], [_breach()], [_event()])
    monkeypatch.setattr(syn, "breach_entries", lambda *a: 1 / 0)
    after = publish([_hot(), _hot("CVE-2026-0002")], [], None, NOW + H6)
    assert after["breaches"] == before["breaches"] and after["changes"] == before["changes"]
    assert len(after["findings"]) == 2


def test_dashboard_offers_the_feeds():
    html = generate_html_report([], "now")
    for name in ("findings", "changes", "breaches"):
        assert re.search(rf'<link rel="alternate" type="application/atom\+xml" title="[^"]+" href="feeds/{name}.xml">',
                         html.split("</head>")[0])
        assert f'<a href="feeds/{name}.xml">' in html.split("<body>")[1]
