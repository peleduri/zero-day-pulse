"""CVE records: one bounded, cached reader per run, shared by every caller.

Beat KEV needs publication dates and the report needs affected versions. Both read
the same record, so they share one :class:`CveRecords`: a record is downloaded at
most once per run, and all callers together stay within the limits below.

Record format: https://github.com/CVEProject/cve-schema (CVE Record Format 5.x).
"""
import importlib
import logging
import re
import time
from typing import Dict, Iterable, List

from pulse.cve import norm_cve

logger = logging.getLogger(__name__)

CVE_RECORD_URL = "https://cveawg.mitre.org/api/cve/"
LOOKUPS_PER_RUN = 60       # all callers together
LOOKUP_TIMEOUT = 10
TOTAL_SECONDS = 120        # no new lookup starts after this much time spent waiting
STOP_AFTER = 3             # failures in a row: the service is down, try next run
CVES_PER_FINDING = 3       # a round-up does not use up the lookups of other findings

MAX_PACKAGES = 50          # per finding; what does not fit is counted in packages_left_out
MAX_RANGES = 6             # per product
MAX_FIELD_LEN = 200


class Unavailable(Exception):
    """No more lookups this run (limit reached or service down). Says nothing about the CVE."""


class CveRecords:
    def __init__(self, limit: int = LOOKUPS_PER_RUN):
        self.left = limit
        self.waited = 0.0
        self.failed_in_a_row = 0
        self._done: Dict[str, object] = {}     # CVE id -> record, or the exception it raised

    def get(self, cve: str) -> Dict:
        """The record. Raises :class:`Unavailable` when no lookup was made, or the
        lookup's own error."""
        if cve not in self._done:
            self._done[cve] = self._fetch(cve)
        found = self._done[cve]
        if isinstance(found, Exception):
            raise found
        return found

    def _fetch(self, cve: str):
        if self.left <= 0 or self.failed_in_a_row >= STOP_AFTER or self.waited > TOTAL_SECONDS:
            raise Unavailable("no CVE record lookups left this run")
        if norm_cve(cve) != cve:
            return ValueError("not a CVE id")
        try:
            get = importlib.import_module("pulse.fetch").get
        except ImportError as e:
            raise Unavailable(str(e))
        self.left -= 1
        started = time.monotonic()
        try:
            record = get(CVE_RECORD_URL + cve, max_bytes=5_000_000, total_timeout=LOOKUP_TIMEOUT).json()
            if not isinstance(record, dict):
                raise ValueError("record is not an object")
            self.failed_in_a_row = 0
            return record
        except Exception as e:
            # 404 = no public record yet, which is normal for a new id
            missing = getattr(getattr(e, "response", None), "status_code", None) == 404
            self.failed_in_a_row = 0 if missing else self.failed_in_a_row + 1
            return e
        finally:
            self.waited += time.monotonic() - started


# ── affected and fixed versions ───────────────────────────────────────────────

def clip(value, limit: int = MAX_FIELD_LEN) -> str:
    """One line of external text, at most ``limit`` characters. "" if not a string."""
    text = " ".join(value.split()) if isinstance(value, str) else ""
    return text if len(text) <= limit else text[:limit - 1] + "…"


def package(ecosystem, name, affected: str, fixed: str) -> Dict:
    return {"ecosystem": clip(ecosystem), "name": clip(name), "affected": clip(affected), "fixed": clip(fixed)}


def set_packages(finding: Dict, packages: List[Dict]) -> None:
    """Store ``packages`` without repeats. Those over the limit are counted, never dropped silently."""
    unique = list({tuple(p.values()): p for p in packages}.values())
    finding["packages"] = unique[:MAX_PACKAGES]
    if len(unique) > MAX_PACKAGES:
        finding["packages_left_out"] = len(unique) - MAX_PACKAGES


def _dicts(value) -> List[Dict]:
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []


def _join(parts: Iterable[str]) -> str:
    parts = list(dict.fromkeys(p for p in parts if p))
    return "; ".join(parts[:MAX_RANGES] + (["…"] if len(parts) > MAX_RANGES else []))


def _range(v: Dict) -> tuple:
    """(range, first version listed as not affected or "") of one ``versions`` item."""
    start, below, upto = (clip(v.get(k)) for k in ("version", "lessThan", "lessThanOrEqual"))
    any_start = start.lower() in ("", "0", "*", "n/a", "unspecified", "unknown")
    low = "" if any_start else f">= {start}"
    changed = next((clip(c.get("at")) for c in _dicts(v.get("changes")) if c.get("status") == "unaffected"), "")
    if below and below != "*":
        return ", ".join(p for p in (low, f"< {below}") if p), changed or below
    if upto and upto != "*":
        return ", ".join(p for p in (low, f"<= {upto}") if p), changed
    written_out = re.search(r"<\s*([^\s,<>=]+)$", start)    # GitHub writes "< 16.1.3" as the version
    if written_out:
        return start, changed or written_out[1]
    if below or upto:       # "*": no upper end
        return low or "all versions", changed
    return ("" if any_start and start != "*" else "all versions" if start == "*" else start), changed


def packages_from_record(record: Dict) -> List[Dict]:
    """``packages`` from the CNA's own ``affected`` list: name = vendor and product,
    ``fixed`` = the first version the record says is no longer affected."""
    containers = record.get("containers")
    cna = containers.get("cna") if isinstance(containers, dict) else None
    out = []
    for a in _dicts(cna.get("affected") if isinstance(cna, dict) else None):
        vendor, product = ("" if clip(a.get(k)).lower() in ("n/a", "unknown") else clip(a.get(k))
                           for k in ("vendor", "product"))
        ranges = [_range(v) for v in _dicts(a.get("versions")) if v.get("status") == "affected"]
        affected, fixed = _join(r for r, _ in ranges), _join(f for _, f in ranges)
        if not product or not affected:
            continue
        name = product if product.lower().startswith(vendor.lower()) else f"{vendor} {product}"
        out.append(package("", name, affected, fixed))
    return out


def annotate_records(findings: List[Dict], records: CveRecords) -> List[Dict]:
    """Fill ``packages`` from CVE records for findings without any (in place).

    Findings are served in order, first CVE of each, then second, then third. Stops
    at the shared limit; a finding that got no lookup simply lacks the field."""
    try:
        for n in range(CVES_PER_FINDING):
            for f in findings:
                cves = f.get("cve_ids") or []
                if n >= len(cves) or f.get("packages"):
                    continue
                try:
                    record = records.get(cves[n])
                except Unavailable:
                    raise
                except Exception as e:
                    logger.info(f"[cve record] {cves[n]}: {e}")
                    continue
                packages = packages_from_record(record)
                if packages:
                    set_packages(f, packages)
    except Unavailable as e:
        logger.info(f"[cve record] {e}")
    return findings
