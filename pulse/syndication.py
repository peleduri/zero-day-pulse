"""Atom feeds for readers, Slack and Teams: ``docs/feeds/{findings,changes,breaches}.xml``.

Readers decide what is new by entry id or by date, so both are fixed when an entry is
first listed: ``updated`` is the time of that run, not the article's own date (an older
article found later would be skipped). ``findings.xml`` and ``breaches.xml`` read their
own previous file back to know what was listed before; ``changes.xml`` comes from the
change history. If a previous file is lost, entries get their original date where it is
known, so subscribers are not told again. The public address and the id prefix come from
``site`` in config/feeds.yaml.

Titles and summaries are plain text. "<" and ">" become "‹" and "›", because some
readers and chat connectors treat even plain text as HTML.
"""
import hashlib
import logging
import re
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Dict, Iterable, List, NamedTuple, Optional
from urllib.parse import quote

import defusedxml.ElementTree as ET

from pulse.cve import valid_cves
from pulse.exploited import says_exploited
from pulse.feeds import load_config
from pulse.history import breach_event, find_breach, utc_stamp
from pulse.limits import fair_keep
from pulse.pages import other_sources
from pulse.report import KEV_LAST_KNOWN, _change_text, _claims, _clip, _date_or_unknown, _day, _epss_label, _esc, _packages, _title, _write, size_of
from pulse.scoreboard import MAX_SIGNAL_CVES, _parse_ts
from pulse.urls import link_host, safe_url

logger = logging.getLogger(__name__)

DEFAULT_URL = "https://peleduri.github.io/zero-day-pulse/"
DEFAULT_TAG = "tag:peleduri.github.io,2026:zero-day-pulse/"
ENTRY_CAP = 500          # room for KEEP_DAYS of entries: one pushed out early would be announced again
MAX_NEW_PER_RUN = 25     # the rest follow in the next runs
MAX_PER_SOURCE = 25      # current entries one source may hold, so it cannot fill a feed
KEEP_DAYS = 30
MAX_LINK_LEN = 2500      # escaped
MAX_FEED_BYTES = 4_500_000   # scripts/validate_artifact.py refuses the whole run over 5 MB
_ATOM = "{http://www.w3.org/2005/Atom}"
_TAG_RE = re.compile(r"tag:[A-Za-z0-9.@-]+,[0-9]{4}(?:-[0-9]{2}){0,2}:[A-Za-z0-9._~/-]+")


class Site(NamedTuple):
    url: str = DEFAULT_URL
    tag: str = DEFAULT_TAG    # every id starts with it


def load_site() -> Site:
    """``site`` from config/feeds.yaml; a missing or invalid value means its default."""
    try:
        cfg = (load_config() or {}).get("site") or {}
        url, tag = safe_url(cfg.get("url", DEFAULT_URL)), str(cfg.get("feed_tag", DEFAULT_TAG))
    except Exception as e:
        logger.warning(f"[feeds] site settings unreadable ({e}); using the defaults")
        return Site()
    if not url:
        logger.warning("[feeds] site.url is not an http(s) address; using the default")
    if not _TAG_RE.fullmatch(tag):
        logger.warning("[feeds] site.feed_tag is not a tag: URI; using the default")
        tag = DEFAULT_TAG
    return Site((url or DEFAULT_URL).rstrip("/") + "/", tag.rstrip("/") + "/")


# ── Atom ──────────────────────────────────────────────────────────────────────

def _x(text, limit: int = 400) -> str:
    """External text as escaped, tag-free XML text."""
    text = _clip(text, limit).replace("<", "‹").replace(">", "›")
    return _esc(text.replace("\ufffe", "").replace("\uffff", ""))   # not allowed in XML


_NOT_URI_RE = re.compile(r"%(?![0-9A-Fa-f]{2})|[^A-Za-z0-9._~:/?@!$&'()*+,;=%-]")


def _uri(url: str) -> str:
    """A link from ``safe_url`` as a valid URI: whatever is not allowed after the host is
    percent-encoded. Applying it twice changes nothing. "" if that makes it too long."""
    host, path = re.fullmatch(r"(\w+://[^/?#]*)(.*)", url, re.DOTALL).groups()
    path, hash_sign, fragment = path.partition("#")
    path, fragment = (_NOT_URI_RE.sub(lambda m: quote(m[0], safe="", errors="replace"), s) for s in (path, fragment))
    out = host + path + hash_sign + fragment
    return out if len(_esc(out)) <= MAX_LINK_LEN else ""


def _entry_xml(e: Dict, site: Site) -> str:
    return (f'<entry>\n<id>{site.tag}{_x(e["id"])}</id>\n<title type="text">{_x(e["title"])}</title>\n'
            f'<link rel="alternate" href="{_esc(_uri(safe_url(e["link"]) or site.url) or site.url)}"/>\n'
            f'<published>{e["date"]}</published>\n<updated>{e["date"]}</updated>\n'
            f'<summary type="text">{_x(e["summary"])}</summary>\n</entry>\n')


