"""CVE records: one bounded, cached reader per run, shared by every caller.

Beat KEV needs publication dates; the report needs affected versions and CISA's SSVC
values. All read the same record, so they share one :class:`CveRecords`: a record is
downloaded at most once per run, and all callers together stay within the limits below.

Record format: https://github.com/CVEProject/cve-schema (CVE Record Format 5.x).

SSVC: CISA's Vulnrichment data is published inside the record, in the ``containers.adp``
entry whose ``providerMetadata.orgId`` is CISA's. There ``metrics[].other`` has
``type: "ssvc"`` and ``content.options``, a list of one-key objects: ``Exploitation``
(none / poc / active), ``Automatable`` (yes / no) and ``Technical Impact`` (partial /
total). Source: https://github.com/cisagov/vulnrichment (README; the ``orgId`` and
``active`` were read in its record for CVE-2026-138442 on 2026-12-23). These are CISA's
inputs, shown as they are: no BOD 26-04 deadline or tier is derived from them.
"""
import importlib
import json
import logging
import re
import time
from typing import Dict, Iterable, List, Optional, Tuple

from pulse.cve import norm_cve
from pulse.exploited import is_exploited_now

logger = logging.getLogger(__name__)

CVE_RECORD_URL = "https://cveawg.mitre.org/api/cve/"
LOOKUPS_PER_RUN = 120      # all callers together; the busiest past run needed about 80
LOOKUP_TIMEOUT = 10
TOTAL_SECONDS = 120        # no new lookup starts after this much time spent waiting
STOP_AFTER = 3             # failures in a row: the service is down, try next run
CVES_PER_FINDING = 3       # a round-up does not use up the lookups of other findings

CISA_ADP_ORG_ID = "134c704f-9b21-4f2e-91b3-4a467353bcc0"
# record option -> (our field, allowed values from least to most urgent)
SSVC_OPTIONS = {
    "Exploitation":     ("exploitation", ("none", "poc", "active")),
    "Automatable":      ("automatable", ("no", "yes")),
    "Technical Impact": ("technical_impact", ("partial", "total")),
}

MAX_PACKAGES = 50          # per finding; what does not fit is counted in packages_left_out
MAX_RANGES = 6             # per product
MAX_COMPARED = 300         # ranges of one product; with more, no fix is named. Keeps odd records fast
MAX_FIELD_LEN = 200


class Unavailable(Exception):
    """No more lookups this run (limit reached or service down). Says nothing about the CVE."""


def _is_missing(e: Exception) -> bool:
    return getattr(getattr(e, "response", None), "status_code", None) == 404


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
            self.failed_in_a_row = 0 if _is_missing(e) else self.failed_in_a_row + 1
            return e
        finally:
            self.waited += time.monotonic() - started


# ── affected and fixed versions ───────────────────────────────────────────────

def clip(value, limit: int = MAX_FIELD_LEN) -> str:
    """One line of external text, at most ``limit`` characters. "" if not a string."""
    text = " ".join(value.split()) if isinstance(value, str) else ""
    return text if len(text) <= limit else text[:limit - 1] + "…"


def package(ecosystem, name, affected: str, fixed: str, cve: str = "") -> Dict:
    """``cve`` is the CVE the versions belong to: a finding can name several."""
    out = {"ecosystem": clip(ecosystem), "name": clip(name), "affected": clip(affected), "fixed": clip(fixed)}
    if out["fixed"].endswith("…") and not out["fixed"].endswith("; …"):
        out["fixed"] = ""       # a version cut short is another version
    return {**out, "cve": cve} if cve else out


def set_packages(finding: Dict, packages: List[Dict], left_out: int = 0) -> None:
    """Store ``packages`` without repeats. Those over the limit are counted, never dropped
    silently. ``left_out`` = how many were dropped before."""
    unique = list({json.dumps(p, sort_keys=True): p for p in packages}.values())
    finding["packages"] = unique[:MAX_PACKAGES]
    left_out += len(unique) - len(finding["packages"])
    if left_out:
        finding["packages_left_out"] = left_out


