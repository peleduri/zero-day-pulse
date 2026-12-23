"""Run-to-run state and the "what changed" diff (design §5).

``state/last_run.json`` is a rolling 14-day watchlist of every CVE seen recently,
tracked individually::

    {stack_terms_hash, generated_at, run_id, covered_until,
     cves: {CVE: {first_seen, last_seen, in_kev, epss, stack_match, stack_terms_hash,
                  sources, kev_ransomware}}}

Each run re-checks the whole watchlist against the fresh KEV catalog and EPSS
scores and emits only changes:

* ``entered_kev``   — a watched CVE stored ``in_kev=false`` is now in KEV.
* ``epss_crossed``  — a watched CVE's EPSS went from below 0.1 (or 0.5) to at or
                      above it; the highest threshold crossed is reported.
* ``ransomware_flag`` — the KEV "known ransomware use" flag of a watched CVE changed.
* ``new_stack_hit`` — a CVE's stack match went from empty to non-empty under the
                      same ``my_stack`` terms; a first-seen CVE that matches emits.

Fetch failures (``kev_lookup``/``epss`` is ``None``) keep the stored values and
emit nothing for that source. ``covered_until`` is the time up to which feeds have
been read without a gap (see :func:`auto_lookback_hours`). No state file means the whole run is a baseline.
Nothing here is fatal: a corrupt state file is logged and treated as missing.
"""
import hashlib
import json
import logging
import math
import os
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

from pulse.cve import norm_cve
from pulse.limits import MAX_NEW_CVES_PER_SOURCE, fair_keep
from pulse.urls import safe_url

logger = logging.getLogger(__name__)

DEFAULT_STATE_PATH = "state/last_run.json"
STATE_PATH_ENV = "PULSE_STATE_PATH"
WATCH_DAYS = 14
WATCH_CAP = 1000
EPSS_THRESHOLDS = (0.1, 0.5)
# Automatic lookback: time since ``covered_until`` + margin, clamped to floor..cap.
LOOKBACK_FLOOR_HOURS = 24
LOOKBACK_CAP_HOURS = 168
LOOKBACK_MARGIN_HOURS = 6     # late-published and backdated entries
KIND_ORDER = {"entered_kev": 0, "epss_crossed": 1, "new_stack_hit": 2, "ransomware_flag": 3}


def state_path(path: Optional[str] = None) -> str:
    """Explicit path, else ``$PULSE_STATE_PATH``, else ``state/last_run.json``."""
    return path or os.environ.get(STATE_PATH_ENV) or DEFAULT_STATE_PATH


def current_run_id() -> str:
    """GitHub Actions run id (``$GITHUB_RUN_ID``), or "local" outside Actions."""
    return os.environ.get("GITHUB_RUN_ID") or "local"


def stack_terms_hash(terms: Optional[Iterable[str]]) -> str:
    """Order-, case- and duplicate-insensitive hash of the ``my_stack`` terms."""
    norm = sorted({str(t).strip().lower() for t in (terms or []) if str(t).strip()})
    return hashlib.sha256(json.dumps(norm).encode("utf-8")).hexdigest()


# ── load / save ───────────────────────────────────────────────────────────────

def _num(v) -> Optional[float]:
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return float(v)


def _clean_entry(raw: Dict) -> Dict:
    sm = raw.get("stack_match")
    in_kev = raw.get("in_kev")
    src = raw.get("sources")     # absent in older state files
    ransomware = raw.get("kev_ransomware")     # absent in older state files
    return {
        "first_seen":       str(raw.get("first_seen") or ""),
        "last_seen":        str(raw.get("last_seen") or raw.get("first_seen") or ""),
        "in_kev":           in_kev if isinstance(in_kev, bool) else None,
        "kev_ransomware":   ransomware if isinstance(ransomware, bool) else None,
        "epss":             _num(raw.get("epss")),
        "stack_match":      [str(t) for t in sm] if isinstance(sm, list) else [],
        "stack_terms_hash": raw.get("stack_terms_hash") if isinstance(raw.get("stack_terms_hash"), str) else None,
        "sources":          sorted({str(s) for s in src}) if isinstance(src, list) else [],
    }


