#!/usr/bin/env python3
"""Should a scheduled run go ahead?  schedule_guard.py LATEST_JSON

Prints run=false only when the last published report is under MIN_AGE_HOURS old.
Cron fires more often than reports are needed, because GitHub starts runs late or not
at all. Any doubt (no report, unreadable, no time zone, dated in the future) means run.
"""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

MIN_AGE_HOURS = 4


def should_run(path, now=None):
    now = now or datetime.now(timezone.utc)
    try:
        generated = json.loads(Path(path).read_text(encoding="utf-8"))["generated"]
        age = now - datetime.fromisoformat(generated.replace("Z", "+00:00"))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError):
        return True
    return not timedelta(0) <= age < timedelta(hours=MIN_AGE_HOURS)


if __name__ == "__main__":
    print(f"run={str(should_run(sys.argv[1])).lower()}")