def add_packages(finding: Dict, packages: List[Dict], left_out: int = 0) -> None:
    """Add ``packages`` to those ``finding`` already has."""
    before = finding.get("packages_left_out")
    set_packages(finding, [*(finding.get("packages") or []), *packages],
                 left_out + (before if type(before) is int else 0))


def _dicts(value) -> List[Dict]:
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []


def _join(parts: Iterable[str]) -> str:
    """Whole parts only: a version cut in half would be another version."""
    parts, out = list(dict.fromkeys(p for p in parts if p)), []
    for part in parts:
        if len(out) == MAX_RANGES or len("; ".join([*out, part, "…"])) > MAX_FIELD_LEN:
            break
        out.append(part)
    return "; ".join(out + (["…"] if out and len(out) < len(parts) else []))


# A range and its fix: ``(affected, fixed or "", some branches have earlier fixes)``
Part = Tuple[str, str, bool]
_NUMBER_RE = re.compile(r"[0-9]{1,18}")
_PLAIN_RE = re.compile(r"[0-9]{1,18}(?:\.[0-9]{1,18})*")
_ANY = ("", "0", "*", "n/a", "unspecified", "unknown")


def _key(version: str) -> tuple:
    """The numbers of a dotted version, without trailing zeros."""
    key = [int(n) for n in _NUMBER_RE.findall(version)]
    while key and key[-1] == 0:
        key.pop()
    return tuple(key)


def covers(affected: str, version: str) -> bool:
    """Whether ``version`` seems to lie inside one written range."""
    if affected == "all versions" or affected == version:
        return True
    found = [re.fullmatch(r"(<=|>=|<|>|=) ?(.+)", b.strip()) for b in affected.split(",")]
    bounds = [(m[1], m[2]) for m in found if m]
    if len(bounds) < len(found):
        return False
    if not all(_PLAIN_RE.fullmatch(x) for x in (version, *(b for _, b in bounds))):
        # Letters (2.0.0-rc.1) have no order we could trust: only an equal lower bound
        # counts, or a range without an end that starts at a lower number.
        if any(op in (">=", "=") and b == version for op, b in bounds):
            return True
        numbers = [re.match(r"[0-9]+(?:\.[0-9]+)*", x) for x in (version, bounds[0][1])]
        return (len(bounds) == 1 and bounds[0][0] == ">=" and all(numbers)
                and _key(numbers[0][0]) > _key(numbers[1][0]))
    v = _key(version)
    tests = {"<": lambda b: v < b, "<=": lambda b: v <= b, ">": lambda b: v > b, ">=": lambda b: v >= b,
             "=": lambda b: v == b}
    return all(tests[op](_key(b)) for op, b in bounds)


def fixes_only(parts: List[Part], others: Iterable[Part] = ()) -> List[Part]:
    """``parts`` without the fixes that another range of the product lists as affected:
    with 1.0 to 2.0 and 2.0 to 2.0.5, version 2.0 fixes nothing."""
    ranges = [r for r, _, _ in [*parts, *others]]
    return [(r, "" if any(covers(other, fix) for other in ranges) else fix, more) for r, fix, more in parts]


def _next_branch(pattern: str) -> str:
    """"6.1.*" -> "6.2", the first version after that branch; "" if it is not that simple."""
    branch = pattern[:-2] if pattern.endswith(".*") else ""
    if not _PLAIN_RE.fullmatch(branch):
        return ""
    head, _, last = branch.rpartition(".")
    return (head + "." if head else "") + str(int(last) + 1)


