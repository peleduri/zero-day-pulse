import json
from datetime import datetime, timedelta, timezone
from unittest import mock

import pytest

import main as pulse_main
from pulse import feeds, health

NOW = datetime(2026, 12, 23, 12, tzinfo=timezone.utc)
OK = {"ok": True, "last_item": "2026-12-20T00:00:00+00:00"}
BAD = {"ok": False, "last_item": None}


def _run(tmp_path, results, now=NOW):
    return health.record_health(results, str(tmp_path / "reports"), str(tmp_path / "h.json"), now)


def _public(tmp_path):
    return json.loads((tmp_path / "docs" / "health.json").read_text())


def test_counts_failures_warns_at_four_and_resets(tmp_path, caplog):
    assert _run(tmp_path, {"A": OK, "B": OK}) == []
    for i in range(1, 4):
        assert _run(tmp_path, {"A": BAD, "B": OK}, NOW + timedelta(hours=6 * i)) == []
    assert "[health]" not in caplog.text
    assert _run(tmp_path, {"A": BAD, "B": OK}, NOW + timedelta(hours=24)) == ["A"]
    assert "[health] A: 4 failed runs in a row, last success 2026-12-23T12:00:00+00:00" in caplog.text

    data = _public(tmp_path)
    assert (data["failing"], data["failure_threshold"]) == (["A"], 4)
    assert data["feeds"]["A"] == {"last_success": NOW.isoformat(), "last_item": OK["last_item"], "failures": 4}
    assert data["feeds"]["B"]["failures"] == 0

    assert _run(tmp_path, {"A": OK}) == []
    assert _public(tmp_path)["feeds"]["A"]["failures"] == 0
    assert list(_public(tmp_path)["feeds"]) == ["A"]    # B left the config


@pytest.mark.parametrize("text", ["", "{", "[]", "null", '{"feeds": []}', "\ud800"])
def test_corrupt_file_starts_again(tmp_path, text):
    (tmp_path / "h.json").write_bytes(text.encode("utf-8", "surrogatepass"))
    _run(tmp_path, {"A": BAD})
    assert json.loads((tmp_path / "h.json").read_text())["feeds"]["A"]["failures"] == 1


def test_wrong_types_in_a_record_are_dropped(tmp_path):
    (tmp_path / "h.json").write_text(json.dumps({"feeds": {
        "A": {"last_success": 5, "last_item": [], "failures": "9"}, "B": None, "C": {"failures": True}}}))
    assert set(map(str, health.load_health(str(tmp_path / "h.json")).values())) == {
        str({"last_success": None, "last_item": None, "failures": 0})}


def test_failed_write_keeps_the_old_file(tmp_path, monkeypatch):
    _run(tmp_path, {"A": OK})
    before = (tmp_path / "h.json").read_text()
    monkeypatch.setattr(health.os, "replace", mock.Mock(side_effect=OSError("disk")))
    with pytest.raises(OSError):
        _run(tmp_path, {"A": BAD})
    assert (tmp_path / "h.json").read_text() == before


def test_path_precedence(monkeypatch):
    monkeypatch.setenv(health.HEALTH_PATH_ENV, "env.json")
    assert (health.health_path("cli.json"), health.health_path()) == ("cli.json", "env.json")
    monkeypatch.delenv(health.HEALTH_PATH_ENV)
    assert health.health_path() == "state/feed_health.json"


def test_collection_reports_every_source(monkeypatch):
    rss = (b"<rss><channel><item><title>old</title><pubDate>Mon, 02 Nov 2026 10:00:00 GMT</pubDate></item>"
           b"<item><title>future</title><pubDate>Mon, 02 Nov 2999 10:00:00 GMT</pubDate></item></channel></rss>")
    atom = (b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>t</title>'
            b"<updated>2026-11-03T10:00:00Z</updated></entry></feed>")

    def get(url, **kw):
        if "down" in url:
            raise RuntimeError("404")
        if url.startswith("https://api.github.com/"):
            return mock.Mock(json=lambda: [{"published_at": "2026-11-04T10:00:00Z", "ghsa_id": "GHSA-x"}])
        return mock.Mock(content=atom if "atom" in url else rss)
    monkeypatch.setattr(feeds.fetch, "get", get)
    monkeypatch.setattr(feeds.time, "sleep", lambda s: None)
    monkeypatch.setattr(feeds, "load_config", lambda: {"feeds": [
        {"name": n, "url": f"https://{n}.test"} for n in ("rss", "atom", "down")]})
    results = {}
    feeds.collect_all_feeds(1, [{"cveID": "CVE-2026-0001", "dateAdded": "2026-11-05"}], results=results)
    assert results == {
        "rss": {"ok": True, "last_item": "2026-11-02T10:00:00+00:00"},
        "atom": {"ok": True, "last_item": "2026-11-03T10:00:00+00:00"},
        "down": {"ok": False, "last_item": None},
        "CISA KEV": {"ok": True, "last_item": "2026-11-05T00:00:00+00:00"},
        "GitHub Security Advisories": {"ok": True, "last_item": "2026-11-04T10:00:00+00:00"},
    }
    feeds.collect_all_feeds(1, None, results=results)
    assert results["CISA KEV"]["ok"] is False


def test_main_records_health_even_when_nothing_was_collected(monkeypatch, tmp_path):
    monkeypatch.setattr("pulse.fetch.get", mock.Mock(side_effect=RuntimeError("offline")))
    monkeypatch.setattr(feeds.time, "sleep", lambda s: None)
    args = ["--output-dir", str(tmp_path / "reports"), "--state-file", str(tmp_path / "s.json"),
            "--health-file", str(tmp_path / "h.json")]
    assert pulse_main.main(args) == 1
    data = _public(tmp_path)
    assert data["feeds"]["Rapid7 Blog"] == {"last_success": None, "last_item": None, "failures": 1}
    assert "Protect AI Blog" not in data["feeds"]
