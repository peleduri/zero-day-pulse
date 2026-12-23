import os
from datetime import datetime, timezone
from pathlib import Path

import pytest
import requests
import yaml

from pulse import breaches as br
from pulse.feeds import load_config
from pulse.report import generate_html_report, generate_markdown_report

NOW = datetime(2026, 12, 23, 12, tzinfo=timezone.utc)
CFG = yaml.safe_load((Path(__file__).parent / "fixtures" / "breach_disclosures.yaml").read_text())["breach_disclosures"]


@pytest.fixture(autouse=True)
def _own_config(monkeypatch):
    monkeypatch.setattr(br, "load_config", lambda: {"breach_disclosures": CFG})


class _Resp:
    def __init__(self, payload, error=None):
        self._payload, self._error = payload, error

    def json(self):
        if self._error:
            raise self._error
        return self._payload


def _news(title, tags=("news",), **kw):
    return {"title": title, "tags": list(tags), "link": "https://x.test/a",
            "published": "2026-12-22T10:00:00+00:00", "source": "S", **kw}


# Real headlines, collected 2026-12-22/23 from the feeds this project pulls.
@pytest.mark.parametrize("title", [
    "Coinbase discloses vendor data breach exposing KYC verification info",
    "European railway operator Eurostar discloses data breach",
    "Nestlé data breach exposed information of 1 million accounts",
    "Yazio data breach exposes personal data of 26.5 million users",
    "Redis Confirms Stolen Credentials Were Used to Gain Unauthorized Access After Breach",
    "Guitar Center says 4.3 million had payment card info stolen during Black Friday breach",
    "UK Labour Party confirms member data 'accessed' in cyber incident",
    "USPS says it contained cyberattack after finding suspicious activity on servers",
    "Ivanti shuts down ITSM cloud services after AI-driven cyberattack",
    "Hackers Accessed Data of 26.5 Million Yazio Users",
    "Bitget hacked via zero-day in third-party security products",
    # Made-up companies, common phrasings
    "Acme warns customers of data breach",
    "Acme suffers data breach",
    "Acme hit by ransomware attack",
    "Hackers breach Acme, steal customer data",
    "Acme data breach affected 2 million people",
    "Acme and Foo disclose data breaches",
    "Acme says hackers stole customer data",
    "Acme confirms breach through Oracle EBS flaw",
])
def test_disclosure_headlines_match(title):
    assert [b["title"] for b in br.match_news([_news(title)], CFG)] == [title]


@pytest.mark.parametrize("title", [
    "US charges ShinyHunters members with operating BreachForums hacker forum",
    "U.S. Unseals ShinyHunters Indictment Over Alleged Hacks of More Than 60 Companies",
    "Recap: WeChat 0-Click, Microsoft 365 Spoofing, Redis Hack, AI Passcode Guessing and More",
    "Australia Says Criminal Groups, Not State Actors, Are Behind a Wave of Cyberattacks",
    "LastPass warns of new phishing attacks targeting master passwords",
    "Apple patches MobileBackup zero-day flaw exploited in attacks",
    "FTC sues Roblox, alleging it failed to protect children from predators",
    "VS Code zero-day lets hackers steal GitHub tokens in one click",
    "Microsoft says new attack can hack AI agents",
    "Researcher says critical flaw lets anyone hack your router",
    "CISA says hackers exploit Fortinet flaw to breach networks",
    "FBI disrupts Chinese hacking tools used to breach critical infrastructure",
    "Acme says it was not hacked",
    "Acme denies breach, says data is old",
    "Critical bug exposes servers to unauthorized access",
    "Company sued: lawsuit says data breach was preventable",
])
def test_other_headlines_do_not_match(title):
    assert br.match_news([_news(title)], CFG) == []


def test_only_news_tagged_feeds_and_no_duplicates():
    t = "Acme confirms data breach"
    assert br.match_news([_news(t, tags=("research",))], CFG) == []
    assert len(br.match_news([_news(t), _news(t.upper())], CFG)) == 1


def test_missing_terms_match_nothing():
    assert br.match_news([_news("Acme confirms data breach")], {}) == []


def _hit(adsh="0001234567-26-000001", items=("1.05", "9.01"), form="8-K", doc="a.htm"):
    return {"_id": f"{adsh}:{doc}", "_source": {
        "adsh": adsh, "ciks": ["0000723603"], "form": form, "items": list(items),
        "display_names": ["ACME INC  (ACME)  (CIK 0000723603)"], "file_date": "2026-12-21"}}


