""""Beat KEV" lead-time scoreboard (design/beat-kev-scoreboard.md).

Measures one claim: how often, and by how many days, Zero Day Pulse sees a CVE
being exploited before CISA adds it to the KEV catalog.

Two state files, both committed by the workflow:

* ``state/first_signal.json`` -- CVE -> ``{observed_at, published, source, link}``,
  written only the FIRST time a CVE gets a signal (see :func:`is_signal_entry`).
  Kept for 180 days, capped at 5000 entries, oldest ``observed_at`` pruned first.
  The cap is shared fairly between sources, so a flood evicts its own signals.
  A signal pruned before its CVE reaches KEV is gone: that CVE's row counts as
  **missed** (KEV usually lists within weeks, so this is rare by design).
* ``state/kev_scoreboard.jsonl`` -- line 1 is a ``{"go_live": "YYYY-MM-DD"}``
  header (no ``cve`` key); every other line is one write-once row per KEV
  addition with ``dateAdded >= go_live``::

      {cve, kev_date_added, vendor, product, cve_year, observed_at, source,
       link, lead_days, bucket}

      + ``{rule_version: 2, same_run, cve_published}`` on rows written since rule 2

* ``state/kev_annotations.json`` -- facts learned later about any row, so rows are
  never rewritten: CVE -> ``{cve_published, tries}``.

Main buckets (``bucket``): ``earlier`` (lead_days >= 1), ``same_day_or_late`` (a signal
exists, lead_days <= 0) and ``missed`` (no signal). A zero-day reported before a CVE ID
exists can never be matched, so it counts as missed. The design's
go/no-go check uses these numbers, so their definitions do not change.

Fair buckets (rule 2, worked out from the row and its annotation, see
:func:`fair_bucket`) split the last two further: ``not_beatable`` (the CVE was
published on or after the KEV date) and ``same_run`` (the first signal arrived in
the very run that first saw the KEV entry). Hand corrections apply to both counts.

Rows are never edited in place. Mistakes found by hand go in
``config/scoreboard_corrections.yaml`` with a reason and are applied when the
numbers are computed, so the original row and the correction are both public.

Guessed ids: rows are write-once, so a feed naming thousands of made-up CVE ids
could turn a lucky guess into a fake lead. New signals are therefore limited per
source, per run and per 30 days. This does not stop a guess, it makes a hit
unlikely. The cost: a source above the limit gives no new signals until older
ones leave the 30-day window; other sources still can. Signals are not checked
against the CVE record, because real leads often come before it is published.

Nothing here may crash the pipeline: every public entry point logs and returns.
"""
import json
import logging
import os
import re
import statistics
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

import yaml

from pulse.claims import claims_exploitation
from pulse.cve import norm_cve
from pulse.cve_record import CveRecords, Unavailable
from pulse.limits import MAX_NEW_SIGNALS_PER_SOURCE, MAX_SIGNALS_PER_SOURCE_30D, fair_keep
from pulse.urls import safe_url

logger = logging.getLogger(__name__)

DEFAULT_SIGNALS_PATH = "state/first_signal.json"
SIGNALS_PATH_ENV = "PULSE_SIGNALS_PATH"
DEFAULT_SCOREBOARD_PATH = "state/kev_scoreboard.jsonl"
SCOREBOARD_PATH_ENV = "PULSE_SCOREBOARD_PATH"

CORRECTIONS_PATH = Path(__file__).parent.parent / "config" / "scoreboard_corrections.yaml"

SIGNAL_DAYS = 180
SIGNAL_CAP = 5000
MAX_STORED_LINK = 500     # characters in the JSON file
MAX_NEW_ROWS = 1000       # per run; the rest follow in the next runs
MAX_SIGNAL_CVES = 2       # a round-up citing more CVEs gives no signal at all
WARMUP_DAYS = 14
WINDOWS = (30, 90)
MIN_COUNTED = 10          # below this, a window shows "collecting data since"
TOP_LEADS = 5
TOP_LEADS_WINDOW = 90

BUCKETS = ("earlier", "same_day_or_late", "missed")

