"""Breach disclosures: companies that said, or are confirmed, to have been hacked.

Three sources, none needing an API key:

* SEC EDGAR — Form 8-K filings listing Item 1.05 (Material Cybersecurity
  Incidents). The company itself is the author, so this is the strongest signal.
* Have I Been Pwned — verified breaches with at least ``hibp_min_accounts`` accounts.
* Headlines from the already-collected feeds tagged ``news``.

These are incidents, not vulnerabilities: they usually carry no CVE, so they stay
out of the findings, the watchlist and the Beat KEV scoreboard and get their own
section. Every source fails independently and nothing here is fatal.
"""
import logging
import re
import time
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional
from urllib.parse import quote

from pulse import fetch
from pulse.feeds import REQUEST_HEADERS, _parse_date, load_config, strip_html

logger = logging.getLogger(__name__)

SEC_SEARCH_URL = "https://efts.sec.gov/LATEST/search-index"
SEC_QUERY = '"Item 1.05" OR "Material Cybersecurity Incident" OR "Material Cybersecurity Incidents"'
SEC_ITEM = "1.05"
SEC_PAGE_SIZE = 100     # fixed by EDGAR; hits are per document, not per filing
SEC_MAX_PAGES = 5
SEC_ATTEMPTS = 2        # EDGAR search returns sporadic 5xx
SEC_RETRY_DELAY = 3
REPLY_EXCERPT_LEN = 200
HIBP_URL = "https://haveibeenpwned.com/api/v3/breaches"

DEFAULT_WINDOW_DAYS = 7
DEFAULT_MIN_ACCOUNTS = 1_000_000
MAX_NEWS = 25

_KIND_ORDER = {"sec": 0, "hibp": 1, "news": 2}
_ADSH_RE = re.compile(r"^\d{10}-\d{2}-\d{6}$")
_CIK_SUFFIX_RE = re.compile(r"\s*\(CIK \d+\)\s*$")
# HIBP flags for lists that are not one company being breached
_HIBP_SKIP = ("IsFabricated", "IsSpamList", "IsMalware", "IsStealerLog", "IsRetired")


def _terms_re(terms) -> Optional["re.Pattern"]:
    """Whole-word, case-insensitive alternation; None for an empty/malformed list."""
    if not isinstance(terms, list):
        return None
    words = [re.escape(str(t).strip()) for t in terms if t is not None and str(t).strip()]
    return re.compile(r"(?<!\w)(?:" + "|".join(words) + r")(?!\w)", re.IGNORECASE) if words else None


def _one_line(text) -> str:
    return " ".join(str(text).split())


def _recency(b: Dict) -> str:
    """Sort key: ISO date, or "" (last) when the date can't be parsed."""
    try:
        dt = datetime.fromisoformat(b["published"])
        return (dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)).astimezone(timezone.utc).isoformat()
    except (TypeError, ValueError, OverflowError):  # overflow: year 1 or 9999 shifted to UTC
        return ""


def _positive_int(value, default: int) -> int:
    return value if isinstance(value, int) and not isinstance(value, bool) and value > 0 else default


# ── SEC 8-K Item 1.05 ─────────────────────────────────────────────────────────

def _status(error: Exception) -> Optional[int]:
    return getattr(getattr(error, "response", None), "status_code", None)


def _reply_excerpt(error: Exception) -> str:
    """Start of the error page as one short line of plain printable text, for the log."""
    try:
        page = error.response.text[:10_000]
        page = strip_html(re.sub(r"(?is)<(script|style)\b.*?</\1\s*>", " ", page))
    except Exception:
        return ""
    page = "".join(c if c.isprintable() else " " for c in page)
    return _one_line(page)[:REPLY_EXCERPT_LEN]


def _sec_get(params: Dict, headers: Dict) -> Dict:
    for attempt in range(1, SEC_ATTEMPTS + 1):
        try:
            return fetch.get(SEC_SEARCH_URL, params=params, headers=headers).json()
        except Exception as e:
            # 403 is a refusal, not a glitch: asking again only adds load
            if attempt == SEC_ATTEMPTS or _status(e) == 403:
                raise
            time.sleep(SEC_RETRY_DELAY)
    return {}


def _add_sec_hit(out: Dict[str, Dict], hit: Dict) -> None:
    """Add one search hit to ``out`` (keyed by accession number) if it is an Item 1.05 filing."""
    src = hit.get("_source") or {}
    adsh = str(src.get("adsh") or "")
    ciks = src.get("ciks") or []
    # The search is full-text (an exhibit can quote the phrase); the item list
    # comes from the filing header and is what decides.
    if SEC_ITEM not in (src.get("items") or []) or not _ADSH_RE.match(adsh) or not ciks or adsh in out:
        return
    cik = int(ciks[0])
    names = src.get("display_names") or []
    company = _one_line(_CIK_SUFFIX_RE.sub("", str(names[0] or ""))) if names else ""
    company = company or f"CIK {cik}"
    form = str(src.get("form") or "8-K")
    update = " (update to an earlier filing)" if form.endswith("/A") else ""
    out[adsh] = {
        "kind":      "sec",
        "company":   company,
        "title":     f"{company} reported a material cybersecurity incident{update}",
        "detail":    f"Form {form}, Item 1.05",
        "link":      f"https://www.sec.gov/Archives/edgar/data/{cik}/{adsh.replace('-', '')}/{adsh}-index.htm",
        "published": str(src.get("file_date") or ""),
        "source":    "SEC EDGAR",
    }


