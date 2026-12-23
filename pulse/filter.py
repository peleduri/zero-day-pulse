import re
import logging
import yaml
from pathlib import Path
from typing import Dict, List

from pulse.claims import claims_exploitation
from pulse.cve import CVE_RE, valid_cves
from pulse.cve_record import add_packages
from pulse.exploited import is_exploited_now, says_exploited
from pulse.urls import safe_url

logger = logging.getLogger(__name__)

CONFIG_PATH = Path(__file__).parent.parent / "config" / "feeds.yaml"


def _load_keywords() -> tuple[List[str], List[str], List[str]]:
    """(zero-day, high-severity, priority-product) keywords, lowercased once here
    so ``_matches_any`` doesn't re-lower every keyword per entry. A missing
    section (e.g. an older config without ``priority_product_keywords``) is []."""
    with open(CONFIG_PATH) as f:
        cfg = yaml.safe_load(f) or {}
    return (
        [str(kw).lower() for kw in cfg.get("zero_day_keywords") or []],
        [str(kw).lower() for kw in cfg.get("high_severity_keywords") or []],
        [str(kw).lower() for kw in cfg.get("priority_product_keywords") or []],
    )


def load_my_stack() -> List[str]:
    """``my_stack`` terms from config (empty list when absent, empty or malformed)."""
    with open(CONFIG_PATH) as f:
        cfg = yaml.safe_load(f) or {}
    terms = cfg.get("my_stack") or []
    if not isinstance(terms, list):
        logger.warning("config my_stack is not a list; ignoring it")
        return []
    return [str(t).strip() for t in terms if t is not None and str(t).strip()]


def _term_pattern(term: str) -> "re.Pattern":
    # Word-boundary match that also works for terms with non-word edge chars
    # ("c++", ".net"): \b would fail there, so use (?<!\w) / (?!\w) lookarounds.
    return re.compile(r"(?<!\w)" + re.escape(term) + r"(?!\w)", re.IGNORECASE)


def _stack_text(finding: Dict) -> str:
    parts = [finding.get("title"), finding.get("summary"),
             finding.get("kev_vendor"), finding.get("kev_product")]
    tags = finding.get("tags")
    if isinstance(tags, (list, tuple)):
        parts.extend(tags)
    # newline separator so a term can't match across two fields
    return "\n".join(str(p) for p in parts if p)


def stack_match(finding: Dict, terms: List[str]) -> List[str]:
    """Return the ``terms`` found in ``finding`` (config order, de-duplicated, case-insensitive)."""
    if not terms:
        return []
    text = _stack_text(finding)
    matched: List[str] = []
    seen: set[str] = set()
    for term in terms:
        key = term.lower()
        if not term or key in seen:
            continue
        if _term_pattern(term).search(text):
            matched.append(term)
            seen.add(key)
    return matched


def annotate_stack(findings: List[Dict], terms: List[str]) -> List[Dict]:
    """Set ``stack_match`` on every finding (in place); [] when nothing matches."""
    for f in findings:
        f["stack_match"] = stack_match(f, terms)
    return findings


def extract_cve_ids(text: str) -> List[str]:
    return list(dict.fromkeys(m.upper() for m in CVE_RE.findall(text)))


def attach_cve_ids(entries: List[Dict]) -> List[Dict]:
    """Pre-gate step: give EVERY raw entry (RSS/Atom included) its ``cve_ids``.

    Entries that already carry ids from a structured source (KEV, GHSA) keep
    the valid ones; all others get the CVEs cited in their title + summary.
    """
    for entry in entries:
        entry["cve_ids"] = valid_cves(entry.get("cve_ids"))
        if not entry["cve_ids"]:
            text = f"{entry.get('title', '')} {entry.get('summary', '')}"
            entry["cve_ids"] = extract_cve_ids(text)
    return entries


def _matches_any(text: str, keywords: List[str]) -> bool:
    lower = text.lower()
    return any(kw in lower for kw in keywords)  # keywords pre-lowercased in _load_keywords


def _score_entry(
    entry: Dict, zd_keywords: List[str], hs_keywords: List[str], pp_keywords: List[str]
) -> tuple[bool, bool, bool]:
    text = f"{entry.get('title', '')} {entry.get('summary', '')}"
    # in_kev (any cited CVE is anywhere in the KEV catalog) counts as a zero-day signal,
    # and so does a plain "exploited in attacks" the keyword list has no entry for
    is_zd = bool(entry.get("is_kev") or entry.get("in_kev") or entry.get("kev_last_known") or _matches_any(text, zd_keywords)
                 or claims_exploitation(entry.get("title", ""), entry.get("summary", "")))
    is_hs = _matches_any(text, hs_keywords)
    is_pp = _matches_any(text, pp_keywords)
    return is_zd, is_hs, is_pp


# An entry citing more CVEs than this is a round-up: it cannot make a narrower
# entry a duplicate, only another entry citing at least as many CVEs.
MAX_CLAIM_CVES = 2