RULE_VERSION = 2
FAIR_BUCKETS = ("earlier", "not_beatable", "same_run", "same_day_or_late", "missed")
FAIR_DEFINITIONS = {
    "earlier":          "signal at least 1 day before the KEV date (same as the main count)",
    "not_beatable":     "no earlier signal, and the CVE was published on or after the KEV date",
    "same_run":         "first signal arrived in the run that first saw the KEV entry (new rows only)",
    "same_day_or_late": "signal on or after the KEV date",
    "missed":           "no signal",
    "beatable":         "counted minus not_beatable; fair percentages use this",
    "unknown_date":     "CVE publication date not known yet, so the row may still turn out not beatable",
}
ANNOTATIONS_NAME = "kev_annotations.json"     # next to the scoreboard file
CVE_LOOKUPS_PER_RUN = 20        # this module's share of cve_record.LOOKUPS_PER_RUN
CVE_LOOKUP_MAX_TRIES = 10       # then the date stays unknown

# Edge population: KEV ``vendorProject`` is matched case-insensitively, ignoring
# spaces and punctuation, as a PREFIX of these names -- so "Juniper Networks",
# "Citrix Systems", "Palo Alto Networks", "Check Point" / "CheckPoint",
# "F5 Networks", "SonicWall", "Fortinet, Inc." all count.
EDGE_VENDORS = ("Fortinet", "Ivanti", "Cisco", "Palo Alto Networks", "Citrix",
                "SonicWall", "Check Point", "F5", "Juniper")
# Prefixes actually compared (normalized); "Palo Alto" alone is enough.
_EDGE_PREFIXES = ("fortinet", "ivanti", "cisco", "paloalto", "citrix",
                  "sonicwall", "checkpoint", "f5", "juniper")

CAVEAT = "Zero-days reported before a CVE ID exists can't be matched and count as missed."


def _utcnow() -> datetime:
    """The run time (``observed_at``); a function so tests can move the clock."""
    return datetime.now(timezone.utc)


# ── paths ─────────────────────────────────────────────────────────────────────

def signals_path(path: Optional[str] = None) -> str:
    """Explicit path, else ``$PULSE_SIGNALS_PATH``, else ``state/first_signal.json``."""
    return path or os.environ.get(SIGNALS_PATH_ENV) or DEFAULT_SIGNALS_PATH


def scoreboard_path(path: Optional[str] = None) -> str:
    """Explicit path, else ``$PULSE_SCOREBOARD_PATH``, else ``state/kev_scoreboard.jsonl``."""
    return path or os.environ.get(SCOREBOARD_PATH_ENV) or DEFAULT_SCOREBOARD_PATH


# ── small helpers ─────────────────────────────────────────────────────────────

def _parse_ts(s) -> Optional[datetime]:
    if not isinstance(s, str) or not s:
        return None
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def _parse_day(s) -> Optional[date]:
    """KEV ``dateAdded`` / header dates: ``YYYY-MM-DD`` (anything after is ignored)."""
    if not isinstance(s, str):
        return None
    try:
        return date.fromisoformat(s.strip()[:10])
    except ValueError:
        return None


def _atomic_write(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")   # state/*.tmp is gitignored
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, p)


def is_edge_vendor(vendor) -> bool:
    """True if a KEV ``vendorProject`` belongs to the Edge population."""
    norm = re.sub(r"[^a-z0-9]", "", str(vendor or "").lower())
    return bool(norm) and norm.startswith(_EDGE_PREFIXES)


def _stored_name(value) -> str:
    """A catalog name for a write-once row: at most 200 characters in the JSON file."""
    text = str(value or "")[:200]
    while len(json.dumps(text)) > 202:
        text = text[:-1]
    return text


def _stored_link(url) -> Optional[str]:
    """A link for the state files. 5000 signals with very long ones would be too big to publish."""
    url = safe_url(url)
    return url if url and len(json.dumps(url)) <= MAX_STORED_LINK else None


# ── signals ───────────────────────────────────────────────────────────────────