def test_sec_keeps_item_105_once_per_filing(monkeypatch):
    calls = []
    payload = {"hits": {"hits": [
        _hit(), _hit(doc="ex99.htm"),
        _hit(adsh="0001234567-26-000002", items=("8.01",)),
        _hit(adsh="0001234567-26-000003", form="8-K/A"),
        _hit(adsh="../../evil"),
    ]}}
    monkeypatch.setattr(br.fetch, "get", lambda url, **kw: calls.append(kw) or _Resp(payload))
    got = br.fetch_sec_incidents(7, "some-agent", NOW)
    assert len(got) == 2
    assert got[0]["company"] == "ACME INC (ACME)"
    assert got[0]["link"] == ("https://www.sec.gov/Archives/edgar/data/723603/"
                              "000123456726000001/0001234567-26-000001-index.htm")
    assert "update" in got[1]["title"]
    assert calls[0]["headers"]["User-Agent"] == "some-agent"
    assert (calls[0]["params"]["startdt"], calls[0]["params"]["enddt"]) == ("2026-12-16", "2026-12-23")


def test_sec_retries_once_then_gives_up(monkeypatch):
    monkeypatch.setattr(br.time, "sleep", lambda s: None)
    replies = [_Resp({}, RuntimeError("500")), _Resp({"hits": {"hits": [_hit()]}})]
    monkeypatch.setattr(br.fetch, "get", lambda url, **kw: replies.pop(0))
    assert len(br.fetch_sec_incidents(7, "ua", NOW)) == 1

    n = []
    monkeypatch.setattr(br.fetch, "get", lambda url, **kw: n.append(1) or _Resp({}, RuntimeError("500")))
    assert br.fetch_sec_incidents(7, "ua", NOW) == []
    assert len(n) == br.SEC_ATTEMPTS


def _pwn(**kw):
    return {"Name": "Acme", "Title": "Acme", "BreachDate": "2026-11-11", "AddedDate": "2026-12-20T05:03:09Z",
            "PwnCount": 2_000_000, "DataClasses": ["Email addresses", "Names"], "IsVerified": True, **kw}


def test_hibp_filters(monkeypatch):
    rows = [_pwn(), _pwn(Name="Small", PwnCount=999_999), _pwn(Name="Old", AddedDate="2026-12-02T05:03:09Z"),
            _pwn(Name="Unverified", IsVerified=False), _pwn(Name="Combo", IsStealerLog=True)]
    monkeypatch.setattr(br.fetch, "get", lambda url, **kw: _Resp(rows))
    got = br.fetch_hibp_breaches(7, 1_000_000, NOW)
    assert [b["title"] for b in got] == ["Acme: 2,000,000 accounts leaked"]
    assert "Breached 2026-11-11" in got[0]["detail"]


def test_one_source_down_keeps_the_others(monkeypatch):
    monkeypatch.setattr(br.time, "sleep", lambda s: None)

    def get(url, **kw):
        if "sec.gov" in url:
            raise RuntimeError("down")
        return _Resp([_pwn()])
    monkeypatch.setattr(br.fetch, "get", get)
    got = br.collect_breaches([_news("Globex confirms data breach")], now=NOW)
    assert [b["kind"] for b in got] == ["hibp", "news"]


def test_no_config_section_means_off(monkeypatch):
    monkeypatch.setattr(br, "load_config", lambda: {})
    assert br.collect_breaches([_news("Acme confirms data breach")], now=NOW) == []


def test_report_escapes_external_text_and_renders_without_findings():
    b = [{"kind": "news", "title": "<script>x</script> @bob hacked", "detail": "",
          "link": "javascript:alert(1)", "published": "2026-12-22", "source": "S"}]
    md = generate_markdown_report([], "now", breaches=b)
    html = generate_html_report([], "now", breaches=b)
    for out in (md, html):
        assert "Breach disclosures" in out
        assert "<script>x" not in out and "javascript:" not in out
    assert "@bob" not in md


def test_report_has_no_section_without_breaches():
    assert "Breach disclosures" not in generate_markdown_report([], "now")
    assert "Breach disclosures" not in generate_html_report([], "now")


def test_malformed_records_are_skipped_not_fatal(monkeypatch):
    bad = [None, "x", _pwn(PwnCount="many"), _pwn(AddedDate=5), _pwn(DataClasses=5)]
    monkeypatch.setattr(br.fetch, "get", lambda url, **kw: _Resp(bad + [_pwn(Title="A\n# B")]))
    assert [b["company"] for b in br.fetch_hibp_breaches(7, 1_000_000, NOW)] == ["A # B"]

    hits = [None, _hit(), _hit(adsh="0001234567-26-000009"), _hit(adsh="0001234567-26-000008")]
    hits[1]["_source"]["ciks"] = ["abc"]
    hits[2]["_source"]["display_names"] = [None]
    monkeypatch.setattr(br.fetch, "get", lambda url, **kw: _Resp({"hits": {"hits": hits}}))
    assert [b["company"] for b in br.fetch_sec_incidents(7, "ua", NOW)] == ["CIK 723603", "ACME INC (ACME)"]


