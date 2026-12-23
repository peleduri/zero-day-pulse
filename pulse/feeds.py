import html
import logging
import os
import re
import time
from datetime import datetime, timezone, timedelta
from html.parser import HTMLParser
from typing import Dict, List
from xml.etree import ElementTree as ET
import defusedxml.ElementTree as _safe_ET  # M4: blocks XML bomb / XXE

# Common RSS/Atom namespace prefixes that some publishers omit from the root element.
_MISSING_NS_MAP: Dict[bytes, bytes] = {
    b"content":  b"http://purl.org/rss/1.0/modules/content/",
    b"dc":       b"http://purl.org/dc/elements/1.1/",
    b"media":    b"http://search.yahoo.com/mrss/",
    b"georss":   b"http://www.georss.org/georss",
    b"slash":    b"http://purl.org/rss/1.0/modules/slash/",
    b"sy":       b"http://purl.org/rss/1.0/modules/syndication/",
}


def _patch_namespaces(raw: bytes) -> bytes:
    """Inject missing xmlns declarations into the root element to prevent parse failures."""
    to_inject = []
    for prefix, ns_uri in _MISSING_NS_MAP.items():
        decl = b"xmlns:" + prefix
        if (prefix + b":") in raw and decl not in raw:
            to_inject.append(decl + b'="' + ns_uri + b'"')
    if not to_inject:
        return raw
    injection = b" " + b" ".join(to_inject)
    # [^<>], not [^>]: rescanning from every "<" made this quadratic
    return re.sub(rb"(<(?![?!])[^<>]+?)(\/?>)", lambda m: m.group(1) + injection + m.group(2), raw, count=1)

import yaml
from pathlib import Path

# fetch.py, cve.py, cve_record.py and filter.py only import leaf modules of pulse: no import cycle.
from pulse import fetch
from pulse.cve import norm_cve
from pulse.cve_record import fixes_only, package, set_packages
from pulse.filter import extract_cve_ids


class _HTMLStripper(HTMLParser):
    def __init__(self):
        super().__init__()
        self._parts: List[str] = []

    def handle_data(self, data: str) -> None:
        self._parts.append(data)

    def get_text(self) -> str:
        return " ".join(" ".join(self._parts).split())


def strip_html(text: str) -> str:
    if "<" not in text:
        return text.strip()
    s = _HTMLStripper()
    s.feed(html.unescape(text))
    return s.get_text()

logger = logging.getLogger(__name__)

CONFIG_PATH = Path(__file__).parent.parent / "config" / "feeds.yaml"
REQUEST_HEADERS = {"User-Agent": fetch.USER_AGENT}
KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"

# XML namespace shortcuts
NS = {
    "atom":    "http://www.w3.org/2005/Atom",
    "content": "http://purl.org/rss/1.0/modules/content/",
    "dc":      "http://purl.org/dc/elements/1.1/",
}

DATE_FORMATS = [
    "%a, %d %b %Y %H:%M:%S %z",
    "%a, %d %b %Y %H:%M:%S %Z",
    "%Y-%m-%dT%H:%M:%S%z",
    "%Y-%m-%dT%H:%M:%SZ",
    "%Y-%m-%dT%H:%M:%S.%fZ",   # Palo Alto PSIRT: 2026-07-08T20:30:00.000Z
    "%Y-%m-%dT%H:%M:%S.%f%z",  # Blogger/Atom (Google Security Blog): 2026-04-23T17:38:00.001-04:00
    "%Y-%m-%d %H:%M:%S.%f",    # Cisco PSIRT: 2026-07-21 16:01:27.0 (no tz; stamped UTC)
    "%b %d, %Y %H:%M:%S%z",    # CrowdStrike Blog: Jun 30, 2026 00:00:00-0500
    "%Y-%m-%d",
]

# Python's %Z only reliably matches UTC/GMT — named US zones (CISA US-CERT uses
# "EDT") must be normalized to numeric offsets before strptime.
_TZ_ABBREVIATIONS = {
    "UT": "+0000", "EDT": "-0400", "EST": "-0500", "CDT": "-0500", "CST": "-0600",
    "MDT": "-0600", "MST": "-0700", "PDT": "-0700", "PST": "-0800",
}
_TZ_ABBR_RE = re.compile(r"\b(" + "|".join(_TZ_ABBREVIATIONS) + r")\b")

# Single truncation limit for entry summaries — also load-bearing for CVE
# extraction (ids beyond this cut survive only via the raw-element extraction).
SUMMARY_MAX_LEN = 2000

