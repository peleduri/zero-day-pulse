"""Rolling 30-day change history (``state/history.jsonl``, published as ``docs/history.json``).

One JSON object per line, oldest first::

    {"date": "2026-12-23T18:00:00Z", "run_id": "1", "kind": "entered_kev", "cve": "CVE-2026-0001",
     "kev_date_added": "2026-12-23", "kev_due_date": "2027-01-13", "kev_ransomware": false}

Kinds and their extra fields:

* ``entered_kev``     -- ``kev_date_added``, ``kev_due_date``, ``kev_ransomware``; also for a CVE
  that is new here and was just added to KEV (:func:`straight_to_kev`)
* ``epss_crossed``    -- ``threshold``, ``old_epss``, ``new_epss``
* ``ransomware_flag`` -- ``kev_ransomware`` (the new value)
* ``new_stack_hit``   -- none; the matching My Stack terms are never stored
* ``breach_listed``   -- ``source`` (sec/hibp/wa/news), ``id`` (hash), ``accounts``, ``also`` (ids
  of the reports merged into it); no ``cve``. ``wa`` has ``washington_residents`` instead of
  ``accounts``: residents of that state only, null if not known

Only ids, dates, numbers and flags: no titles, names or links from feeds.
"""
import hashlib
import json
import logging
import math
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from pulse.cve import norm_cve
from pulse.report import _day, _write_json
from pulse.scoreboard import _atomic_write, _parse_ts
from pulse.urls import link_host, safe_url

logger = logging.getLogger(__name__)

DEFAULT_HISTORY_PATH = "state/history.jsonl"
HISTORY_PATH_ENV = "PULSE_HISTORY_PATH"
HISTORY_DAYS = 30
NEW_KEV_DAYS = 7        # the longest lookback: an older KEV date is not news
HISTORY_CAP = 2000        # lines
MAX_ALSO = 20

# One page per record here; news headlines arrive under different links instead
_RECORD_HOSTS = ("www.sec.gov", "haveibeenpwned.com")
_BREACH_ID_RE = re.compile(r"[0-9a-f]{16}")
_RUN_ID_RE = re.compile(r"[A-Za-z0-9_-]{1,40}")


def history_path(path: Optional[str] = None) -> str:
    """Explicit path, else ``$PULSE_HISTORY_PATH``, else ``state/history.jsonl``."""
    return path or os.environ.get(HISTORY_PATH_ENV) or DEFAULT_HISTORY_PATH