def load_state(path: Optional[str] = None) -> Optional[Dict]:
    """Load the state file. ``None`` (baseline run) if missing or corrupt — never raises."""
    p = Path(state_path(path))
    if not p.exists():
        logger.info(f"[state] no state file at {p} — this run is a baseline")
        return None
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("cves"), dict):
            raise ValueError("expected an object with a 'cves' object")
    except Exception as e:
        logger.warning(f"[state] corrupt state file {p} ({e}) — treating this run as a baseline")
        return None
    cves = {}
    for cve, raw in data["cves"].items():
        cve = norm_cve(cve)
        if cve and isinstance(raw, dict):
            cves[cve] = _clean_entry(raw)
    if len(cves) < len(data["cves"]):
        logger.warning(f"[state] dropped {len(data['cves']) - len(cves)} invalid watchlist entr(ies)")
    return {
        "stack_terms_hash": data.get("stack_terms_hash") if isinstance(data.get("stack_terms_hash"), str) else None,
        "generated_at":     data.get("generated_at"),
        "run_id":           data.get("run_id"),
        "covered_until":    data.get("covered_until"),
        "cves":             cves,
    }


def save_state(state: Dict, path: Optional[str] = None) -> str:
    """Write the state atomically (temp file + rename). Returns the path written."""
    p = Path(state_path(path))
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, p)
    logger.info(f"[state] saved {len(state.get('cves', {}))} watched CVEs → {p}")
    return str(p)


# ── lookback ──────────────────────────────────────────────────────────────────

def covered_until(state: Optional[Dict], now: datetime) -> Optional[datetime]:
    """How far feeds were read without a gap, or ``None`` if unknown. A missing,
    corrupt or future value falls back to ``generated_at`` (older state files)."""
    for key in ("covered_until", "generated_at"):
        dt = _parse_ts((state or {}).get(key))
        if dt is not None and dt <= now:
            return dt
    return None


def auto_lookback_hours(state: Optional[Dict], now: datetime) -> int:
    """Hours to look back so nothing since the last covering run is skipped."""
    since = covered_until(state, now)
    if since is None:
        return LOOKBACK_FLOOR_HOURS
    hours = math.ceil((now - since) / timedelta(hours=1)) + LOOKBACK_MARGIN_HOURS
    if hours > LOOKBACK_CAP_HOURS:
        logger.warning(f"[state] last covered {since.isoformat()}: older than the "
                       f"{LOOKBACK_CAP_HOURS}h cap, some entries were never read")
    return max(LOOKBACK_FLOOR_HOURS, min(LOOKBACK_CAP_HOURS, hours))


def advance_coverage(state: Optional[Dict], started: datetime, finished: datetime,
                     lookback_hours: float, entries: List[Dict]) -> Optional[str]:
    """The ``covered_until`` to store after collecting ``entries``.

    Moves to ``started`` only when the window reaches back to the previous value,
    so a short manual run cannot hide a gap. A window at the cap also moves it:
    no automatic run could reach further. Entries built from the KEV catalog alone
    mean every feed failed, so they do not count.

    Limit: coverage is tracked per run, not per feed. A single feed that fails
    while others work is not retried with a longer window; the floor and margin
    mean the next runs still cover the usual one or two failures.
    """
    prev = covered_until(state, started)
    if not any(not e.get("is_kev") for e in entries):
        reached = False
    else:
        reached = (prev is None or lookback_hours >= LOOKBACK_CAP_HOURS
                   or finished - timedelta(hours=lookback_hours) <= prev)
    if reached:
        return started.isoformat()
    logger.warning("[state] this run does not close the gap since the last covering run; "
                   "covered_until not advanced")
    return prev.isoformat() if prev else None


