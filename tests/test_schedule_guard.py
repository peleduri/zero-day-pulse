"""Which scheduled runs are skipped (scripts/schedule_guard.py)."""
import importlib.util
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

_path = Path(__file__).resolve().parent.parent / "scripts" / "schedule_guard.py"
_spec = importlib.util.spec_from_file_location("schedule_guard", _path)
guard = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(guard)

NOW = datetime(2026, 12, 23, 12, 0, tzinfo=timezone.utc)


@pytest.mark.parametrize("hours,run", [(0, False), (3.9, False), (4, True), (30, True), (-1, True)])
def test_age_of_the_last_report(tmp_path, hours, run):
    p = tmp_path / "latest.json"
    p.write_text(json.dumps({"generated": (NOW - timedelta(hours=hours)).isoformat()}))
    assert guard.should_run(p, NOW) is run


@pytest.mark.parametrize("text", ["", "{", "[]", "{}", '{"generated": null}', '{"generated": 5}',
                                  '{"generated": "x"}', '{"generated": "2026-12-23T11:00:00"}'])
def test_unreadable_report_means_run(tmp_path, text):
    p = tmp_path / "latest.json"
    p.write_text(text)
    assert guard.should_run(p, NOW) is True


def test_no_report_means_run(tmp_path):
    assert guard.should_run(tmp_path / "none.json", NOW) is True