def atom(name: str, title: str, entries: List[Dict], now: datetime, site: Site) -> str:
    """Entries are ``{id, title, link, date, summary}``: ``id`` without the site's tag,
    ``date`` from ``utc_stamp``."""
    updated = max((e["date"] for e in entries), default=utc_stamp(now))
    return ('<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
            f'<id>{site.tag}{name}</id>\n<title type="text">{_x(title)}</title>\n<updated>{updated}</updated>\n'
            '<author><name>Zero Day Pulse</name></author>\n'
            f'<link rel="self" type="application/atom+xml" href="{_esc(site.url)}feeds/{name}.xml"/>\n'
            f'<link rel="alternate" type="text/html" href="{_esc(site.url)}"/>\n'
            + "".join(_entry_xml(e, site) for e in entries) + '</feed>\n')


def read_entries(path: Path, site: Site) -> Optional[List[Dict]]:
    """Entries of a feed written by an earlier run; None if there is no readable file."""
    if not path.exists():
        return None
    try:
        root = ET.fromstring(path.read_bytes())
    except Exception as e:
        logger.warning(f"[feeds] {path} is unreadable ({e}); starting it again")
        return None
    out = []
    for node in root.findall(f"{_ATOM}entry"):
        link = node.find(f"{_ATOM}link")
        e = {k: node.findtext(f"{_ATOM}{k}") or "" for k in ("id", "title", "summary")}
        when = _parse_ts(node.findtext(f"{_ATOM}updated"))
        if e["id"].startswith(site.tag) and when:
            out.append({**e, "id": e["id"][len(site.tag):], "date": utc_stamp(when),
                        "link": link.get("href", "") if link is not None else ""})
    return out


def merge(previous: Optional[List[Dict]], current: Iterable[Dict], now: datetime) -> List[Dict]:
    """Newest-first entries: the previous ones unchanged, plus ``current`` ones not listed
    yet, dated now.

    An entry that is still current is never dropped, or the next run would list it as
    new. Places for new entries are shared fairly between their sources. With no previous
    file, ``current`` entries keep their ``since`` date if known.
    """
    by_id = {}
    for e in current:
        by_id.setdefault(e["id"], e)
    listed = {e["id"]: e for e in previous or []}
    still = [e for i, e in listed.items() if i in by_id]
    cutoff = utc_stamp(now - timedelta(days=KEEP_DAYS))
    older = sorted((e for i, e in listed.items() if i not in by_id and e["date"] >= cutoff),
                   key=lambda e: e["date"], reverse=True)

    held = Counter(by_id[e["id"]].get("source") for e in still)
    new = {}
    for i, e in by_id.items():
        if i not in listed:
            held[e.get("source")] += 1
            if held[e.get("source")] <= MAX_PER_SOURCE:
                new[i] = e
    room = max(0, ENTRY_CAP - len(still))
    if previous is not None:
        room = min(room, MAX_NEW_PER_RUN)
    order = {i: n for n, i in enumerate(new)}    # most important first
    chosen = fair_keep(new, room, lambda i: [new[i].get("source") or ""], lambda i: -order[i])
    left = len(by_id) - len(still) - len(chosen)
    if left:
        logger.info(f"[feeds] {left} new entr(ies) left for a later run")
    dated = []
    for e in (new[i] for i in new if i in chosen):
        since = _parse_ts(e.get("since")) if previous is None else None
        dated.append({**e, "date": utc_stamp(min(since, now) if since else now)})

    kept = still + dated
    kept += older[:max(0, ENTRY_CAP - len(kept))]
    return sorted(kept, key=lambda e: e["date"], reverse=True)


# ── what goes in ──────────────────────────────────────────────────────────────

def _source_line(item: Dict, others: Iterable[str] = ()) -> str:
    host = link_host(safe_url(item.get("link")))
    line = f"Source: {_clip(item.get('source'), 100) or 'unknown'}" + (f" ({host})" if host else "")
    others = [n for n in dict.fromkeys(others) if n]
    return line + (f" · also: {', '.join(others[:3])}" if others else "")


def _reason(f: Dict) -> str:
    """Why a finding that is not in KEV counts as exploited."""
    if f.get("kev_last_known"):
        return f"{KEV_LAST_KNOWN}. The catalog could not be read in this run"
    if says_exploited(f):
        return "Reported as exploited"
    if (f.get("ssvc") or {}).get("exploitation") == "active":
        return "Marked as actively exploited by CISA"
    if _claims(f):
        return f"Exploited according to {', '.join(_claims(f))}"
    return "Reported as exploited"      # by a copy merged into it