def fetch_sec_incidents(window_days: int, user_agent: str, now: datetime) -> List[Dict]:
    """8-K and 8-K/A filings whose EDGAR header lists Item 1.05, one per filing."""
    params = {
        "q": SEC_QUERY, "forms": "8-K", "dateRange": "custom",
        "startdt": (now - timedelta(days=window_days)).date().isoformat(),
        "enddt": now.date().isoformat(),
    }
    headers = {**REQUEST_HEADERS, "User-Agent": user_agent}
    out: Dict[str, Dict] = {}
    try:
        for page in range(SEC_MAX_PAGES):
            hits = _sec_get({**params, "from": page * SEC_PAGE_SIZE}, headers)["hits"]["hits"]
            for hit in hits:
                try:
                    _add_sec_hit(out, hit)
                except Exception as e:
                    logger.warning(f"[SEC 8-K] skipped a malformed hit: {e}")
            if len(hits) < SEC_PAGE_SIZE:
                break
        else:
            logger.warning(f"[SEC 8-K] more than {SEC_MAX_PAGES * SEC_PAGE_SIZE} hits; results truncated")
        logger.info(f"[SEC 8-K] {len(out)} Item 1.05 filing(s) in {window_days}d")
    except Exception as e:
        # keep whatever earlier pages returned
        excerpt = _reply_excerpt(e)
        logger.warning(f"[SEC 8-K] failed: {e}" + (f" | reply: {excerpt!r}" if excerpt else ""))
    return list(out.values())


# ── Have I Been Pwned ─────────────────────────────────────────────────────────

def _hibp_item(b: Dict, cutoff: datetime, min_accounts: int) -> Optional[Dict]:
    added = _parse_date(b.get("AddedDate"))
    count = int(b.get("PwnCount") or 0)
    if added is None or added < cutoff or count < min_accounts:
        return None
    if not b.get("IsVerified") or any(b.get(flag) for flag in _HIBP_SKIP):
        return None
    name = _one_line(b.get("Title") or b.get("Name") or "Unknown")
    classes = [_one_line(c) for c in b.get("DataClasses") or []]
    more = f" +{len(classes) - 4} more" if len(classes) > 4 else ""
    detail = f"Breached {b.get('BreachDate') or 'on an unknown date'}"
    if classes:
        detail += f" · {', '.join(classes[:4])}{more}"
    return {
        "kind":      "hibp",
        "company":   name,
        "title":     f"{name}: {count:,} accounts leaked",
        "detail":    detail,
        "link":      f"https://haveibeenpwned.com/Breach/{quote(str(b.get('Name') or ''), safe='')}",
        "published": added.isoformat(),
        "source":    "Have I Been Pwned",
        "accounts":  count,
    }


def fetch_hibp_breaches(window_days: int, min_accounts: int, now: datetime) -> List[Dict]:
    """Verified breaches ADDED to HIBP inside the window (the hack itself may be older)."""
    cutoff = now - timedelta(days=window_days)
    out = []
    try:
        resp = fetch.get(HIBP_URL, headers=REQUEST_HEADERS)
        for b in resp.json():
            try:
                item = _hibp_item(b, cutoff, min_accounts)
            except Exception as e:
                logger.warning(f"[HIBP] skipped a malformed record: {e}")
                continue
            if item:
                out.append(item)
        logger.info(f"[HIBP] {len(out)} breach(es) >= {min_accounts:,} accounts added in {window_days}d")
    except Exception as e:
        logger.warning(f"[HIBP] failed: {e}")
        return []
    return out


# ── News headlines ────────────────────────────────────────────────────────────

def match_news(entries: List[Dict], cfg: Dict) -> List[Dict]:
    """Headlines from ``news``-tagged feeds with an incident term AND a disclosure
    term and no exclude term. Title only: summaries mention old breaches in passing."""
    incident = _terms_re(cfg.get("incident_terms"))
    disclosure = _terms_re(cfg.get("disclosure_terms"))
    exclude = _terms_re(cfg.get("exclude_terms"))
    if incident is None or disclosure is None:
        return []
    out, seen = [], set()
    for e in entries:
        title = _one_line(e.get("title") or "")
        if "news" not in (e.get("tags") or []) or not incident.search(title) or not disclosure.search(title):
            continue
        if (exclude and exclude.search(title)) or title.lower() in seen:
            continue
        seen.add(title.lower())
        out.append({
            "kind":      "news",
            "title":     title,
            "detail":    "",
            "link":      e.get("link") or "",
            "published": e.get("published") or "",
            "source":    e.get("source") or "",
        })
    out.sort(key=_recency, reverse=True)
    return out[:MAX_NEWS]


def collect_breaches(entries: List[Dict], now: Optional[datetime] = None) -> List[Dict]:
    """All disclosures: company filings first, then big leaks, then headlines;
    newest first within each. [] when ``breach_disclosures`` is not configured."""
    cfg = (load_config() or {}).get("breach_disclosures")
    if not isinstance(cfg, dict):
        return []
    now = now or datetime.now(timezone.utc)
    days = _positive_int(cfg.get("window_days"), DEFAULT_WINDOW_DAYS)
    ua = str(cfg.get("sec_user_agent") or "").strip() or REQUEST_HEADERS["User-Agent"]

    if cfg.get("sec_enabled", True) is False:
        logger.info("[SEC 8-K] turned off in config (sec_enabled)")
        found = []
    else:
        found = fetch_sec_incidents(days, ua, now)
    found += fetch_hibp_breaches(days, _positive_int(cfg.get("hibp_min_accounts"), DEFAULT_MIN_ACCOUNTS), now)
    found += match_news(entries, cfg)
    found.sort(key=_recency, reverse=True)
    found.sort(key=lambda b: _KIND_ORDER[b["kind"]])
    return found
