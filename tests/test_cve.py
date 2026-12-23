"""CVE id length and shape, everywhere ids are parsed."""
import json
import logging
from unittest import mock

import pytest

from pulse import intel, scoreboard as sb, state as ps
from pulse.cve import norm_cve
from pulse.filter import attach_cve_ids, extract_cve_ids

LONGEST = "CVE-2026-" + "1" * 19
TOO_LONG = "CVE-2026-" + "1" * 20
GOOD = "CVE-2026-0001"


@pytest.mark.parametrize("value, expected", [
    (GOOD, GOOD), (" cve-2026-0001 ", GOOD), (LONGEST, LONGEST), (TOO_LONG, None),
    ("CVE-2026-001", None), ("CVE-2026-0001x", None), (GOOD + "\nx", None),
    ("CVE-٢٠٢٦-0001", None),      # non-ASCII digits
    (None, None), (12, None)])
def test_norm_cve(value, expected):
    assert norm_cve(value) == expected


def test_text_extraction_skips_overlong_ids_instead_of_cutting_them():
    assert extract_cve_ids(f"{TOO_LONG} and {GOOD}, {LONGEST}.") == [GOOD, LONGEST]


def test_structured_ids_are_checked_too():
    e = attach_cve_ids([{"title": "t", "summary": "", "cve_ids": [TOO_LONG, "cve-2026-0001"]}])[0]
    assert e["cve_ids"] == [GOOD]


def test_overlong_id_never_reaches_the_epss_url():
    resp = mock.Mock(json=lambda: {"data": []})
    with mock.patch("requests.get", return_value=resp) as get:
        assert intel.fetch_epss([TOO_LONG]) == {}
        assert not get.called


def test_invalid_ids_already_stored_are_dropped_and_the_rest_kept(tmp_path, caplog):
    e = {"first_seen": "2026-12-20T00:00:00+00:00", "last_seen": "2026-12-20T00:00:00+00:00"}
    p = tmp_path / "last_run.json"
    p.write_text(json.dumps({"cves": {TOO_LONG: e, GOOD: e}}))
    with caplog.at_level(logging.WARNING):
        assert list(ps.load_state(str(p))["cves"]) == [GOOD]
    assert "dropped 1 invalid" in caplog.text

    s = {"observed_at": "2026-12-20T00:00:00+00:00", "source": "News"}
    p = tmp_path / "first_signal.json"
    p.write_text(json.dumps({TOO_LONG: s, GOOD: s}))
    assert list(sb.load_signals(str(p))) == [GOOD]


def test_corrections_and_the_publish_gate_use_the_same_limit(tmp_path):
    from scripts import validate_artifact as va
    p = tmp_path / "corrections.yaml"
    item = "  - {{cve: {}, action: void, link: 'https://n.example/1', reason: r}}\n"
    p.write_text("corrections:\n" + item.format(TOO_LONG) + item.format(GOOD))
    assert list(sb.load_corrections(p)) == [GOOD]

    # A stored row with an invalid id is dropped by the pipeline, so the gate must not demand it back
    row = {"kev_date_added": "2026-12-20", "bucket": "missed"}
    lines = [{"go_live": "2026-11-18"}, {**row, "cve": TOO_LONG}, {**row, "cve": GOOD}]
    path = tmp_path / "sb.jsonl"
    path.write_text("\n".join(map(json.dumps, lines)) + "\n")
    assert list(va._scoreboard(path.read_text())[1]) == [r["cve"] for r in sb.load_scoreboard(str(path))[1]] == [GOOD]