def _part(v: Dict) -> Part:
    """One ``versions`` item with status "affected".

    The fix is the end of the range and nothing else. ``changes`` inside a range list
    hotfixes of single branches (10.2.7-h38), which do not fix the others."""
    start, below, upto = (clip(v.get(k)) for k in ("version", "lessThan", "lessThanOrEqual"))
    any_start = start.lower() in _ANY
    low = "" if any_start else f">= {start}"
    end = below or upto
    more = any(c.get("status") == "unaffected" and clip(c.get("at")) != end for c in _dicts(v.get("changes")))
    if end == "*":
        return low or "all versions", "", more
    if "*" in end:
        after = _next_branch(end)
        return ", ".join(p for p in (low, f"< {after}" if after else f"up to {end}") if p), "", more
    if below:
        return ", ".join(p for p in (low, f"< {below}") if p), below, more
    if upto:
        return ", ".join(p for p in (low, f"<= {upto}") if p), "", more
    written_out = re.search(r"<\s*([^\s,<>=]+)$", start)    # GitHub writes "< 16.1.3" as the version
    if written_out:
        return start, written_out[1], more
    return ("" if any_start and start != "*" else "all versions" if start == "*" else start), "", more


def _all_but(versions: List[Dict]) -> List[Part]:
    """The affected ranges of a product whose ``defaultStatus`` is "affected": everything
    the record does not list as unaffected. [] when that cannot be stated for sure.

    Linux lists the first bad version and one unaffected range per fixed branch
    (6.1.174 up to 6.1.*), so the affected ranges are the gaps between them."""
    safe = [v for v in versions if v.get("status") == "unaffected"]
    bad = [_part(v) for v in versions if v.get("status") == "affected"]
    points = [clip(v.get("version")) for v in safe if not (v.get("lessThan") or v.get("lessThanOrEqual"))]
    if any(p.lower() in _ANY or "*" in p or p.lower() == "all" for p in points):
        return []
    if len(points) == len(safe):
        if points and not bad:
            return [("all versions except the fixed ones", p, False) for p in points]
        # Ranges are only usable if the record itself says that each end is unaffected
        return bad if bad and all(fix and fix in points for _, fix, _ in bad) else []
    gaps, at = [], "0"
    spans = []
    for v in safe:
        start, below, upto = (clip(v.get(k)) for k in ("version", "lessThan", "lessThanOrEqual"))
        end = below or upto
        end = "*" if end == "*" else _next_branch(end) if "*" in end else end if below else ""
        if not _PLAIN_RE.fullmatch(start) or not (end == "*" or _PLAIN_RE.fullmatch(end)):
            return []       # single versions and odd numbering: the gaps would be a guess
        spans.append((_key(start), start, end))
    for key, start, end in sorted(spans):
        if key > _key(at):
            low = "" if _key(at) == () else f">= {at}, "
            gaps.append((f"{low}< {start}", start, False))
        if end == "*":
            return gaps
        at = max(at, end, key=_key)
    return [*gaps, (f">= {at}", "", False)]


def packages_from_record(record: Dict, cve: str = "") -> List[Dict]:
    """``packages`` from the CNA's own ``affected`` list, as the record format defines it:
    name = vendor and product, ``fixed`` = the end of an affected range. A product that
    cannot be stated correctly is left out."""
    containers = record.get("containers")
    cna = containers.get("cna") if isinstance(containers, dict) else None
    products = []
    for a in _dicts(cna.get("affected") if isinstance(cna, dict) else None):
        vendor, product = ("" if clip(a.get(k)).lower() in ("n/a", "unknown") else clip(a.get(k))
                           for k in ("vendor", "product"))
        # A range of commits says nothing to someone who has a version number
        versions = [v for v in _dicts(a.get("versions")) if v.get("versionType") != "git"]
        parts = (_all_but(versions) if a.get("defaultStatus") == "affected"
                 else [_part(v) for v in versions if v.get("status") == "affected"])
        if product:
            products.append((product if product.lower().startswith(vendor.lower()) else f"{vendor} {product}", parts))
    by_name: Dict[str, List[Part]] = {}
    for name, parts in products:        # one product can be listed several times
        by_name.setdefault(name, []).extend(parts)
    out = []
    by_name = {name: list(dict.fromkeys(parts)) for name, parts in by_name.items()}
    for n, (name, parts) in enumerate(products):
        parts = list(dict.fromkeys(parts))
        compare = len(by_name[name]) <= MAX_COMPARED and n < 2 * MAX_PACKAGES

        def stated(group: List[Part]) -> List[Part]:
            group = group[:MAX_RANGES + 1]      # one more than is shown, so that "…" is added
            return fixes_only(group, by_name[name]) if compare else [(r, "", more) for r, _, more in group]
        # A version with no fix never shares a line with another version's fix: next to
        # "fixed in 5.2.4", affected 9.0 would read as covered.
        groups = [stated([q for q in parts if bool(q[1]) is has_fix]) for has_fix in (False, True)]
        if not any(f for _, f, _ in groups[1]):
            groups = [stated(parts)]
        for group in groups:
            affected, fixed = _join(r for r, _, _ in group), _join(f for _, f, _ in group)
            if not affected:
                continue
            p = package("", name, affected, fixed, cve)
            if any(more for _, _, more in group):
                p["branch_fixes"] = True
            out.append(p)
    return out