def watched_cves(state: Optional[Dict]) -> List[str]:
    return sorted((state or {}).get("cves", {}))


# ── diff ──────────────────────────────────────────────────────────────────────

def _current_by_cve(findings: List[Dict]) -> Dict[str, Dict]:
    """Per-CVE view of this run: first (highest-sorted) citing finding + union of stack matches
    and of the names of the sources citing that CVE."""
    out: Dict[str, Dict] = {}
    for f in findings:
        sm = f.get("stack_match") if isinstance(f.get("stack_match"), list) else []
        for cve in f.get("cve_ids") or []:
            cve = norm_cve(cve)
            if not cve:
                continue
            cur = out.setdefault(cve, {"finding": f, "stack_match": [], "sources": set()})
            cur["sources"].update(s["source"] for s in f.get("sources") or [] if cve in s["cve_ids"])
            if not f.get("sources"):
                cur["sources"].add(str(f.get("source") or ""))
            for t in sm:
                if t not in cur["stack_match"]:
                    cur["stack_match"].append(str(t))
    return out


def _context(cur: Optional[Dict]) -> Dict:
    f = (cur or {}).get("finding") or {}
    return {"title": f.get("title") or None, "link": safe_url(f.get("link")) or None}


def _crossed(old: Optional[float], new: Optional[float]) -> Optional[float]:
    if old is None or new is None:
        return None
    hit = [t for t in EPSS_THRESHOLDS if old < t <= new]
    return max(hit) if hit else None


def _parse_ts(s: str) -> Optional[datetime]:
    try:
        dt = datetime.fromisoformat(s)
    except (TypeError, ValueError):
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def _admit_new(current: Dict[str, Dict], stored: Dict[str, Dict]) -> Dict[str, Dict]:
    """``current`` without the new CVEs of a source that already added
    ``MAX_NEW_CVES_PER_SOURCE`` this run. A CVE also cited by a source with room
    left is kept. Findings are untouched; the CVE is only not watched."""
    added: Counter = Counter()
    out = {}
    for cve, cur in current.items():
        if cve not in stored:
            room = [s for s in cur["sources"] if added[s] < MAX_NEW_CVES_PER_SOURCE]
            if not room:
                continue
            for s in room:
                added[s] += 1
        out[cve] = cur
    if len(out) < len(current):
        logger.warning(f"[state] {len(current) - len(out)} new CVE(s) not watched: their source "
                       f"already added {MAX_NEW_CVES_PER_SOURCE} this run")
    return out


def prune(cves: Dict[str, Dict], now: datetime,
          days: int = WATCH_DAYS, cap: int = WATCH_CAP) -> Dict[str, Dict]:
    """Drop CVEs not seen for ``days`` (or with unreadable dates), then keep
    ``cap``, shared fairly between sources (each source's oldest ``first_seen``
    pruned first). CVEs stored before sources were recorded count as one source."""
    cutoff = now - timedelta(days=days)
    kept = {}
    for cve, e in cves.items():
        seen = _parse_ts(e.get("last_seen") or e.get("first_seen") or "")
        if seen is not None and seen >= cutoff:
            kept[cve] = e
    if len(kept) > cap:
        keep = fair_keep(kept, cap, lambda c: kept[c].get("sources") or [],
                         lambda c: (_parse_ts(kept[c]["first_seen"]) or cutoff, c))
        kept = {c: e for c, e in kept.items() if c in keep}
    return kept