def is_signal_entry(entry: Dict) -> bool:
    """Entry-level part of the signal test (design decision 1).

    Uses ONLY :func:`claims_exploitation` on the entry's own title + summary and
    the CVE count. Not the zero-day keywords: those include topics ("prompt
    injection", "unpatched") that don't say anyone is being attacked. Never ``in_kev`` / ``is_zero_day`` (``is_zero_day`` is true
    for any KEV CVE, which would make KEV its own early warning). KEV-feed
    entries (``is_kev``) never qualify.
    """
    if entry.get("is_kev"):
        return False
    cves = [c for c in (norm_cve(x) for x in entry.get("cve_ids") or []) if c]
    if not cves or len(set(cves)) > MAX_SIGNAL_CVES:
        return False
    return claims_exploitation(entry.get("title", ""), entry.get("summary", ""))


def collect_signals(entries: Iterable[Dict], kev_lookup: Optional[Dict]) -> Tuple[Dict[str, List[Dict]], int]:
    """Qualifying signals in this run's entries: ``({cve: [entry, ...]}, capped_count)``.

    Run on EVERY collected entry (after ``attach_cve_ids``/``annotate_kev``,
    before ``filter_zero_days`` dedup). Per CVE there is one entry
    per source, earliest ``published`` first (missing dates last). A CVE already in this run's KEV
    lookup gets no signal; with ``kev_lookup=None`` (catalog failed) signals are
    recorded anyway -- such a CVE can only land in same_day_or_late later.
    ``capped_count`` = entries claiming exploitation dropped for citing > 2 CVEs.
    """
    best: Dict[str, Dict[str, Tuple[Tuple, Dict]]] = {}
    capped = 0
    for i, e in enumerate(entries):
        if not is_signal_entry(e):
            if (not e.get("is_kev") and len(e.get("cve_ids") or []) > MAX_SIGNAL_CVES
                    and claims_exploitation(e.get("title", ""), e.get("summary", ""))):
                capped += 1
            continue
        pub = _parse_ts(e.get("published"))
        key = (pub is None, pub or datetime.max.replace(tzinfo=timezone.utc), i)
        for cve in {c for c in (norm_cve(x) for x in e.get("cve_ids") or []) if c}:
            if kev_lookup is not None and cve in kev_lookup:
                continue
            by_source = best.setdefault(cve, {})
            src = str(e.get("source") or "")
            if src not in by_source or key < by_source[src][0]:
                by_source[src] = (key, e)
    return {c: [e for _, e in sorted(v.values(), key=lambda x: x[0])] for c, v in best.items()}, capped


def load_signals(path: Optional[str] = None) -> Dict[str, Dict]:
    """``first_signal.json`` as a dict; missing or corrupt -> ``{}`` (warning, never raises)."""
    p = Path(signals_path(path))
    if not p.exists():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("expected a JSON object")
    except Exception as e:
        logger.warning(f"[scoreboard] corrupt signal file {p} ({e}) -- treating it as empty")
        return {}
    out = {}
    for cve, raw in data.items():
        cve = norm_cve(cve)
        if cve and isinstance(raw, dict) and _parse_ts(raw.get("observed_at")):
            out[cve] = {
                "observed_at": str(raw["observed_at"]),
                "published":   raw.get("published") if isinstance(raw.get("published"), str) else None,
                "source":      str(raw.get("source") or ""),
                "link":        _stored_link(raw.get("link")),
            }
    return out


def prune_signals(signals: Dict[str, Dict], now: datetime,
                  days: int = SIGNAL_DAYS, cap: int = SIGNAL_CAP) -> Dict[str, Dict]:
    """Drop signals older than ``days``, then keep ``cap``, shared fairly between
    sources (each source's oldest ``observed_at`` pruned first).
    A pruned signal whose CVE later reaches KEV makes that row ``missed``."""
    cutoff = now - timedelta(days=days)
    kept = {c: s for c, s in signals.items()
            if (_parse_ts(s.get("observed_at")) or cutoff - timedelta(1)) >= cutoff}
    if len(kept) > cap:
        keep = fair_keep(kept, cap, lambda c: [kept[c].get("source") or ""],
                         lambda c: (_parse_ts(kept[c]["observed_at"]), c))
        kept = {c: s for c, s in kept.items() if c in keep}
    return kept


