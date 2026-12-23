"""Breach disclosures: companies that said, or are confirmed, to have been hacked.

Four sources, none needing an API key:

* SEC EDGAR — Form 8-K filings listing Item 1.05 (Material Cybersecurity
  Incidents). The company itself is the author, so this is the strongest signal.
* Have I Been Pwned — verified breaches with at least ``hibp_min_accounts`` accounts.
* Washington State Attorney General -- breach notices, only with ``wa_enabled: true``. They
  count residents of Washington only, never everyone affected.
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
WA_URL = "https://data.wa.gov/resource/sb4j-ca4h.json"
WA_PAGE = "https://www.atg.wa.gov/data-breach-notifications"    # the office's own list, with the letters
WA_NAME = "Washington State Attorney General's Office"
WA_MAX_ROWS = 25
# Longest window, and the default. pulse.history forgets a breach after this many days, so
# a notice listed for longer would be announced a second time.
WA_MAX_DAYS = 30

DEFAULT_WINDOW_DAYS = 7
DEFAULT_MIN_ACCOUNTS = 1_000_000
MAX_NEWS = 25
MERGE_DAYS = 3

_KIND_ORDER = {"sec": 0, "hibp": 1, "wa": 2, "news": 3}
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


# ── Washington State Attorney General ─────────────────────────────────────────

def wa_enabled(config: Optional[Dict]) -> bool:
    """``breach_disclosures.wa_enabled`` in config/feeds.yaml. Off unless it is ``true``."""
    section = (config or {}).get("breach_disclosures")
    return isinstance(section, dict) and section.get("wa_enabled") is True


def _wa_date(value) -> Optional[datetime]:
    try:
        return datetime.fromisoformat(str(value)[:10]).replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def _wa_item(r: Dict) -> Optional[Dict]:
    """One notice, or None if it has no usable id, name or filing date."""
    filed = _wa_date(r.get("datesubmitted"))
    name = _one_line(r.get("name") or "").replace("\u2019", "'").strip(" ,;")[:120].rstrip()
    record = str(r.get("id") or "")
    if filed is None or not name or not re.fullmatch(r"[0-9]{1,12}", record):
        return None
    # "Unknown" or missing stays unknown; the state has about 8 million residents
    count = str(r.get("washingtoniansaffected") or "").strip()
    residents = int(count) if re.fullmatch(r"[0-9]{1,8}", count) else None
    cause, attack = (_one_line(r.get(k) or "")[:60] for k in ("databreachcause", "cyberattacktype"))
    start, end = (_wa_date(r.get(k)) for k in ("datestart", "dateend"))
    detail = ["Breach notice, counts Washington residents only"]
    if cause:
        detail.append(cause + (f" ({attack})" if attack and attack.lower() not in ("other", "unknown") else ""))
    if start:
        until = f" to {end.date()}" if end and end > start else ""
        detail.append(f"breach dated {start.date()}{until}")
    return {
        "kind":      "wa",
        "company":   name,
        "title":     f"{name}: " + ("number of Washington residents affected not known" if residents is None
                                    else f"{residents:,} Washington residents affected"),
        "detail":    " · ".join(detail),
        "link":      WA_PAGE,
        "published": filed.isoformat(),
        "source":    WA_NAME,
        "record":    f"wa:{record}",    # the link is the same for all, and a count can be corrected
        "washington_residents": residents,
    }


def load_wa_notices(config: Optional[Dict], results: Optional[Dict] = None,
                    now: Optional[datetime] = None) -> List[Dict]:
    """Notices FILED inside ``wa_window_days``; [] when switched off or on any failure.

    The dataset can run weeks behind (on 2026-12-22 its newest notice was from
    2026-12-01), so ``window_days`` would mostly find nothing. The window stays on the
    filing date, which every item shows. ``results`` gets one entry for pulse.health,
    unless switched off."""
    if not wa_enabled(config):
        return []
    now = now or datetime.now(timezone.utc)
    days = min(_positive_int(config["breach_disclosures"].get("wa_window_days"), WA_MAX_DAYS), WA_MAX_DAYS)
    cutoff = now - timedelta(days=days)
    found: Dict[str, Dict] = {}
    newest, ok = None, False
    try:
        rows = fetch.get(WA_URL, headers=REQUEST_HEADERS, params={
            "$where": f"datesubmitted >= '{cutoff.date()}T00:00:00'",
            "$order": "datesubmitted DESC", "$limit": 200}).json()
        if not isinstance(rows, list):
            raise ValueError("reply is not a list")
        items = [item for r in rows if isinstance(r, dict) and (item := _wa_item(r))]
        if rows and not items:
            raise ValueError("no usable record: the format may have changed")
        for item in items:
            if cutoff <= datetime.fromisoformat(item["published"]) <= now:
                found.setdefault(item["record"], item)
        newest = max((i["published"] for i in found.values()), default=None)
        ok = True
    except Exception as e:
        logger.warning(f"[{WA_NAME}] failed: {e}")
    if results is not None:
        results[WA_NAME] = {"ok": ok, "last_item": newest}
    out = sorted(found.values(), key=_recency, reverse=True)
    if len(out) > WA_MAX_ROWS:
        logger.warning(f"[{WA_NAME}] {len(out)} notices: only the newest {WA_MAX_ROWS} are used")
    logger.info(f"[{WA_NAME}] {len(out)} notice(s) filed in {days}d")
    return out[:WA_MAX_ROWS]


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


# ── Merging reports about the same company ─────────────────────────────────────
#
# A wrong merge hides an incident, a missed one only repeats it. So a headline gets a
# company name only when its wording makes the victim clear; anything else stays alone.
# Known limit: two incidents at one company inside the window do merge.

def _words(text: str) -> frozenset:
    return frozenset(text.split())


_LEGAL_SUFFIXES = _words("inc corp corporation ltd limited llc plc co company sa ag nv")
# The word right after the victim: it speaks for itself / it might name someone else later
_OWN_VERBS = _words("confirm confirms confirmed disclose discloses disclosed suffers suffered admits "
                    "acknowledges notifies notifying shuts halts")
_OTHER_CUES = _words("says warns reports reveals breach breaches breached hacked hit")
_CUE_FILLER = _words("data customer security cyber user member")
_ACTORS = _words("hackers attackers criminals cybercriminals")
_ACTOR_VERBS = _words("breach breached hacked hit")
_EVENTS = _words("breach cyberattack attack incident hack")
_PEOPLE = _words("users customers accounts employees patients members")
_AFTER_OBJECT = _words("in after via through using with systems network networks servers data")
# "Bank of America confirms", "Acme and Foo disclose": the run is not the whole story
_JOINERS = _words("of and & , for by via from with at in to")
# Often the subject of a breach headline without being the victim
_NOT_VICTIMS = _words("shinyhunters cisa fbi nsa ncsc sec europol interpol us u.s uk eu australia "
                      "canada china france germany india iran israel japan russia ukraine")
# Capitalised in title-case headlines or at the start, but not part of a name
_COMMON = _OWN_VERBS | _OTHER_CUES | _CUE_FILLER | _ACTORS | _EVENTS | _PEOPLE | _AFTER_OBJECT | _words(
    "a an the its it he she they their this that these those of on at by for from to and or as is are was "
    "were be been has have had not no new over than more up down out into during before while amid "
    "accessed access affect affecting affects affected stole stolen steal steals steal exposes exposed "
    "exposing impact impacts impacted impacting disrupts disrupted leak leaks leaked linked claims offline "
    "cyberattacks attacks incidents ransomware phishing malware theft extortion unauthorized "
    "personal private sensitive info information records files details credentials emails "
    "passwords email password names card payment thousands hundreds dozens millions million billion people "
    "individuals clients staff workers students researcher researchers employee owner source advisors residents victims major massive recent third-party "
    "third party vendor supplier provider partner contractor subsidiary giant firm maker operator company "
    "companies business retailer retail bank insurer hospital hospitals clinic university college school "
    "schools airline airport hotel city county state government ministry agency police court service services "
    "platform website site app cloud software tech technology telecom crypto exchange healthcare online "
    "report warning update exclusive breaking ai")

_NAME_TOKEN_RE = re.compile(r"[^\W_][\w.&'’$-]*|[^\w\s]")
_POSSESSIVE_RE = re.compile(r"['’]s?$")


def _company_key(name: str) -> tuple:
    """"Voya Financial, Inc. (VOYA)" -> ("voya", "financial")."""
    name = re.sub(r"\([^()]*\)|/\w+/?\s*$", " ", name)
    words = [w.rstrip(".").lower() for w in _NAME_TOKEN_RE.findall(name) if w[0].isalnum()]
    while len(words) > 1 and words[-1] in _LEGAL_SUFFIXES:
        words.pop()
    return tuple(words)


def _headline_company(title: str) -> tuple:
    """The one company a headline says was breached, or () when that is not clear."""
    raw = _NAME_TOKEN_RE.findall(title[:300])
    tokens = [_POSSESSIVE_RE.sub("", t).rstrip(".-") or t for t in raw]
    low = [t.lower() for t in tokens]
    size = len(tokens)

    def is_name(i: int) -> bool:
        return 0 <= i < size and low[i] not in _COMMON and any(c.isupper() for c in tokens[i])

    def run_back(i: int) -> tuple:
        """The name ending at ``i`` and the word before it."""
        start = i + 1
        while is_name(start - 1):
            start -= 1
        return tokens[start:i + 1], low[start - 1] if start > 0 else ""

    found = set()
    cue = next((i for i, w in enumerate(low) if w in _OWN_VERBS or w in _OTHER_CUES), None)
    if cue is not None and (low[cue] in _OWN_VERBS or not any(map(is_name, range(cue + 1, size)))):
        i = cue - 1
        while i >= 0 and low[i] in _CUE_FILLER:
            i -= 1
        name, before = run_back(i)
        if name and before not in _JOINERS:
            found.add(_company_key(" ".join(name)))

    for i in range(1, size):
        # "Hackers breach Acme, ..." and "Cyberattack on Acme"
        if (low[i] in _ACTOR_VERBS and low[i - 1] in _ACTORS) or (
                low[i] in ("at", "on") and low[i - 1] in _EVENTS):
            end = i + 1
            while is_name(end):
                end += 1
            if end > i + 1 and raw[end - 1] == tokens[end - 1] and (
                    end == size or low[end] in _AFTER_OBJECT or not low[end][0].isalnum()):
                found.add(_company_key(" ".join(tokens[i + 1:end])))
        # "Hackers accessed data of 26 million Acme users"
        if low[i] in _PEOPLE and _ACTORS & set(low[:i]):
            name, _ = run_back(i - 1)
            if name:
                found.add(_company_key(" ".join(name)))

    company = found.pop() if len(found) == 1 else ()
    return () if len(company) == 1 and company[0] in _NOT_VICTIMS else company


def _same_company(a: Dict, b: Dict) -> bool:
    """Equal names, or one name continues the other with words the shorter one's own
    title uses ("financial services giant Voya" / "Voya Financial"). Never on a shared
    first word alone: Delta Dental is not Delta Air Lines."""
    # A Washington title is our own wording: "Washington" in it is no part of the name
    (short, title), (long, _) = sorted(
        ((x["key"], x["item"]["company" if x["item"]["kind"] == "wa" else "title"]) for x in (a, b)),
        key=lambda p: len(p[0]))
    if not short or long[:len(short)] != short:
        return False
    return set(long[len(short):]) <= {w.lower() for w in _NAME_TOKEN_RE.findall(title)}


def merge_duplicates(found: List[Dict]) -> List[Dict]:
    """Fold reports about one company within MERGE_DAYS into the first one listed.

    ``found`` must be sorted strongest source first. Every returned item has an
    ``also`` list of ``{title, link, source, published}``, plus ``record`` if it has one.
    Two SEC filings, two HIBP entries or two Washington notices are separate records and never fold into each other."""
    groups: List[Dict] = []
    for item in found:
        date = _recency(item)
        this = {
            "item": {**item, "also": []},
            "key":  _company_key(item["company"]) if item.get("company") else _headline_company(item["title"]),
            "date": datetime.fromisoformat(date) if date else None,
        }
        for lead in groups:
            if (this["date"] and lead["date"]
                    and abs(this["date"] - lead["date"]) <= timedelta(days=MERGE_DAYS)
                    and (item["kind"] == "news" or item["kind"] != lead["item"]["kind"])
                    and _same_company(lead, this)):
                lead["item"]["also"].append({
                    k: item[k] for k in ("title", "link", "source", "published", "record") if k in item})
                logger.info(f"[breaches] merged {item['title']!r} into {lead['item']['title']!r}")
                break
        else:
            groups.append(this)
    return [g["item"] for g in groups]


def collect_breaches(entries: List[Dict], now: Optional[datetime] = None,
                     wa_notices: Optional[List[Dict]] = None) -> List[Dict]:
    """All disclosures: company filings first, then big leaks, then ``wa_notices`` (from
    :func:`load_wa_notices`), then headlines; newest first within each, duplicates merged. [] when ``breach_disclosures`` is not configured."""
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
    found += wa_notices or []
    found += match_news(entries, cfg)
    found.sort(key=_recency, reverse=True)
    found.sort(key=lambda b: _KIND_ORDER[b["kind"]])
    return merge_duplicates(found)