def test_sec_reads_every_page(monkeypatch):
    pages = {0: [_hit(items=("8.01",))] * br.SEC_PAGE_SIZE, br.SEC_PAGE_SIZE: [_hit()]}
    monkeypatch.setattr(br.fetch, "get",
                        lambda url, params, **kw: _Resp({"hits": {"hits": pages[params["from"]]}}))
    assert len(br.fetch_sec_incidents(7, "ua", NOW)) == 1


def test_unparseable_news_date_sorts_last():
    got = br.match_news([_news("Old confirms data breach", published="Fri, 01 Jan 2021 garbage"),
                         _news("New confirms data breach")], CFG)
    assert [b["title"] for b in got] == ["New confirms data breach", "Old confirms data breach"]
    assert "unknown date" in generate_markdown_report([], "now", breaches=got[1:])


def test_markdown_in_titles_is_inert():
    title = "[reset](https://evil.test) ![p](https://evil.test/x.png) torvalds/linux#1 GH-2 www.evil.test"
    md = generate_markdown_report([], "now", breaches=[{"kind": "news", "title": title, "source": "S"}])
    for live in ("](", "![", "https://evil", "#1", "GH-2", "www.evil"):
        assert live not in md


@pytest.mark.parametrize("odd", ["0001-01-01 00:00:00+23:59", "9999-12-31T23:59:59-23:59"])
def test_out_of_range_news_date_sorts_last(odd):
    got = br.match_news([_news("Old confirms data breach", published=odd),
                         _news("New confirms data breach")], CFG)
    assert [b["title"] for b in got] == ["New confirms data breach", "Old confirms data breach"]


def test_sec_403_is_not_retried_and_reply_is_logged_on_one_line(monkeypatch, caplog):
    page = ("<html><style>.x{}</style><title>SEC.gov</title><p>Undeclared\n::error::Automated\x1b[31m "
            "\u202eTool</p>" + "z" * 5000)
    resp = requests.Response()
    resp.status_code, resp._content, resp.encoding = 403, page.encode(), "utf-8"
    calls = []

    def get(url, **kw):
        calls.append(url)
        raise requests.HTTPError("403 Client Error", response=resp)
    monkeypatch.setattr(br.fetch, "get", get)
    assert br.fetch_sec_incidents(7, "ua", NOW) == []
    assert len(calls) == 1
    message = caplog.records[-1].getMessage()
    assert "SEC.gov Undeclared ::error::Automated" in message
    assert message.isprintable() and "<" not in message and ".x{}" not in message
    assert len(message) < br.REPLY_EXCERPT_LEN + 80


def test_sec_can_be_turned_off(monkeypatch):
    urls = []
    monkeypatch.setattr(br.fetch, "get", lambda url, **kw: urls.append(url) or _Resp([]))
    for enabled, expected in ((False, [br.HIBP_URL]), (True, [br.SEC_SEARCH_URL, br.HIBP_URL])):
        urls.clear()
        monkeypatch.setattr(br, "load_config", lambda: {"breach_disclosures": {**CFG, "sec_enabled": enabled}})
        br.collect_breaches([], now=NOW)
        assert urls == expected


@pytest.mark.skipif(os.environ.get("GITHUB_REPOSITORY") != "peleduri/zero-day-pulse",
                    reason="checks this project's own settings; forks change them")
def test_shipped_section_is_the_one_tested_here():
    assert load_config()["breach_disclosures"] == CFG


def test_sec_agent_names_the_project_without_an_email():
    assert CFG["sec_user_agent"] == "zero-day-pulse (+https://github.com/peleduri/zero-day-pulse)"
    assert CFG["sec_enabled"] is False   # until a contact email is set


# ── merging duplicates ───────────────────────────────────────────────────────

VOYA = ("Financial services giant Voya discloses data breach affecting advisors",
        "Voya Financial Discloses Data Breach Impacting Thousands")


def _item(title, kind="news", company=None, published="2026-12-22T10:00:00+00:00"):
    b = {"kind": kind, "title": title, "detail": "", "link": f"https://x.test/{kind}",
         "published": published, "source": f"{kind} source"}
    return {**b, "company": company} if company else b


@pytest.mark.parametrize("a, b", [
    VOYA,
    ("Yazio data breach exposes personal data of 26.5 million users",
     "Hackers Accessed Data of 26.5 Million Yazio Users"),
    ("Hackers breach Acme, steal customer data", "Acme Corp confirms data breach"),
    ("Cyberattack on 1Password", "1Password says hackers stole customer data"),
])
def test_same_company_headlines_merge(a, b):
    for first, second in ((a, b), (b, a)):
        got = br.merge_duplicates([_item(first), _item(second)])
        assert [x["title"] for x in got] == [first]
        assert got[0]["also"] == [{"title": second, "link": "https://x.test/news",
                                   "source": "news source", "published": "2026-12-22T10:00:00+00:00"}]