def finding_entries(findings: List[Dict], kev_lookup: Optional[Dict], cves: Dict[str, Dict]) -> List[Dict]:
    """``exploited_now`` items only (see pulse.exploited): one entry per exploited CVE, or
    per article when it is not known which CVE it is about. New advisories, and zero-days
    nobody reports as exploited, stay on the dashboard.

    A CVE that is not in KEV gets its own entry only if the finding is about it alone, or
    if the text itself reports exploitation and names at most two."""
    out = []
    for f in findings:
        if not f.get("exploited_now"):
            continue
        ids = valid_cves(f.get("cve_ids"))
        if kev_lookup is None:      # catalog down: what the state file says, so no id changes
            kev = [c for c in ids if (cves.get(c) or {}).get("in_kev") is True]
        else:
            kev = [c for c in ids if c in kev_lookup]
        # in_kev alone also sets exploited_now, so ask the wording about the others
        clear = len(ids) == 1 or (len(ids) <= MAX_SIGNAL_CVES and says_exploited(f))
        named = kev + [c for c in ids if clear and c not in kev]
        title = _title(f)
        base = {"link": f.get("link"), "source": str(f.get("source") or "")}
        own = {c: {"packages": [p for p in f.get("packages") or [] if p.get("cve") == c or len(ids) == 1]} for c in ids}
        for cve in named:
            due = _day((kev_lookup or {}).get(cve, {}).get("due_date"))
            facts = [_reason(f) if cve not in kev else KEV_LAST_KNOWN if kev_lookup is None
                     else "In CISA KEV" + (f", due {due}" if due else "")]
            facts += [_epss_label(cves.get(cve) or {}), *[_clip(v, 150) for v in _packages(own[cve], 1)[:1]],
                      _source_line(f, other_sources(f, cve))]
            out.append({**base, "id": f"finding/{cve}", "summary": " · ".join(facts),
                        "title": f"[{'KEV' if cve in kev else 'Exploited'}] " + (title if cve in title else f"{cve}: {title}"),
                        "since": (cves.get(cve) or {}).get("first_seen")})
        if not named:
            key = hashlib.sha256((safe_url(f.get("link")) or title.lower()).encode("utf-8", "replace")).hexdigest()
            out.append({**base, "id": f"finding/{key[:16]}", "title": f"[Exploited] {title}",
                        "summary": f"{_reason(f)} · {_source_line(f, other_sources(f))}", "since": f.get("published")})
    return out


def breach_entries(breaches: List[Dict], events: List[Dict]) -> List[Dict]:
    """The history knows a breach by every report merged into it, so its id is used:
    another report taking the lead must not make a new entry."""
    out = []
    for b in breaches:
        event = breach_event(b)
        others = [_clip(a.get("source"), 100) for a in b.get("also") or []]
        out.append({
            "id": f"breach/{(find_breach(events, event) or event)['id']}", "title": _title(b),
            "link": b.get("link"), "source": str(b.get("source") or ""), "since": b.get("published"),
            "summary": " · ".join(p for p in (_clip(b.get("detail")), _source_line(b, others),
                                              _date_or_unknown(b)) if p)})
    return out


def change_entries(events: List[Dict]) -> List[Dict]:
    """The newest history events, except breaches (they have their own feed) and My Stack
    hits (they matter to the owner only and would outnumber the rest). They link to NVD: our own CVE pages are removed
    before these entries expire."""
    out = []
    for e in reversed(events):
        if e["kind"] in ("breach_listed", "new_stack_hit"):
            continue
        cve = e["cve"]
        when = "".join(ch for ch in e["date"] if ch.isalnum())
        out.append({"id": f"change/{e['kind']}/{cve}/{when}", "title": _change_text(e)[1], "date": e["date"],
                    "summary": "Changed on the Zero Day Pulse watchlist.",
                    "link": f"https://nvd.nist.gov/vuln/detail/{cve}"})
    return out[:ENTRY_CAP]


def write_feeds(docs_dir, findings: List[Dict], breaches: List[Dict], history: Optional[List[Dict]],
                kev_lookup: Optional[Dict], cves: Dict[str, Dict],
                now: Optional[datetime] = None) -> List[str]:
    """Write the three feeds; each fails on its own and then keeps its previous file.
    ``history`` of None means the change history failed this run. Returns names written."""
    now, site = now or datetime.now(timezone.utc), load_site()
    folder = Path(docs_dir) / "feeds"
    folder.mkdir(parents=True, exist_ok=True)

    def merged(name, entries):
        return merge(read_entries(folder / f"{name}.xml", site), entries, now)

    feeds = {
        "findings": ("exploited vulnerabilities",
                     lambda: merged("findings", finding_entries(findings, kev_lookup, cves))),
        "breaches": ("breach disclosures", lambda: merged("breaches", breach_entries(breaches, history or []))),
    }
    if history is not None:
        feeds["changes"] = ("changes", lambda: change_entries(history))
    done = []
    for name, (title, entries) in feeds.items():
        try:
            listed = entries()
            text = atom(name, f"Zero Day Pulse: {title}", listed, now, site)
            while size_of(text) > MAX_FEED_BYTES and listed:       # newest first
                listed = listed[:len(listed) * 9 // 10]
                text = atom(name, f"Zero Day Pulse: {title}", listed, now, site)
            _write(folder / f"{name}.xml", text)
            done.append(name)
        except Exception as e:
            logger.warning(f"[feeds] {name}.xml not updated: {e}")
    return done
