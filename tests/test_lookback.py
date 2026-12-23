"""Automatic lookback and ``covered_until`` (state/last_run.json)."""
import json
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import pytest

import main as main_mod
from pulse import feeds, state as ps

NOW = datetime(2026, 12, 23, 18, 0, tzinfo=timezone.utc)
# A copy: the live file changes every run, and a test must not depend on it.
REAL_STATE = Path(__file__).parent / "fixtures" / "last_run.json"
NEWS = [{"title": "t", "source": "News"}]


def _ago(hours, now=NOW):
    return (now - timedelta(hours=hours)).isoformat()


@pytest.mark.parametrize("state, expected", [
    (None, 24),                                                        # baseline
    ({}, 24),
    ({"covered_until": _ago(6)}, 24),                                  # floor
    ({"covered_until": _ago(28.4)}, 35),                               # 29 rounded up + 6 margin
    ({"covered_until": _ago(500)}, 168),                               # cap
    ({"covered_until": _ago(-5)}, 24),                                 # future, nothing else known
    ({"covered_until": _ago(-5), "generated_at": _ago(40)}, 46),       # future -> generated_at
    ({"covered_until": "garbage", "generated_at": _ago(40)}, 46),      # corrupt
    ({"covered_until": 12345, "generated_at": _ago(40)}, 46),          # wrong type
    ({"generated_at": _ago(40)}, 46),                                  # older state file
    ({"covered_until": _ago(40)[:-6], "generated_at": _ago(1)}, 46),   # no timezone = UTC
])
def test_auto_lookback(state, expected):
    assert ps.auto_lookback_hours(state, NOW) == expected


def test_real_state_file_without_the_key_uses_generated_at():
    st = ps.load_state(str(REAL_STATE))
    st.pop("covered_until")
    st["generated_at"] = _ago(40)
    assert ps.auto_lookback_hours(st, NOW) == 46


def _advance(prev_hours, lookback, entries=NEWS):
    st = {"covered_until": _ago(prev_hours)}
    return ps.advance_coverage(st, NOW, NOW + timedelta(minutes=2), lookback, entries), st["covered_until"]


def test_covering_run_advances():
    got, _ = _advance(28, 34)
    assert got == NOW.isoformat()


def test_short_explicit_run_does_not_hide_a_gap():
    got, prev = _advance(28, 1)
    assert got == prev
    # the next automatic run still reaches back over the whole gap
    assert ps.auto_lookback_hours({"covered_until": got}, NOW + timedelta(hours=6)) == 40


def test_run_at_the_cap_advances_instead_of_sticking():
    assert _advance(400, 168)[0] == NOW.isoformat()


def test_only_kev_entries_do_not_advance():
    got, prev = _advance(10, 24, [{"title": "k", "is_kev": True}])
    assert got == prev


def test_kev_entry_added_late_on_the_previous_day_is_kept():
    # dateAdded is a bare date: yesterday 00:00 is outside a 24h window
    day = (datetime.now(timezone.utc) - timedelta(hours=24)).date().isoformat()
    old = (datetime.now(timezone.utc) - timedelta(hours=72)).date().isoformat()
    out = feeds.fetch_cisa_kev(24, [{"cveID": "CVE-2026-0001", "dateAdded": day},
                                    {"cveID": "CVE-2026-0002", "dateAdded": old}])
    assert [e["id"] for e in out] == ["CVE-2026-0001"]


# ── through main.py ───────────────────────────────────────────────────────────

def _main(tmp_path, args, entries):
    seen = {}

    def collect(lookback_hours, kev_records, **_):
        seen["hours"] = lookback_hours
        return [dict(e) for e in entries]

    with mock.patch("pulse.feeds.collect_all_feeds", side_effect=collect), \
            mock.patch("pulse.intel.load_kev_catalog", return_value=None), \
            mock.patch("pulse.fetch.get", side_effect=RuntimeError("offline")), \
            mock.patch("pulse.intel.fetch_epss", return_value=None), \
            mock.patch("pulse.breaches.collect_breaches", return_value=[]):
        rc = main_mod.main(args + ["--output-dir", str(tmp_path / "reports"),
                                   "--state-file", str(tmp_path / "last_run.json"),
                                   "--signals-file", str(tmp_path / "first_signal.json"),
                                   "--scoreboard-file", str(tmp_path / "kev_scoreboard.jsonl")])
    return rc, seen["hours"], json.loads((tmp_path / "last_run.json").read_text())


@pytest.fixture
def with_state(tmp_path):
    shutil.copy(REAL_STATE, tmp_path / "last_run.json")
    st = json.loads((tmp_path / "last_run.json").read_text())
    now = datetime.now(timezone.utc)
    st["covered_until"] = _ago(30, now)
    st["generated_at"] = _ago(1, now)
    (tmp_path / "last_run.json").write_text(json.dumps(st))
    return tmp_path, st


ENTRY = [{"id": "a", "title": "a zero-day", "summary": "", "source": "News", "published": ""}]


def test_main_automatic_run_covers_and_advances(with_state):
    tmp_path, before = with_state
    rc, hours, after = _main(tmp_path, [], ENTRY)
    assert rc == 0 and hours == 37
    assert after["covered_until"] > before["covered_until"]


def test_main_explicit_hours_used_as_is_and_gap_kept(with_state):
    tmp_path, before = with_state
    rc, hours, after = _main(tmp_path, ["--lookback-hours", "2"], ENTRY)
    assert rc == 0 and hours == 2
    assert after["covered_until"] == before["covered_until"]


def test_main_nothing_collected_leaves_state_alone(with_state):
    tmp_path, before = with_state
    rc, _, after = _main(tmp_path, [], [])
    assert rc == 1 and after == before


def test_main_failure_before_save_leaves_state_alone(with_state):
    tmp_path, before = with_state
    with mock.patch("pulse.report.save_reports", side_effect=RuntimeError("disk full")), \
            pytest.raises(RuntimeError):
        _main(tmp_path, [], ENTRY)
    assert json.loads((tmp_path / "last_run.json").read_text()) == before
