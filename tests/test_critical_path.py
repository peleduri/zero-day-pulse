"""Merge gate: would this change break the live site, lose data or publish an XSS?

Runs main.py the way the workflow does, with the real config and only the network
faked (below ``requests``, so it does not care how pulse/ makes its calls). Several
steps in main.py log their errors and carry on, so a crash there still exits 0. That
is why these tests look at the published files and not only at the exit code.

Keep it to failures worth blocking any PR for. Everything else has its own test file.
"""
import io
import json
import shutil
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import parse_qs, urlsplit
from xml.sax.saxutils import escape

import pytest
import requests
import yaml
from urllib3 import HTTPResponse

import main as pulse_main
from scripts import validate_artifact

CONFIG = yaml.safe_load((Path(__file__).parent.parent / "config" / "feeds.yaml").read_text())
NOW = datetime.now(timezone.utc)
YEAR = NOW.year
EXPLOITED, IN_KEV, HOSTILE = f"CVE-{YEAR}-11111", f"CVE-{YEAR}-22222", f"CVE-{YEAR}-33333"
PAYLOAD = '<script>pwn()</script><img src=x onerror=pwn()>" onmouseover="pwn()'
ENRICHMENT = {urlsplit(CONFIG["cisa_kev_url"]).hostname, "api.first.org", "api.github.com",
              "haveibeenpwned.com", "efts.sec.gov"}
NEWS = [
    (f"Acme Gateway zero-day {EXPLOITED} exploited in the wild", "https://news.test/a"),
    (f"Critical remote code execution {IN_KEV} in Acme Mail", "https://news.test/b"),
    (f"{PAYLOAD} zero-day {HOSTILE} exploited in the wild", "javascript:pwn()"),
]


def _rss(items):
    date = (NOW - timedelta(hours=1)).strftime("%a, %d %b %Y %H:%M:%S +0000")
    body = "".join(f"<item><title>{escape(t)}</title><link>{escape(u)}</link><pubDate>{date}</pubDate>"
                   f"<description>{escape(t)}</description></item>" for t, u in items)
    return f'<?xml version="1.0"?><rss version="2.0"><channel>{body}</channel></rss>'.encode()


def _kev(cve):
    return {"cveID": cve, "dateAdded": NOW.date().isoformat(), "vendorProject": "Acme", "product": "Acme",
            "vulnerabilityName": "Acme bug", "dueDate": (NOW + timedelta(days=21)).date().isoformat()}