def update_signals(signals: Dict[str, Dict], new: Dict[str, List[Dict]],
                   now: datetime) -> Tuple[Dict[str, Dict], int]:
    """Add first-time signals (existing CVEs are never overwritten), then prune.
    A signal is credited to the earliest source still within its limits; with none
    it is not recorded. Returns ``(signals, added_count)``."""
    out = dict(signals)
    added = refused = 0
    month = now - timedelta(days=30)
    recent = Counter(s.get("source") or "" for s in signals.values()
                     if (_parse_ts(s.get("observed_at")) or month) > month)
    this_run: Counter = Counter()
    for cve, candidates in sorted(new.items()):
        if cve in out:
            continue
        e = next((c for c in candidates
                  if this_run[str(c.get("source") or "")] < MAX_NEW_SIGNALS_PER_SOURCE
                  and recent[str(c.get("source") or "")] < MAX_SIGNALS_PER_SOURCE_30D), None)
        if e is None:
            refused += 1
            continue
        this_run[str(e.get("source") or "")] += 1
        recent[str(e.get("source") or "")] += 1
        pub = _parse_ts(e.get("published"))
        out[cve] = {
            "observed_at": now.isoformat(),
            "published":   pub.isoformat() if pub else None,
            "source":      str(e.get("source") or ""),
            "link":        _stored_link(e.get("link")),
        }
        added += 1
    if refused:
        logger.warning(f"[scoreboard] {refused} signal(s) not recorded: source over its limit")
    return prune_signals(out, now), added


def save_signals(signals: Dict[str, Dict], path: Optional[str] = None) -> str:
    p = Path(signals_path(path))
    _atomic_write(p, json.dumps(signals, indent=2, sort_keys=True) + "\n")
    return str(p)


# ── corrections ───────────────────────────────────────────────────────────────