# Raw-element extraction sees every CVE a post links to, so a monthly round-up
# ("Patch Tuesday") can claim hundreds. That is wrong twice over: dedup treats
# every claimed id as covered, silently dropping later advisories about those
# CVEs, and the report renders the whole list. An entry naming more than this
# many CVEs is a round-up, not an advisory — keep the first few and stop.
# Note: a capped round-up that cites a KEV CVE still becomes in_kev (and so a
# zero-day finding) — it IS about an exploited CVE.
MAX_CVE_IDS_PER_ENTRY = 10


def _parse_date(raw: str | None) -> datetime | None:
    if not raw:
        return None
    raw = raw.strip()
    # Normalise "GMT" and named US timezones → numeric offsets
    raw = re.sub(r"\bGMT\b", "+0000", raw)
    raw = _TZ_ABBR_RE.sub(lambda m: _TZ_ABBREVIATIONS[m.group(1)], raw)
    for fmt in DATE_FORMATS:
        try:
            dt = datetime.strptime(raw, fmt)
            return dt.astimezone(timezone.utc) if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
        except (ValueError, OverflowError):  # overflow: year 1 or 9999 shifted to UTC
            continue
    return None


def _parse_date_logged(raw: str | None, feed_name: str) -> datetime | None:
    """_parse_date + drift alarm: an unparseable date silently bypasses the
    lookback cutoff, so vendor date-format drift must be visible on day one."""
    parsed = _parse_date(raw)
    if raw and parsed is None:
        logger.warning(f"[{feed_name}] unparseable date {raw!r} — entry bypasses lookback cutoff")
    return parsed


def _raw_cve_ids(el: ET.Element) -> List[str]:
    """CVE ids from the full serialized element (title, description including
    <a href> URLs, guid/link, Atom xhtml attributes), BEFORE strip_html and the
    SUMMARY_MAX_LEN cut, capped at MAX_CVE_IDS_PER_ENTRY. Serialization only —
    parsing still goes through defusedxml."""
    return extract_cve_ids(ET.tostring(el, encoding="unicode"))[:MAX_CVE_IDS_PER_ENTRY]


def _text(el: ET.Element | None, *tags: str, ns: Dict | None = None) -> str:
    """Return stripped text from the first matching child tag."""
    if el is None:
        return ""
    for tag in tags:
        child = el.find(tag, ns or {})
        if child is not None and child.text:
            return html.unescape(child.text.strip())
    return ""


def _attr(el: ET.Element | None, tag: str, attr: str, ns: Dict | None = None) -> str:
    if el is None:
        return ""
    child = el.find(tag, ns or {})
    if child is not None:
        return child.get(attr, "")
    return ""


def _parse_rss(root: ET.Element, name: str, tags: List[str], cutoff: datetime) -> List[Dict]:
    entries = []
    for item in root.findall(".//item"):
        pub_raw = _text(item, "pubDate", "dc:date", ns=NS)
        published = _parse_date_logged(pub_raw, name)
        if published and published < cutoff:
            continue

        link = _text(item, "link", "guid")
        summary = strip_html(_text(item, "description", "content:encoded", ns=NS) or "")

        entries.append({
            "id":        link or _text(item, "guid"),
            "title":     _text(item, "title"),
            "summary":   summary[:SUMMARY_MAX_LEN],
            "link":      link,
            "published": published.isoformat() if published else pub_raw,
            "source":    name,
            "tags":      tags,
            # Some vendors (Ivanti) carry CVE ids only inside link hrefs or past
            # the truncation point; attach_cve_ids keeps these.
            "cve_ids":   _raw_cve_ids(item),
        })
    return entries


def _parse_atom(root: ET.Element, name: str, tags: List[str], cutoff: datetime) -> List[Dict]:
    a = "http://www.w3.org/2005/Atom"
    entries = []
    for entry in root.findall(f"{{{a}}}entry"):
        pub_raw = (
            _text(entry, f"{{{a}}}published")
            or _text(entry, f"{{{a}}}updated")
        )
        published = _parse_date_logged(pub_raw, name)
        if published and published < cutoff:
            continue

        # Prefer 'alternate' link, fall back to first <link>
        link = ""
        for lel in entry.findall(f"{{{a}}}link"):
            if lel.get("rel", "alternate") == "alternate":
                link = lel.get("href", "")
                break
        if not link:
            lel = entry.find(f"{{{a}}}link")
            link = lel.get("href", "") if lel is not None else ""

        # Not `find(...) or find(...)`: an element with no children is falsy, so a
        # plain-text <summary> would be thrown away.
        summary = strip_html(_text(entry, f"{{{a}}}summary", f"{{{a}}}content"))

        entries.append({
            "id":        _text(entry, f"{{{a}}}id") or link,
            "title":     _text(entry, f"{{{a}}}title"),
            "summary":   summary[:SUMMARY_MAX_LEN],
            "link":      link,
            "published": published.isoformat() if published else pub_raw,
            "source":    name,
            "tags":      tags,
            # Some vendors (Ivanti) carry CVE ids only inside link hrefs or past
            # the truncation point; attach_cve_ids keeps these.
            "cve_ids":   _raw_cve_ids(entry),
        })
    return entries


