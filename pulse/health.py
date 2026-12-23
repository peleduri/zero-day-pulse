"""Feed health: which sources stopped answering.

``state/feed_health.json`` holds ``{"feeds": {name: {last_success, last_item, failures}}}``
where ``failures`` counts failed runs in a row. ``docs/health.json`` publishes the
same plus the list of failing feeds. Feeds removed from the config are forgotten.
A missing or corrupt file starts the counts again; nothing here is fatal.
"""
import json
import logging
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

DEFAULT_HEALTH_PATH = "state/feed_health.json"
HEALTH_PATH_ENV = "PULSE_HEALTH_PATH"
FAILURE_THRESHOLD = 4   # one day at the 6-hourly schedule


def health_path(path: Optional[str] = None) -> str:
    """Explicit path, else ``$PULSE_HEALTH_PATH``, else ``state/feed_health.json``."""
    return path or os.environ.get(HEALTH_PATH_ENV) or DEFAULT_HEALTH_PATH


def _clean(raw) -> Dict:
    raw = raw if isinstance(raw, dict) else {}
    failures = raw.get("failures")
    return {
        "last_success": raw["last_success"] if isinstance(raw.get("last_success"), str) else None,
        "last_item":    raw["last_item"] if isinstance(raw.get("last_item"), str) else None,
        "failures":     failures if type(failures) is int and failures > 0 else 0,
    }


def load_health(path: Optional[str] = None) -> Dict[str, Dict]:
    """Health per feed from the last run; {} if the file is missing or corrupt."""
    p = Path(health_path(path))
    if not p.exists():
        return {}
    try:
        feeds = json.loads(p.read_text(encoding="utf-8"))["feeds"]
        return {str(name): _clean(raw) for name, raw in feeds.items()}
    except Exception as e:
        logger.warning(f"[health] corrupt health file {p} ({e}); counting from zero")
        return {}


def update_health(previous: Dict[str, Dict], results: Dict[str, Dict], now: datetime) -> Dict[str, Dict]:
    """``previous`` moved on by one run. ``results`` is what collect_all_feeds filled."""
    feeds = {}
    for name, result in results.items():
        old = _clean(previous.get(name))
        if result.get("ok"):
            feeds[name] = {"last_success": now.isoformat(),
                           "last_item": result.get("last_item") or old["last_item"], "failures": 0}
        else:
            feeds[name] = {**old, "failures": old["failures"] + 1}
    return feeds


def failing_feeds(feeds: Dict[str, Dict]) -> List[str]:
    return sorted(name for name, f in feeds.items() if f["failures"] >= FAILURE_THRESHOLD)


def _write(p: Path, data: Dict) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, p)


def record_health(results: Dict[str, Dict], output_dir: str, path: Optional[str] = None,
                  now: Optional[datetime] = None) -> List[str]:
    """Update the state file, write ``docs/health.json`` next to ``docs/latest.json``
    and return the feeds with FAILURE_THRESHOLD or more failures in a row."""
    now = now or datetime.now(timezone.utc)
    feeds = update_health(load_health(path), results, now)
    failing = failing_feeds(feeds)
    for name in failing:
        logger.warning(f"[health] {name}: {feeds[name]['failures']} failed runs in a row, "
                       f"last success {feeds[name]['last_success'] or 'never recorded'}")
    _write(Path(health_path(path)), {"feeds": feeds})
    _write(Path(output_dir).parent / "docs" / "health.json", {
        "generated": now.isoformat(), "failure_threshold": FAILURE_THRESHOLD,
        "failing": failing, "feeds": feeds})
    return failing