def utc_stamp(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def breach_id(b: Dict) -> str:
    """Stable id of a breach or of one of its ``also`` reports: our record number if it
    has one, the link of a filing or leak, the title of a headline."""
    if b.get("record"):
        return hashlib.sha256(str(b["record"]).encode("utf-8", "replace")).hexdigest()[:16]
    link = safe_url(b.get("link"))
    key = link if link_host(link) in _RECORD_HOSTS else " ".join(str(b.get("title") or "").lower().split())
    return hashlib.sha256(key.encode("utf-8", "replace")).hexdigest()[:16]


def breach_event(b: Dict) -> Dict:
    event = {"kind": "breach_listed", "source": b.get("kind"), "id": breach_id(b),
             "accounts": b.get("accounts"), "also": [breach_id(a) for a in b.get("also") or []]}
    if event["source"] == "wa":
        event["washington_residents"] = b.get("washington_residents")
    return event


def find_breach(events: List[Dict], new: Dict) -> Optional[Dict]:
    """The stored event for the same breach as ``new`` (from :func:`breach_event`).

    The reports merged into a breach change from run to run, so a headline is also
    known by any of them. A filing or leak only by itself: it is news of its own.
    """
    ids = {new["id"], *(new.get("also") or [] if new["source"] == "news" else [])}
    return next((e for e in events if e["kind"] == "breach_listed" and ids & {e["id"], *e.get("also", [])}), None)


def _score(v) -> Optional[float]:
    ok = isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and 0 <= v <= 1
    return float(v) if ok else None


def _clean(raw) -> Optional[Dict]:
    """``raw`` with known, valid fields only; None if it is not an event."""
    if not isinstance(raw, dict):
        return None
    when, kind = _parse_ts(raw.get("date")), raw.get("kind")
    run_id = str(raw.get("run_id") or "")
    if when is None:
        return None
    out = {"date": utc_stamp(when), "run_id": run_id if _RUN_ID_RE.fullmatch(run_id) else "", "kind": kind}
    if kind == "breach_listed":
        if raw.get("source") not in ("sec", "hibp", "wa", "news") or not _BREACH_ID_RE.fullmatch(str(raw.get("id"))):
            return None
        out.update(source=raw["source"], id=raw["id"])
        if raw["source"] == "wa":
            residents = raw.get("washington_residents")
            out["washington_residents"] = residents if type(residents) is int and residents >= 0 else None
        elif type(raw.get("accounts")) is int:
            out["accounts"] = raw["accounts"]
        also = raw.get("also") if isinstance(raw.get("also"), list) else []
        also = sorted({a for a in also if isinstance(a, str) and _BREACH_ID_RE.fullmatch(a)} - {raw["id"]})
        if also:
            out["also"] = also[:MAX_ALSO]
        return out
    cve = raw.get("cve")
    if not cve or norm_cve(cve) != cve:
        return None
    out["cve"] = cve
    if kind == "entered_kev":
        out.update(kev_date_added=_day(raw.get("kev_date_added")) or None,
                   kev_due_date=_day(raw.get("kev_due_date")) or None,
                   kev_ransomware=raw.get("kev_ransomware") is True)
    elif kind == "epss_crossed":
        out.update({k: _score(raw.get(k)) for k in ("threshold", "old_epss", "new_epss")})
    elif kind == "ransomware_flag":
        out["kev_ransomware"] = raw.get("kev_ransomware") is True
    elif kind != "new_stack_hit":
        return None
    return out


def load_history(path: Optional[str] = None) -> List[Dict]:
    """Valid events in file order; corrupt lines are skipped. [] if there is no file."""
    p = Path(history_path(path))
    if not p.exists():
        return []
    events, bad = [], 0
    for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.strip():
            continue
        try:
            event = _clean(json.loads(line))
        except (ValueError, RecursionError, OverflowError):
            event = None
        if event:
            events.append(event)
        else:
            bad += 1
    if bad:
        logger.warning(f"[history] {p}: {bad} invalid line(s) skipped")
    return events


def _key(e: Dict) -> Tuple[str, str]:
    return e["kind"], e.get("cve") or e["id"]


def _same(a: Optional[Dict], b: Dict) -> bool:
    """Same event apart from its run."""
    return a is not None and {**a, "date": "", "run_id": ""} == {**b, "date": "", "run_id": ""}


def add_events(events: List[Dict], new: List[Dict], now: datetime) -> List[Dict]:
    """``events`` pruned, plus those in ``new`` that are not repeats, within the cap.

    A repeat is the same as the last stored event of its kind for that CVE (a run whose
    state was not saved finds it again), or comes from a run that already stored one.
    """
    cutoff = now - timedelta(days=HISTORY_DAYS)
    out = [e for e in events if _parse_ts(e["date"]) >= cutoff]
    last = {_key(e): e for e in out}
    by_run = {(e["run_id"], _key(e)) for e in out if e["run_id"] not in ("", "local")}
    for e in filter(None, map(_clean, new)):
        listed = find_breach(out, e) if e["kind"] == "breach_listed" else None
        if listed:
            also = {*listed.get("also", []), *e.get("also", [])}
            if e["source"] == "news":
                also.add(e["id"])
            also = sorted(also - {listed["id"]})[:MAX_ALSO]
            if also:
                listed["also"] = also
            continue
        if _same(last.get(_key(e)), e) or (e["run_id"], _key(e)) in by_run:
            continue
        last[_key(e)] = e
        out.append(e)
    if len(out) > HISTORY_CAP:
        logger.warning(f"[history] {len(out) - HISTORY_CAP} oldest event(s) dropped: over {HISTORY_CAP} lines")
    return out[-HISTORY_CAP:]


def straight_to_kev(state: Optional[Dict], new_state: Dict, kev_lookup: Optional[Dict[str, Dict]],
                    now: Optional[datetime] = None) -> List[Dict]:
    """``entered_kev`` events for CVEs this run lists for the first time and CISA added in
    the last days. ``diff_state`` reports only CVEs that were already watched, so without
    these the history would miss most KEV additions. None on a baseline run."""
    if state is None or not kev_lookup:
        return []
    since = ((now or datetime.now(timezone.utc)) - timedelta(days=NEW_KEV_DAYS)).date().isoformat()
    return [{"kind": "entered_kev", "cve": cve, "kev_date_added": k.get("date_added"),
             "kev_due_date": k.get("due_date"), "kev_ransomware": bool(k.get("ransomware"))}
            for cve, k in ((c, kev_lookup.get(c)) for c in sorted(set(new_state["cves"]) - set(state.get("cves", {}))))
            if k and _day(k.get("date_added")) >= since]


def record_history(changes: List[Dict], breaches: List[Dict], run_id: str, docs_dir,
                   path: Optional[str] = None, now: Optional[datetime] = None) -> List[Dict]:
    """Add this run's events, save the file and ``history.json``; returns all events."""
    now = now or datetime.now(timezone.utc)
    new = list(changes) + [breach_event(b) for b in breaches]
    new = [{**e, "date": utc_stamp(now), "run_id": run_id} for e in new]
    events = add_events(load_history(path), new, now)
    p = Path(history_path(path))
    _atomic_write(p, "".join(json.dumps(e, sort_keys=True) + "\n" for e in events))
    docs = Path(docs_dir)
    docs.mkdir(parents=True, exist_ok=True)
    _write_json(docs / "history.json", {"generated_at": utc_stamp(now), "days": HISTORY_DAYS,
                                        "events": events[::-1]})
    logger.info(f"[history] {len(events)} event(s) kept -> {p}")
    return events
