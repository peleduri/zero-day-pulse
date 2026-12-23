# Makes the repo root importable (import pulse.*) when running pytest from anywhere.
import pytest


@pytest.fixture(autouse=True)
def _health_state_in_tmp(monkeypatch, tmp_path):
    """A test that runs main without --health-file must not write into state/."""
    monkeypatch.setenv("PULSE_HEALTH_PATH", str(tmp_path / "feed_health.json"))


@pytest.fixture(autouse=True)
def _history_file_in_tmp(monkeypatch, tmp_path):
    """No test that runs main.py may touch the committed state/history.jsonl."""
    monkeypatch.setenv("PULSE_HISTORY_PATH", str(tmp_path / "history.jsonl"))