def _add_source(finding: Dict, entry: Dict, cves: List[str]) -> None:
    """Record ``entry``'s source on ``finding["sources"]``, once per source name."""
    # What a merged copy can add: a report of exploitation, and version data
    # (not from a round-up: which of its CVEs is exploited is unknown)
    if len(entry.get("cve_ids") or []) <= MAX_CLAIM_CVES and says_exploited(entry):
        finding["exploited_now"] = True
    name = str(entry.get("source") or "")
    for s in finding["sources"]:
        if s["source"] == name:
            s["cve_ids"] += [c for c in cves if c not in s["cve_ids"]]
            return
    finding["sources"].append({"source": name, "link": safe_url(entry.get("link")) or None,
                               "cve_ids": list(cves)})


def _merge_versions(finding: Dict, entry: Dict) -> None:
    """Two advisories about one CVE can name different packages: keep them all."""
    if entry.get("packages"):
        add_packages(finding, entry["packages"], entry.get("packages_left_out") or 0)


def _is_kev(entry: Dict) -> bool:
    return bool(entry.get("in_kev") or entry.get("is_kev"))


def filter_zero_days(entries: List[Dict]) -> List[Dict]:
    """Gate + dedup. Expects ``attach_cve_ids`` and KEV annotation to have run. No sort.

    Every finding gets ``sources``: ``[{source, link, cve_ids}]``, itself first,
    then each other source whose entry was merged into it as a duplicate.
    """
    zd_keywords, hs_keywords, pp_keywords = _load_keywords()
    filtered: List[Dict] = []
    # CVE -> (number of CVEs it cites, finding) for the narrowest kept entry citing it
    seen_cves: Dict[str, tuple] = {}     # any kept entry
    seen_zd_cves: Dict[str, tuple] = {}  # kept zero-day / KEV entries only
    seen_ids: Dict[str, Dict] = {}

    # KEV-feed entries (is_kev) are appended LAST during collection; process them
    # first so the CVE dedup below actually prefers them (stable sort keeps feed
    # order otherwise).
    entries = sorted(entries, key=lambda e: not e.get("is_kev", False))

    for entry in entries:
        cve_ids = entry.get("cve_ids") or []

        is_zd, is_hs, is_pp = _score_entry(entry, zd_keywords, hs_keywords, pp_keywords)
        entry["is_zero_day"] = is_zd
        entry["is_high_severity"] = is_hs
        entry["is_priority_product"] = is_pp

        # Survival gate:
        #   is_kev / in_kev / zero-day keyword ─────────────► KEEP (zero-day)
        #   else a CVE on a known exploited list, or a
        #   headline that reports exploitation ─────────────► KEEP (label unchanged)
        #   else no CVE id ─────────────────────────────────► DROP
        #   else severity keyword (is_hs) ──────────────────► KEEP (high-severity)
        #   else priority-product keyword (is_pp) ──────────► KEEP (product watch,
        #                                                      NOT high-severity)
        #   else ───────────────────────────────────────────► DROP
        if not is_zd and not entry.get("exploited_claims") and not says_exploited(entry) and not ((is_hs or is_pp) and cve_ids):
            continue

        # Deduplicate by CVE. KEV-feed entries are never dropped and win ties
        # (processed first, above). A zero-day entry is only a duplicate of an
        # earlier zero-day/KEV entry: a non-zero-day multi-CVE roll-up must not
        # swallow an "exploited in the wild" article about one of its CVEs, but
        # ten news copies of the same zero-day still collapse to one. For the same
        # reason a round-up of any kind never swallows a narrower entry. The
        # dropped copy's source is kept on the finding(s) it duplicates.
        primary_key = cve_ids[0] if cve_ids else entry.get("id", "")
        if cve_ids:
            claimed = seen_zd_cves if is_zd else seen_cves
            width = max(MAX_CLAIM_CVES, len(cve_ids))
            if not entry.get("is_kev") and all(c in claimed and claimed[c][0] <= width for c in cve_ids):
                for c in cve_ids:
                    _add_source(claimed[c][1], entry, [c])
                for finding in {id(claimed[c][1]): claimed[c][1] for c in cve_ids}.values():
                    _merge_versions(finding, entry)
                continue
            for claims in (seen_cves, seen_zd_cves) if is_zd else (seen_cves,):
                for c in cve_ids:
                    if c not in claims or len(cve_ids) < claims[c][0]:
                        claims[c] = (len(cve_ids), entry)
        else:
            if primary_key in seen_ids:
                _add_source(seen_ids[primary_key], entry, [])
                _merge_versions(seen_ids[primary_key], entry)
                continue
            seen_ids[primary_key] = entry

        entry["sources"] = []
        _add_source(entry, entry, cve_ids)
        filtered.append(entry)

    logger.info(f"Filtered to {len(filtered)} actionable findings ({sum(1 for e in filtered if _is_kev(e))} KEV)")
    return filtered


def sort_findings(findings: List[Dict]) -> List[Dict]:
    """Sort: exploited now (see pulse.exploited) → KEV (catalog or feed) → zero-day →
    high-severity → priority-product, then recency descending. ``is_priority_product``
    is ordering only — it never claims severity."""
    return sorted(
        findings,
        key=lambda e: (
            is_exploited_now(e),
            _is_kev(e) or bool(e.get("kev_last_known")),
            e.get("is_zero_day", False),
            e.get("is_high_severity", False),
            e.get("is_priority_product", False),
            e.get("published") or "",
        ),
        reverse=True,
    )