def _newest(dates) -> str | None:
    """Latest date as ISO, ignoring unparseable and future ones; None if there is none."""
    now = datetime.now(timezone.utc)
    known = [d for d in map(_parse_date, dates) if d and d <= now]
    return max(known).isoformat() if known else None


def _item_dates(root: ET.Element) -> List[str]:
    """One raw date per item, including items older than the lookback."""
    a = "{http://www.w3.org/2005/Atom}"
    return ([_text(i, "pubDate", "dc:date", ns=NS) for i in root.findall(".//item")]
            + [_text(e, f"{a}published") or _text(e, f"{a}updated") for e in root.findall(f"{a}entry")])


def fetch_feed(name: str, url: str, tags: List[str], lookback_hours: int, extra_headers: Dict | None = None,
               results: Dict | None = None) -> List[Dict]:
    """Entries of one feed inside the lookback; [] on failure. ``results``, if given,
    gets ``results[name] = {"ok", "last_item"}`` for pulse.health."""
    results = {} if results is None else results
    results[name] = {"ok": False, "last_item": None}
    cutoff = datetime.now(timezone.utc) - timedelta(hours=lookback_hours)
    try:
        headers = {**REQUEST_HEADERS, **(extra_headers or {})}
        resp = fetch.get(url, headers=headers)
        root = _safe_ET.fromstring(_patch_namespaces(resp.content))

        # Detect Atom vs RSS
        tag = root.tag.lower()
        if "feed" in tag or root.tag == "{http://www.w3.org/2005/Atom}feed":
            entries = _parse_atom(root, name, tags, cutoff)
        else:
            entries = _parse_rss(root, name, tags, cutoff)

        results[name] = {"ok": True, "last_item": _newest(_item_dates(root))}
        logger.info(f"[{name}] {len(entries)} entries (cutoff {lookback_hours}h)")
        return entries
    except Exception as e:
        logger.warning(f"[{name}] failed ({url}): {e}")
        return []


def fetch_cisa_kev(lookback_hours: int, raw_records: List[Dict] | None) -> List[Dict]:
    """Build "new KEV additions" entries from the raw KEV catalog records.

    ``raw_records`` comes from ``pulse.intel.load_kev_catalog()`` (one download
    per run). If the catalog could not be loaded (``None``) this returns [].
    """
    if raw_records is None:
        logger.warning("[CISA KEV] catalog unavailable — no new-KEV entries this run")
        return []
    # dateAdded has no time of day (it parses as 00:00), so compare whole days: an
    # entry added late in the day would otherwise fall just outside the window.
    cutoff = (datetime.now(timezone.utc) - timedelta(hours=lookback_hours)).replace(
        hour=0, minute=0, second=0, microsecond=0)
    entries = []
    for v in raw_records:
        date_added = v.get("dateAdded", "")
        added_dt = _parse_date(date_added)
        if added_dt and added_dt < cutoff:
            continue

        cve_id = v.get("cveID", "")
        entries.append({
            "id":      cve_id,
            "title":   f"{cve_id} — {v.get('vulnerabilityName', '')}",
            "summary": (
                f"Vendor: {v.get('vendorProject','')} | Product: {v.get('product','')}. "
                f"{v.get('shortDescription','')} "
                f"Required action: {v.get('requiredAction','')} (due {v.get('dueDate','TBD')})"
            ).strip(),
            "link":      f"https://nvd.nist.gov/vuln/detail/{cve_id}",
            "published": date_added,
            "source":    "CISA KEV",
            "tags":      ["cisa", "kev", "actively-exploited"],
            "cve_ids":   [cve_id] if cve_id else [],
            "is_kev":    True,
        })

    logger.info(f"[CISA KEV] {len(entries)} new entries (cutoff {lookback_hours}h)")
    return entries