def diff_state(state: Optional[Dict], findings: List[Dict], kev_lookup: Optional[Dict],
               epss: Optional[Dict], stack_terms: Optional[List[str]],
               now: Optional[datetime] = None,
               run_id: Optional[str] = None,
               covered: Optional[str] = None) -> Tuple[Dict, List[Dict]]:
    """Compare this run against ``state``. Returns ``(new_state, changes)``.

    ``kev_lookup`` / ``epss`` of ``None`` mean that fetch failed: stored values
    are kept and no change of that kind is emitted. ``covered`` is stored as
    ``covered_until`` (see :func:`advance_coverage`).
    """
    now = now or datetime.now(timezone.utc)
    now_s = now.isoformat()
    cur_hash = stack_terms_hash(stack_terms)
    baseline = state is None
    stored: Dict[str, Dict] = (state or {}).get("cves", {})
    # A my_stack edit re-baselines every stack match this run (no new_stack_hit at all).
    stack_alerts = bool(stack_terms) and not baseline and (state or {}).get("stack_terms_hash") == cur_hash
    current = _admit_new(_current_by_cve(findings), stored)

    new_cves: Dict[str, Dict] = {}
    changes: List[Dict] = []
    for cve in sorted(set(stored) | set(current)):
        old = stored.get(cve)
        cur = current.get(cve)
        watched = old is not None and not baseline

        # ── KEV ──
        if kev_lookup is None:
            in_kev = old["in_kev"] if old else None
        else:
            in_kev = cve in kev_lookup
            if watched and old["in_kev"] is False and in_kev:
                k = kev_lookup[cve]
                changes.append({"kind": "entered_kev", "cve": cve, **_context(cur),
                                "kev_date_added": k.get("date_added") or None,
                                "kev_due_date": k.get("due_date") or None,
                                "kev_ransomware": bool(k.get("ransomware"))})

        # ── KEV ransomware flag ── (None = not in KEV, or not known yet: no alert)
        ransomware = old_ransomware = old.get("kev_ransomware") if old else None
        if kev_lookup is not None:
            ransomware = bool(kev_lookup[cve].get("ransomware")) if in_kev else None
            if watched and None not in (old_ransomware, ransomware) and ransomware != old_ransomware:
                changes.append({"kind": "ransomware_flag", "cve": cve, **_context(cur),
                                "kev_ransomware": ransomware})

        # ── EPSS ── (FIRST having no score for a CVE keeps the stored value)
        old_epss = old["epss"] if old else None
        if epss is None or cve not in epss:
            new_epss = old_epss
        else:
            new_epss = _num(epss[cve].get("epss"))
            t = _crossed(old_epss, new_epss) if watched else None
            if t is not None:
                changes.append({"kind": "epss_crossed", "cve": cve, **_context(cur),
                                "threshold": t, "old_epss": old_epss, "new_epss": new_epss})

        # ── stack ── (absent CVEs keep their stored match and hash)
        if cur is None:
            sm, sm_hash = old["stack_match"], old["stack_terms_hash"]
        else:
            sm, sm_hash = cur["stack_match"], cur_hash
            if stack_alerts and sm:
                first_seen = old is None
                gained = old is not None and not old["stack_match"] and old["stack_terms_hash"] == cur_hash
                if first_seen or gained:
                    changes.append({"kind": "new_stack_hit", "cve": cve, **_context(cur),
                                    "stack_match": list(sm)})

        new_cves[cve] = {
            "first_seen":       old["first_seen"] if old and old["first_seen"] else now_s,
            "last_seen":        now_s if cur is not None else (old["last_seen"] if old else now_s),
            "in_kev":           in_kev,
            "kev_ransomware":   ransomware,
            "epss":             new_epss,
            "stack_match":      list(sm),
            "stack_terms_hash": sm_hash,
            "sources":          sorted(set(old.get("sources") or [] if old else []) | (cur["sources"] if cur else set())),
        }

    changes.sort(key=lambda c: (KIND_ORDER[c["kind"]], c["cve"]))
    new_state = {
        "stack_terms_hash": cur_hash,
        "generated_at":     now_s,
        "run_id":           run_id or current_run_id(),
        "covered_until":    covered,
        "cves":             prune(new_cves, now),
    }
    if baseline:
        logger.info(f"[state] baseline run: {len(new_state['cves'])} CVEs watched, no changes emitted")
    else:
        logger.info(f"[state] {len(changes)} change(s); watching {len(new_state['cves'])} CVEs")
    return new_state, changes