def load_corrections(path=None) -> Dict[str, Dict]:
    """CVE -> correction from ``config/scoreboard_corrections.yaml``.

    ``action: void`` drops the signal with exactly this ``link`` (a later, real
    signal still counts). ``action: credit`` supplies a signal the old rules
    missed. Entries without a reason, link or valid time are ignored with a warning.
    """
    p = Path(path or CORRECTIONS_PATH)
    if not p.exists():
        return {}
    try:
        items = (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("corrections") or []
    except Exception as e:
        logger.warning(f"[scoreboard] unreadable corrections file {p} ({e}) -- none applied")
        return {}
    out: Dict[str, Dict] = {}
    for c in items if isinstance(items, list) else []:
        cve = norm_cve(c.get("cve")) if isinstance(c, dict) else None
        ok = (cve and cve not in out and c.get("reason") and safe_url(c.get("link"))
              and (c.get("action") == "void"
                   or (c.get("action") == "credit" and _parse_ts(c.get("observed_at")))))
        if not ok:
            logger.warning(f"[scoreboard] correction ignored (incomplete or duplicate): {c!r}")
            continue
        out[cve] = c
    return out


def void_signals(signals: Dict[str, Dict], corrections: Dict[str, Dict]) -> Dict[str, Dict]:
    """Signals without the ones voided by hand."""
    return {c: s for c, s in signals.items()
            if not (corrections.get(c, {}).get("action") == "void"
                    and s.get("link") == corrections[c]["link"])}


def corrected_rows(rows: List[Dict], corrections: Dict[str, Dict]) -> List[Dict]:
    """Copies of ``rows`` with corrections applied; a changed row gets ``correction``."""
    out = []
    for r in rows:
        c = corrections.get(r["cve"])
        if c and c["action"] == "void" and r.get("link") == c["link"]:
            r = {**r, "observed_at": None, "source": None, "link": None, "lead_days": None,
                 "bucket": "missed", "correction": str(c["reason"])}
        elif c and c["action"] == "credit" and r["bucket"] == "missed":
            seen = _parse_ts(c["observed_at"]).astimezone(timezone.utc)
            lead = (_parse_day(r["kev_date_added"]) - seen.date()).days
            r = {**r, "observed_at": seen.isoformat(), "source": str(c.get("source") or ""),
                 "link": safe_url(c["link"]), "lead_days": lead,
                 "bucket": "earlier" if lead >= 1 else "same_day_or_late",
                 "correction": str(c["reason"])}
        out.append(r)
    return out


# ── scoreboard file ───────────────────────────────────────────────────────────

def _valid_row(r) -> bool:
    return (isinstance(r, dict) and norm_cve(r.get("cve")) is not None
            and _parse_day(r.get("kev_date_added")) is not None
            and r.get("bucket") in BUCKETS)


def load_scoreboard(path: Optional[str] = None) -> Tuple[Optional[date], List[Dict], bool]:
    """Read the JSONL scoreboard: ``(go_live, rows, needs_rewrite)``.

    * File missing -> ``(None, [], False)``: a genuine first run.
    * Unparseable/invalid lines are skipped with a warning; for a CVE on several
      lines the first wins. Either sets ``needs_rewrite``.
    * Header missing or unparseable but valid rows exist -> go-live is rebuilt
      from the earliest ``kev_date_added`` (never reset to today) and
      ``needs_rewrite`` is set. No header and no rows -> ``(None, [], True)``.
    """
    p = Path(scoreboard_path(path))
    if not p.exists():
        return None, [], False
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    go_live: Optional[date] = None
    rows: List[Dict] = []
    seen = set()
    dirty = False
    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            obj = None
        if n == 1 and isinstance(obj, dict) and "cve" not in obj and _parse_day(obj.get("go_live")):
            go_live = _parse_day(obj["go_live"])
            continue
        if not _valid_row(obj):
            logger.warning(f"[scoreboard] {p}:{n} skipped (unparseable or not a valid row)")
            dirty = True
            continue
        cve = norm_cve(obj["cve"])
        if cve in seen:
            logger.warning(f"[scoreboard] {p}:{n} duplicate row for {cve} skipped (first wins)")
            dirty = True
            continue
        seen.add(cve)
        rows.append({**obj, "cve": cve})
    if go_live is None:
        dirty = True
        if rows:
            go_live = min(_parse_day(r["kev_date_added"]) for r in rows)
            logger.warning(f"[scoreboard] {p}: go-live header missing -- rebuilt as {go_live} "
                           f"from the earliest row")
        else:
            logger.warning(f"[scoreboard] {p}: no header and no valid rows")
    return go_live, rows, dirty


def save_scoreboard(go_live: date, rows: List[Dict], path: Optional[str] = None) -> str:
    """Rewrite the whole file atomically: header on line 1, then rows in order."""
    p = Path(scoreboard_path(path))
    out = [json.dumps({"go_live": go_live.isoformat()})]
    out += [json.dumps(r, sort_keys=True) for r in rows]
    _atomic_write(p, "\n".join(out) + "\n")
    return str(p)


def build_rows(kev_records: Optional[List[Dict]], go_live: date, existing: Iterable[str],
               signals: Dict[str, Dict], same_run: Iterable[str] = ()) -> List[Dict]:
    """One new row per catalog CVE with ``dateAdded >= go_live`` that has no row yet.

    Walks the WHOLE catalog (not the lookback window) so additions missed by
    earlier runs are caught up. ``kev_records=None`` (catalog failed) -> no rows.
    ``same_run``: CVEs with a qualifying signal in this run's entries.
    """
    if kev_records is None:
        return []
    have = set(existing)
    same_run = set(same_run)
    new: List[Dict] = []
    for r in kev_records:
        if not isinstance(r, dict):
            continue
        cve = norm_cve(r.get("cveID"))
        added = _parse_day(r.get("dateAdded"))
        if not cve or added is None or added < go_live or cve in have:
            continue
        have.add(cve)
        sig = signals.get(cve)
        observed = _parse_ts(sig.get("observed_at")) if sig else None
        if observed is not None:
            lead = (added - observed.astimezone(timezone.utc).date()).days
            bucket = "earlier" if lead >= 1 else "same_day_or_late"
        else:
            lead, bucket, sig = None, "missed", None
        new.append({
            "cve":            cve,
            "kev_date_added": added.isoformat(),
            "vendor":         _stored_name(r.get("vendorProject")),
            "product":        _stored_name(r.get("product")),
            "cve_year":       int(cve.split("-")[1]),
            "observed_at":    sig["observed_at"] if sig else None,
            "source":         sig["source"] if sig else None,
            "link":           (safe_url(sig.get("link")) or None) if sig else None,
            "lead_days":      lead,
            "bucket":         bucket,
            "rule_version":   RULE_VERSION,
            "same_run":       bucket == "missed" and cve in same_run,
            "cve_published":  None,
        })
    new.sort(key=lambda x: (x["kev_date_added"], x["cve"]))
    return new[:MAX_NEW_ROWS]


# ── CVE publication dates (annotations) ───────────────────────────────────────

def annotations_path(scoreboard_file: Optional[str] = None) -> str:
    return str(Path(scoreboard_path(scoreboard_file)).with_name(ANNOTATIONS_NAME))


def load_annotations(path: str) -> Dict[str, Dict]:
    """CVE -> ``{cve_published, tries}``; missing or corrupt -> ``{}`` (it is only a cache)."""
    p = Path(path)
    if not p.exists():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("expected a JSON object")
    except Exception as e:
        logger.warning(f"[scoreboard] corrupt annotations {p} ({e}) -- looking dates up again")
        return {}
    out = {}
    for cve, raw in data.items():
        cve = norm_cve(cve)
        if cve and isinstance(raw, dict):
            day = _parse_day(raw.get("cve_published"))
            tries = raw.get("tries")
            out[cve] = {"cve_published": day.isoformat() if day else None,
                        "tries": tries if type(tries) is int and tries >= 0 else 0}
    return out


def _fetch_cve_published(cve: str, records: CveRecords) -> date:
    """UTC publication date from the CVE record. Raises on any failure, including a
    record that is reserved or has no date."""
    published = _parse_ts(records.get(cve)["cveMetadata"]["datePublished"])
    if published is None:
        raise ValueError("record has no usable datePublished")
    return published.astimezone(timezone.utc).date()


def update_annotations(rows: List[Dict], go_live: date, annotations: Dict[str, Dict],
                       records: Optional[CveRecords] = None) -> Dict[str, Dict]:
    """Look up missing publication dates, a few per run. Only rows whose fair bucket
    could change are looked up: counted, and not already ``earlier``. Least-tried
    first, then newest. A failure just leaves the date unknown."""
    records = records or CveRecords()
    out = dict(annotations)
    todo = []
    for r in rows:
        a = out.get(r["cve"]) or {}
        if (r["bucket"] != "earlier" and exclusion(r, go_live) is None and not r.get("cve_published")
                and not a.get("cve_published") and a.get("tries", 0) < CVE_LOOKUP_MAX_TRIES):
            todo.append(r)
    todo.sort(key=lambda r: r["kev_date_added"], reverse=True)
    todo.sort(key=lambda r: (out.get(r["cve"]) or {}).get("tries", 0))
    found = 0
    for r in todo[:CVE_LOOKUPS_PER_RUN]:
        cve = r["cve"]
        try:
            day = _fetch_cve_published(cve, records)
        except Unavailable as e:
            logger.info(f"[scoreboard] {e}")
            break
        except Exception as e:
            logger.warning(f"[scoreboard] no publication date for {cve}: {e}")
            out[cve] = {"cve_published": None, "tries": (out.get(cve) or {}).get("tries", 0) + 1}
            continue
        found += 1
        out[cve] = {"cve_published": day.isoformat(), "tries": 0}
    if todo:
        logger.info(f"[scoreboard] CVE publication dates: {found} found, {len(todo) - found} still unknown")
    return out


# ── numbers ───────────────────────────────────────────────────────────────────

def exclusion(row: Dict, go_live: date) -> Optional[str]:
    """``"warm_up"`` (first 14 days after go-live), ``"old_cve"`` (CVE year more
    than 1 year before the KEV ``dateAdded`` year) or ``None`` (counted)."""
    added = _parse_day(row.get("kev_date_added"))
    if added is None:
        return "warm_up"
    if added < go_live + timedelta(days=WARMUP_DAYS):
        return "warm_up"
    year = row.get("cve_year")
    if not isinstance(year, int):
        cve = norm_cve(row.get("cve"))
        year = int(cve.split("-")[1]) if cve else added.year
    if year < added.year - 1:
        return "old_cve"
    return None


def _num(v):
    return int(v) if float(v).is_integer() else round(float(v), 1)


def _population(rows: List[Dict]) -> Dict:
    leads = [r["lead_days"] for r in rows if r["bucket"] == "earlier"]
    counted = len(rows)
    return {
        "counted":          counted,
        "earlier":          len(leads),
        "earlier_pct":      round(100.0 * len(leads) / counted, 1) if counted else None,
        "median_lead":      _num(statistics.median(leads)) if leads else None,
        "max_lead":         max(leads) if leads else None,
        "same_day_or_late": sum(1 for r in rows if r["bucket"] == "same_day_or_late"),
        "missed":           sum(1 for r in rows if r["bucket"] == "missed"),
        "collecting":       counted < MIN_COUNTED,
    }


def cve_published(row: Dict, annotations: Dict[str, Dict]) -> Optional[date]:
    return _parse_day(row.get("cve_published")
                      or (annotations.get(row.get("cve")) or {}).get("cve_published"))


def fair_bucket(row: Dict, annotations: Dict[str, Dict]) -> str:
    """The rule 2 bucket of any row, old or new. A real lead always stays
    ``earlier``; an unknown publication date never makes a row ``not_beatable``."""
    if row["bucket"] == "earlier":
        return "earlier"
    published, added = cve_published(row, annotations), _parse_day(row.get("kev_date_added"))
    if published and added and published >= added:
        return "not_beatable"
    if row["bucket"] == "missed" and row.get("same_run") is True:
        return "same_run"
    return row["bucket"]


def _fair_population(rows: List[Dict], annotations: Dict[str, Dict]) -> Dict:
    buckets = Counter(fair_bucket(r, annotations) for r in rows)
    beatable = len(rows) - buckets["not_beatable"]
    return {
        "counted":      len(rows),
        "beatable":     beatable,
        **{b: buckets[b] for b in FAIR_BUCKETS},
        "earlier_pct":  round(100.0 * buckets["earlier"] / beatable, 1) if beatable else None,
        "unknown_date": sum(1 for r in rows if r["bucket"] != "earlier" and not cve_published(r, annotations)),
        "collecting":   beatable < MIN_COUNTED,
    }


def _in_window(row: Dict, today: date, days: int) -> bool:
    d = _parse_day(row.get("kev_date_added"))
    return d is not None and today - timedelta(days=days) < d <= today


def compute_scoreboard(rows: List[Dict], go_live: date, today: date,
                       annotations: Optional[Dict[str, Dict]] = None) -> Dict:
    """The panel / ``scoreboard.json`` numbers for windows of 30 and 90 days. ``all``
    and ``edge`` are the main count; ``fair`` holds the same rows in the fair buckets."""
    annotations = annotations or {}
    windows = {}
    for days in WINDOWS:
        in_win = [r for r in rows if _in_window(r, today, days)]
        reasons = [exclusion(r, go_live) for r in in_win]
        counted = [r for r, why in zip(in_win, reasons) if why is None]
        windows[str(days)] = {
            "all":      _population(counted),
            "edge":     _population([r for r in counted if is_edge_vendor(r.get("vendor"))]),
            "fair": {
                "all":  _fair_population(counted, annotations),
                "edge": _fair_population([r for r in counted if is_edge_vendor(r.get("vendor"))], annotations),
            },
            "excluded": {"warm_up": reasons.count("warm_up"), "old_cve": reasons.count("old_cve")},
        }
    earlier = [r for r in rows if r["bucket"] == "earlier" and _in_window(r, today, TOP_LEADS_WINDOW)
               and exclusion(r, go_live) is None]
    earlier.sort(key=lambda r: (-r["lead_days"], r["kev_date_added"], r["cve"]))
    return {
        "generated_at":     datetime.now(timezone.utc).isoformat(),
        "go_live":          go_live.isoformat(),
        "warmup_days":      WARMUP_DAYS,
        "min_counted":      MIN_COUNTED,
        "edge_vendors":     list(EDGE_VENDORS),
        "caveat":           CAVEAT,
        "windows":          windows,
        "top_leads_window": TOP_LEADS_WINDOW,
        "top_leads": [{k: r.get(k) for k in ("cve", "vendor", "product", "kev_date_added",
                                            "lead_days", "source", "link")}
                      for r in earlier[:TOP_LEADS]],
        "total_rows":       len(rows),
        "rows":             rows,
        "rule_version":     RULE_VERSION,
        "fair_definitions": FAIR_DEFINITIONS,
        "fair_buckets":     {r["cve"]: fair_bucket(r, annotations) for r in rows},
        "annotations":      annotations,
    }


# ── one call per run ──────────────────────────────────────────────────────────

def run_scoreboard(entries: List[Dict], kev_records: Optional[List[Dict]],
                   kev_lookup: Optional[Dict], now: Optional[datetime] = None,
                   signals_file: Optional[str] = None,
                   scoreboard_file: Optional[str] = None,
                   records: Optional[CveRecords] = None) -> Optional[Dict]:
    """Update signals, then scoreboard rows, then compute the numbers.

    Call with every collected entry after ``attach_cve_ids``/``annotate_kev``
    and before ``filter_zero_days``. Returns the scoreboard dict, or ``None``
    if it could not be computed. Never raises.
    """
    now = now or _utcnow()
    run_info = {"new_signals": 0, "new_rows": 0, "capped_entries": 0}

    signals: Dict[str, Dict] = {}
    corrections = load_corrections()
    same_run: set = set()
    try:
        found, run_info["capped_entries"] = collect_signals(entries, kev_lookup)
        signals, run_info["new_signals"] = update_signals(
            void_signals(load_signals(signals_file), corrections), found, now)
        # Signals in this run whatever KEV says: matters for rows created below.
        same_run = {c for c, es in collect_signals(entries, None)[0].items()
                    if any(void_signals({c: e}, corrections) for e in es)}
        p = save_signals(signals, signals_file)
        logger.info(f"[scoreboard] {run_info['new_signals']} new signal(s), {len(signals)} kept -> {p}"
                    f" ({run_info['capped_entries']} exploitation claim(s) skipped: > {MAX_SIGNAL_CVES} CVEs)")
    except Exception as e:
        logger.warning(f"[scoreboard] signal update failed: {e}")

    try:
        go_live, rows, dirty = load_scoreboard(scoreboard_file)
        if go_live is None:
            go_live = now.astimezone(timezone.utc).date()
            dirty = True
            logger.info(f"[scoreboard] new scoreboard, go-live {go_live}")
        new_rows = build_rows(kev_records, go_live, (r["cve"] for r in rows), signals, same_run)
        if kev_records is None:
            logger.warning("[scoreboard] KEV catalog unavailable -- no rows written this run")
        annotations = {}
        try:
            old = load_annotations(annotations_path(scoreboard_file))
            annotations = update_annotations(corrected_rows(rows + new_rows, corrections), go_live, old, records)
            for r in new_rows:     # not written yet, so the date can go in the row
                r["cve_published"] = (annotations.get(r["cve"]) or {}).get("cve_published")
            if annotations != old:
                _atomic_write(Path(annotations_path(scoreboard_file)),
                              json.dumps(annotations, indent=2, sort_keys=True) + "\n")
        except Exception as e:
            logger.warning(f"[scoreboard] CVE dates not updated: {e}")
        rows += new_rows
        run_info["new_rows"] = len(new_rows)
        if dirty or new_rows:
            save_scoreboard(go_live, rows, scoreboard_file)
        sb = compute_scoreboard(corrected_rows(rows, corrections), go_live,
                                now.astimezone(timezone.utc).date(), annotations)
        sb["run"] = run_info
        logger.info(f"[scoreboard] {len(new_rows)} new row(s), {len(rows)} total")
        return sb
    except Exception as e:
        logger.warning(f"[scoreboard] scoreboard update failed: {e}")
        return None