# ── CISA SSVC ─────────────────────────────────────────────────────────────────

def ssvc_from_record(record: Dict) -> Optional[Dict]:
    """``{exploitation, automatable, technical_impact}`` as CISA published them, or
    ``None`` unless all three are present with known values."""
    containers = record.get("containers")
    best = None
    for adp in _dicts(containers.get("adp") if isinstance(containers, dict) else None):
        provider = adp.get("providerMetadata")
        if not isinstance(provider, dict) or provider.get("orgId") != CISA_ADP_ORG_ID:
            continue
        for metric in _dicts(adp.get("metrics")):
            other = metric.get("other")
            content = other.get("content") if isinstance(other, dict) and other.get("type") == "ssvc" else None
            if not isinstance(content, dict):
                continue
            given = {k: str(v).lower() for o in _dicts(content.get("options")) for k, v in o.items()}
            values = {field: given.get(option) for option, (field, _) in SSVC_OPTIONS.items()}
            when = str(content.get("timestamp") or "")
            if (all(values[field] in allowed for field, allowed in SSVC_OPTIONS.values())
                    and (best is None or when > best[0])):
                best = (when, values)
    return best[1] if best else None


def _urgency(ssvc: Dict) -> tuple:
    return tuple(allowed.index(ssvc[field]) for field, allowed in SSVC_OPTIONS.values())


def annotate_records(findings: List[Dict], records: CveRecords) -> List[Dict]:
    """Fill ``ssvc`` and ``packages`` from CVE records (in place). With several CVEs,
    ``ssvc`` is the most urgent one's, never a mix, and each package names its CVE.

    Findings not known as exploited come first: only for them can CISA's SSVC change the
    section. Those whose CVEs could not all be checked get ``ssvc_unchecked``."""
    waiting = [f for f in findings if not is_exploited_now(f)]
    order = waiting + [f for f in findings if is_exploited_now(f)]
    for f in waiting:
        if f.get("cve_ids"):
            f["ssvc_unchecked"] = True
    stopped = False
    for f in order:
        cves = f.get("cve_ids") or []
        checked = 0
        for cve in cves[:CVES_PER_FINDING]:
            try:
                record = records.get(cve)
            except Unavailable as e:
                if not stopped:
                    logger.info(f"[cve record] {e}")
                stopped = True
                break
            except Exception as e:
                logger.info(f"[cve record] {cve}: {e}")
                checked += _is_missing(e)       # no public record: nothing more to know
                continue
            checked += 1
            packages, ssvc = packages_from_record(record, cve), ssvc_from_record(record)
            have = {p.get("cve") for p in f.get("packages") or []}
            if packages and cve not in have and None not in have:
                add_packages(f, packages)
            if ssvc and (not f.get("ssvc") or _urgency(ssvc) > _urgency(f["ssvc"])):
                f["ssvc"] = ssvc
        if checked == len(cves):
            f.pop("ssvc_unchecked", None)
    return findings
