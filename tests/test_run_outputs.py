"""Two full offline runs of main.py on copies of the real state files, then the publish gate."""
import json
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import main as main_mod
from pulse import cve_record, exploited_lists
from pulse import scoreboard as sb
from scripts import validate_artifact as va
from tests.test_agent_file import strings

FIXTURES = Path(__file__).parent / "fixtures"
NOW = datetime(2026, 12, 23, 18, 0, tzinfo=timezone.utc)
STATE = ("last_run.json", "first_signal.json", "kev_scoreboard.jsonl")
NEWS = """<?xml version="1.0"?><rss version="2.0"><channel><title>N</title><item>
<title>Critical Acme Gateway flaw exploited in attacks</title><link>https://n.example/acme</link>
<pubDate>{}</pubDate><description>Tracked as CVE-2026-55501.</description></item></channel></rss>"""


def _get(records):
    def get(url, **kw):
        if "known_exploited" in url:
            data = {"vulnerabilities": records}
        elif url.startswith(cve_record.CVE_RECORD_URL):
            data = {"cveMetadata": {"datePublished": "2026-12-01T00:00:00Z"}, "containers": {"cna": {"affected": [
                {"vendor": "Acme", "product": "Gateway", "versions": [{"version": "9.0", "lessThan": "9.3", "status": "affected"}]}]}}}
        elif url == exploited_lists.API_URL:
            data = {"data": [{"vulnerability": {"vulnId": "CVE-2026-55502"},
                              "gcve": {"origin_uuid": next(iter(exploited_lists.CATALOGUES))},
                              "status": {"exploited": True, "status_reason": "confirmed"},
                              "timestamps": {"asserted_at": "2026-12-20T00:00:00Z"}}]}
        elif "bleepingcomputer" in url:
            data = NEWS.format(datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000"))
        else:
            raise RuntimeError("offline")
        text = data if isinstance(data, str) else json.dumps(data)
        return mock.Mock(content=text.encode(), text=text, json=lambda: json.loads(text), status_code=200, url=url)
    return get


def _run(d, run_id, now, records, monkeypatch):
    monkeypatch.setattr("pulse.fetch.get", _get(records))
    monkeypatch.setattr(exploited_lists, "enabled", lambda config: True)
    monkeypatch.setattr("pulse.feeds.time.sleep", lambda s: None)
    monkeypatch.setattr("pulse.breaches.time.sleep", lambda s: None)
    monkeypatch.setattr(sb, "_utcnow", lambda: now)
    monkeypatch.setattr(sb, "CORRECTIONS_PATH", FIXTURES / "scoreboard_corrections.yaml")
    monkeypatch.setenv("GITHUB_RUN_ID", run_id)
    s = d / "state"
    assert main_mod.main(["--output-dir", str(d / "reports"), "--state-file", str(s / "last_run.json"),
                          "--signals-file", str(s / "first_signal.json"),
                          "--scoreboard-file", str(s / "kev_scoreboard.jsonl"),
                          "--health-file", str(s / "feed_health.json"),
                          "--history-file", str(s / "history.jsonl")]) == 0
    return json.loads((d / "docs" / "scoreboard.json").read_text())


def _files(root, *tops):
    return {p.relative_to(root).as_posix() for top in tops for p in (root / top).rglob("*") if p.is_file()}


def test_two_runs_keep_the_numbers_and_every_file_passes_the_gate(tmp_path, monkeypatch):
    before, d = tmp_path / "before", tmp_path / "run"
    for root in (before, d):
        (root / "state").mkdir(parents=True)
        for name in STATE:
            shutil.copy(FIXTURES / name, root / "state" / name)
    rows = [json.loads(x) for x in (FIXTURES / "kev_scoreboard.jsonl").read_text().splitlines()[1:]]
    records = [{"cveID": r["cve"], "dateAdded": r["kev_date_added"], "vendorProject": r["vendor"],
                "product": r["product"]} for r in rows]
    published = json.loads((FIXTURES / "scoreboard_windows.json").read_text())

    for n in (1, 2):
        out = _run(d, str(n), NOW + timedelta(hours=3 * (n - 1)), records, monkeypatch)
        for days, w in published.items():
            assert {k: out["windows"][days][k] for k in w} == w
        everyone = out["windows"]["30"]["all"]
        assert [everyone[k] for k in ("counted", "earlier", "median_lead", "max_lead", "missed")] == [47, 5, 6, 19, 40]
        assert va.main(["pack", str(d), str(tmp_path / f"out{n}"), "--run-id", str(n)]) == 0

    # Whatever a run writes must be on the gate's list, or the next run starts without it
    wrote = {f for f in _files(d, "docs", "reports", "state") if not f.startswith("reports/pulse_")}
    assert _files(tmp_path / "out2", "docs", "reports", "state") == wrote
    assert {"state/kev_annotations.json", "state/feed_health.json", "state/catalogue_claims.json", "state/history.jsonl",
            "docs/history.json", "docs/cve/CVE-2026-55501.html", "docs/cve/CVE-2026-55501.json",
            "docs/feeds/findings.xml", "docs/feeds/changes.xml", "docs/feeds/breaches.xml",
            "docs/agent/v1/status.json", "docs/agent/v1/findings.json"} <= wrote
    va.check(va.read_tree(d), "2", previous=before)      # the stored rows survived
    assert "CVE-2026-55501" in json.loads((d / "state" / "first_signal.json").read_text())
    (finding,) = [f for f in json.loads((d / "docs" / "latest.json").read_text())["findings"]
                  if f["cve_ids"] == ["CVE-2026-55501"]]
    assert finding["exploited_now"] and finding["packages"][0]["fixed"] == "9.3"
    agent = {p.name: json.loads(p.read_text()) for p in (d / "docs" / "agent" / "v1").iterdir()}
    list(strings(agent))      # every file fits its own schema
    assert len(agent["kev_lead_times.json"]["rows"]) == len(rows)