class Internet:
    """Answers every request. ``down`` is a set of hosts, or "all"."""

    def __init__(self):
        self.down, self.kev = set(), [_kev(IN_KEV)]
        self.feeds = [f["url"] for f in CONFIG["feeds"]]
        self.news = next(u for u in self.feeds if urlsplit(u).hostname not in ENRICHMENT)

    def reply(self, url):
        host = urlsplit(url).hostname
        if self.down == "all" or host in self.down:
            return 503, b"down"
        if url == self.news:
            return 200, _rss(NEWS)
        if url in self.feeds:
            return 200, _rss([])
        if url == CONFIG["cisa_kev_url"]:
            return 200, {"vulnerabilities": self.kev}
        if host == "api.first.org":
            cves = parse_qs(urlsplit(url).query)["cve"][0].split(",")
            return 200, {"data": [{"cve": c, "epss": "0.9", "percentile": "0.99"} for c in cves]}
        if host == "api.github.com":
            return 200, []
        if host == "haveibeenpwned.com":
            return 200, [{"Name": "Acme", "Title": "Acme", "PwnCount": 10**9, "IsVerified": True,
                          "AddedDate": (NOW - timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")}]
        return 404, b""

    def send(self, adapter, request, **kwargs):
        status, body = self.reply(request.url)
        if not isinstance(body, bytes):
            body = json.dumps(body).encode()
        resp = requests.Response()
        resp.status_code, resp.url, resp.request = status, request.url, request
        resp.raw = HTTPResponse(io.BytesIO(body), status=status, preload_content=False)
        return resp


@pytest.fixture
def site(monkeypatch, tmp_path):
    """An empty checkout. ``run()`` is one scheduled run, returning main's exit code."""
    net = Internet()
    monkeypatch.setattr(requests.adapters.HTTPAdapter, "send",
                        lambda adapter, request, **kw: net.send(adapter, request, **kw))
    monkeypatch.setattr("time.sleep", lambda s: None)
    for name in ("STATE", "SIGNALS", "SCOREBOARD"):
        monkeypatch.delenv(f"PULSE_{name}_PATH", raising=False)
    monkeypatch.setenv("GITHUB_RUN_ID", "1")
    root = tmp_path / "checkout"
    root.mkdir()
    monkeypatch.chdir(root)
    return SimpleNamespace(
        net=net, root=root,
        run=lambda: pulse_main.main(["--lookback-hours", "24", "--output-dir", "reports"]),
        load=lambda name: json.loads((root / name).read_text()))


def _findings(site):
    return {c: f for f in site.load("docs/latest.json")["findings"] for c in f["cve_ids"]}


def test_full_run_publishes_every_section(site):
    assert site.run() == 0
    found = _findings(site)
    assert found[EXPLOITED]["is_zero_day"] and found[EXPLOITED]["epss"] == 0.9
    assert found[IN_KEV]["in_kev"]
    for page in ("reports/latest.md", "docs/index.html"):
        assert EXPLOITED in (site.root / page).read_text(), page
    # Steps that swallow their own errors: a crash shows only as a missing result
    assert EXPLOITED in site.load("state/first_signal.json"), "Beat KEV signals were not saved"
    assert site.load("docs/scoreboard.json"), "Beat KEV panel is gone"
    if CONFIG.get("breach_disclosures"):
        assert site.load("docs/latest.json")["breaches"], "breach section is empty"


def test_output_passes_the_publish_gate(site, tmp_path):
    """The publish job refuses the whole report if this fails."""
    assert site.run() == 0
    out = tmp_path / "out"
    assert validate_artifact.main(["pack", ".", str(out), "--run-id", "1"]) == 0
    artifact = shutil.make_archive(str(tmp_path / "artifact"), "zip", out)
    assert validate_artifact.main(["apply", artifact, ".", "--run-id", "1"]) == 0


def test_next_run_remembers_the_last_one(site):
    assert site.run() == 0
    site.net.kev.append(_kev(EXPLOITED))
    assert site.run() == 0
    assert EXPLOITED in json.dumps(site.load("reports/changes.json")["changes"]), "KEV alert was lost"
    rows = (site.root / "state/kev_scoreboard.jsonl").read_text()
    assert EXPLOITED in rows, "Beat KEV row was not written"


def test_hostile_feed_cannot_run_script_on_the_dashboard(site):
    assert site.run() == 0
    page = (site.root / "docs/index.html").read_text()
    assert HOSTILE in page  # it did reach the page
    bad = []

    class Scan(HTMLParser):
        tag = None

        def handle_starttag(self, tag, attrs):
            self.tag = tag
            for name, value in attrs:
                value = (value or "").strip().lower()
                if (name.startswith("on") and "pwn" in value) or value.startswith(("javascript:", "data:text")):
                    bad.append(f"<{tag} {name}={value!r}>")

        def handle_data(self, data):
            if self.tag == "script" and "pwn" in data:
                bad.append("feed text inside <script>")

        def handle_endtag(self, tag):
            self.tag = None

    Scan().feed(page)
    assert not bad


def test_survives_outages(site):
    site.net.down = ENRICHMENT
    assert site.run() == 0
    assert EXPLOITED in _findings(site), "an optional source being down lost the report"

    # Everything down: fail loudly and leave the last good report and state alone
    kept = {p: p.read_bytes() for p in site.root.rglob("*") if p.is_file() and "health" not in p.name}
    site.net.down = "all"
    assert site.run() != 0
    assert all(p.read_bytes() == data for p, data in kept.items())