def _ghsa_packages(adv: Dict) -> List[Dict]:
    """``packages`` from an advisory's ``vulnerabilities``. Fields as documented at
    https://docs.github.com/en/rest/security-advisories/global-advisories"""
    found: Dict[tuple, List] = {}
    vulns = adv.get("vulnerabilities")
    for v in vulns if isinstance(vulns, list) else []:
        pkg = v.get("package") if isinstance(v, dict) else None
        if not isinstance(pkg, dict) or not pkg.get("name"):
            continue
        p = package(pkg.get("ecosystem"), pkg["name"], v.get("vulnerable_version_range"),
                    v.get("first_patched_version"))
        if p["name"]:
            found.setdefault((p["ecosystem"], p["name"]), []).append((p["affected"], p["fixed"], False))
    cve = norm_cve(adv.get("cve_id")) or ""
    return [package(eco, name, affected, fixed, cve) for (eco, name), parts in found.items()
            for affected, fixed, _ in fixes_only(parts)]


ADVISORIES_URL = "https://api.github.com/advisories"


def github_headers() -> Dict:
    """Headers for ADVISORIES_URL only: they can hold the workflow's read-only token."""
    headers = {**REQUEST_HEADERS, "Accept": "application/vnd.github+json"}
    # Without a token GitHub counts requests per IP address, and Actions runners
    # share theirs, so the limit can be used up before we ask. fetch.get never
    # sends this header to another host.
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_github_advisories(lookback_hours: int, results: Dict | None = None) -> List[Dict]:
    """Fetch GitHub Security Advisories via the REST API (Atom endpoint returns 406)."""
    cutoff = datetime.now(timezone.utc) - timedelta(hours=lookback_hours)
    url = ADVISORIES_URL
    entries = []
    results = {} if results is None else results
    results["GitHub Security Advisories"] = {"ok": False, "last_item": None}
    try:
        params = {"per_page": 100, "sort": "published", "direction": "desc"}
        resp = fetch.get(url, headers=github_headers(), params=params)
        advisories = resp.json()
        for adv in advisories:
            published_raw = adv.get("published_at", "")
            published = _parse_date(published_raw)
            if published and published < cutoff:
                break  # sorted newest-first, so we can stop early
            cve_id = adv.get("cve_id") or ""
            ghsa_id = adv.get("ghsa_id", "")
            entries.append({
                "id":        cve_id or ghsa_id,
                "title":     adv.get("summary", ghsa_id),
                "summary":   (adv.get("description") or "")[:SUMMARY_MAX_LEN],
                "link":      adv.get("html_url", f"https://github.com/advisories/{ghsa_id}"),
                "published": published_raw,
                "source":    "GitHub Security Advisories",
                "tags":      ["github", "advisories", "oss"],
                "cve_ids":   [cve_id] if cve_id else [],
            })
            set_packages(entries[-1], _ghsa_packages(adv))
        results["GitHub Security Advisories"] = {
            "ok": True, "last_item": _newest(a.get("published_at") for a in advisories)}
        logger.info(f"[GitHub Advisories] {len(entries)} entries (cutoff {lookback_hours}h)")
    except Exception as e:
        logger.warning(f"[GitHub Advisories] failed: {e}")
    return entries


def load_config() -> Dict:
    with open(CONFIG_PATH) as f:
        return yaml.safe_load(f)


def collect_all_feeds(lookback_hours: int = 24, kev_records: List[Dict] | None = None,
                      results: Dict | None = None) -> List[Dict]:
    """Fetch every configured feed plus GitHub advisories.

    ``kev_records`` is the raw KEV catalog already downloaded by the caller
    (``pulse.intel.load_kev_catalog``), or None if that download failed.
    ``results``, if given, is filled with one ``{"ok", "last_item"}`` per source.
    """
    config = load_config()
    all_entries: List[Dict] = []

    for feed_cfg in config.get("feeds", []):
        entries = fetch_feed(
            feed_cfg["name"],
            feed_cfg["url"],
            feed_cfg.get("tags", []),
            lookback_hours,
            extra_headers=feed_cfg.get("headers"),
            results=results,
        )
        all_entries.extend(entries)
        time.sleep(0.3)

    all_entries.extend(fetch_cisa_kev(lookback_hours, kev_records))
    if results is not None:
        results["CISA KEV"] = {"ok": kev_records is not None,
                               "last_item": _newest(r.get("dateAdded") for r in kev_records or [])}
    all_entries.extend(fetch_github_advisories(lookback_hours, results))
    logger.info(f"Total raw entries: {len(all_entries)}")
    return all_entries