@pytest.mark.parametrize("a, b", [
    # Names that share a word
    ("Delta Dental discloses data breach", "Delta Air Lines discloses data breach"),
    ("Delta discloses data breach", "Delta Dental discloses data breach"),
    ("Guitar Center confirms data breach", "Tufts Medical Center confirms data breach"),
    ("First Financial confirms data breach", "First Group confirms data breach"),
    ("Bank of America confirms data breach", "Voice of America confirms data breach"),
    # Same product, attacker, vendor or reporter; different victims
    ("Acme confirms breach through Oracle EBS flaw", "Foo confirms breach through Oracle EBS flaw"),
    ("Salesloft breach impacts Cloudflare", "Salesloft breach impacts Zscaler"),
    ("ShinyHunters hackers breach Acme", "ShinyHunters hackers breach Foo"),
    ("ShinyHunters says it breached a bank", "ShinyHunters says it breached an airline"),
    ("LockBit ransomware attack disrupts Acme", "LockBit ransomware attack disrupts Foo"),
    ("Microsoft says hackers breached Acme", "Microsoft says hackers breached Foo"),
    ("Hackers breach Acme's supplier", "Acme confirms data breach"),
    ("CISA confirms cyberattack on a utility", "CISA confirms cyberattack on a dam"),
    # Two victims in one headline
    ("Acme and Foo disclose data breaches", "Foo discloses data breach"),
    # No company at all, sentence and title case
    ("Retailer confirms data breach", "Retailer says customer data stolen"),
    ("Major Hospital Confirms Data Breach Impacting Thousands", "Hospital Discloses Data Breach"),
    ("Hackers breach Microsoft Cloud Partner environments at Dicker Data",
     "Microsoft confirms data breach"),
])
def test_different_stories_stay_apart(a, b):
    for pair in ((a, b), (b, a)):
        got = br.merge_duplicates([_item(t) for t in pair])
        assert [(x["title"], x["also"]) for x in got] == [(t, []) for t in pair]


def test_merge_needs_known_dates_within_three_days():
    def count(p1, p2):
        return len(br.merge_duplicates([_item(VOYA[0], published=p1), _item(VOYA[1], published=p2)]))
    assert count("2026-12-22T10:00:00+00:00", "2026-12-19T10:00:00+00:00") == 1
    assert count("2026-12-22T10:00:00+00:00", "2026-12-19T09:59:00+00:00") == 2
    assert count("", "") == 2


def test_strongest_source_leads(monkeypatch):
    sec = _hit()
    sec["_source"].update(display_names=["Voya Financial, Inc.  (VOYA)  (CIK 0000723603)"],
                          file_date="2026-12-21")

    def get(url, **kw):
        if url == br.SEC_SEARCH_URL:
            return _Resp({"hits": {"hits": [sec]}})
        return _Resp([_pwn(Title="Voya Financial")])
    monkeypatch.setattr(br.fetch, "get", get)
    monkeypatch.setattr(br, "load_config", lambda: {"breach_disclosures": {**CFG, "sec_enabled": True}})
    got = br.collect_breaches([_news(t) for t in VOYA] + [_news("Acme confirms data breach")], now=NOW)
    assert [b["kind"] for b in got] == ["sec", "news"]
    assert [a["source"] for a in got[0]["also"]] == ["Have I Been Pwned", "S", "S"]
    assert got[1]["also"] == []


def test_two_filings_or_two_leaks_stay_separate():
    for kind in ("sec", "hibp"):
        assert len(br.merge_duplicates([_item("a", kind, "Acme"), _item("b", kind, "Acme")])) == 2


@pytest.mark.parametrize("title", [
    "Hackers breach Microsoft Cloud Partner environments at Dicker Data",
    "1Password Hack Began With a Fake Job Interview",
])
def test_headlines_missed_in_december_2026_now_match(title):
    assert len(br.match_news([_news(title)], CFG)) == 1


def test_also_links_are_rendered_and_escaped():
    also = [{"title": "<script>x</script> @bob [a](https://evil.test)", "link": "javascript:alert(1)",
             "source": "S2", "published": "2026-12-21"},
            {"title": "Second", "link": "https://two.test/a", "source": "S3", "published": ""}]
    b = [{**_item("Acme confirms data breach"), "also": also}]
    md = generate_markdown_report([], "now", breaches=b)
    html = generate_html_report([], "now", breaches=b)
    for out in (md, html):
        assert "Also: " in out and "https://two.test/a" in out and "S2" in out
        assert "<script>x" not in out and "javascript:" not in out
    assert "@bob" not in md and "](" not in md
    assert "Also: " not in generate_html_report([], "now", breaches=[_item("Acme confirms data breach")])
