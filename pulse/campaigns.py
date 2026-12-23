"""Threat context: curated notes on a tool, actor or campaign, plus its headlines.

Configured under ``campaigns`` in config/feeds.yaml. Each entry has aliases, a
short sourced blurb with a ``review_by`` date, and links. Matching runs on raw
entries, before the survival gate, because most of these stories carry no CVE.

Context only. It lists headlines and sets ``campaigns`` (a list of names) on
matching entries so their cards can say "mentions X". It never changes the gate,
the zero-day label, the watchlist or the Beat KEV scoreboard, and a mention does
not mean the CVE on that card was exploited with the tool.
"""
import logging
from datetime import date, datetime, timezone
from typing import Dict, List, Optional

from pulse.breaches import _one_line, _positive_int, _recency, _terms_re
from pulse.feeds import load_config
from pulse.urls import safe_url

logger = logging.getLogger(__name__)

DEFAULT_MAX_HEADLINES = 10


def _as_date(value) -> Optional[date]:
    """ISO date from a string or from YAML's own date type; None if unusable."""
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        return None


def _current_blurb(cfg: Dict, name: str, today: date) -> str:
    """The blurb, or "" once ``review_by`` has passed (or is missing/unreadable):
    stale threat intel is worse than none, so it must not depend on someone remembering."""
    blurb = _one_line(cfg.get("blurb") or "")
    if not blurb:
        return ""
    review_by = _as_date(cfg.get("review_by"))
    if review_by is None or today > review_by:
        logger.warning(f"[campaigns] {name}: blurb hidden, review_by is {cfg.get('review_by') or 'missing'}. "
                       "Re-check it and move the date in config/feeds.yaml")
        return ""
    return blurb


def _build(cfg: Dict, entries: List[Dict], today: date) -> Optional[Dict]:
    name = _one_line(cfg.get("name") or "")
    aliases = _terms_re(cfg.get("aliases"))
    if not name or aliases is None:
        raise ValueError("needs a name and a non-empty aliases list")
    exclude = _terms_re(cfg.get("exclude_terms"))

    headlines, seen = [], set()
    for e in entries:
        title = _one_line(e.get("title") or "")
        text = f"{title}\n{e.get('summary') or ''}"
        if not aliases.search(text) or (exclude and exclude.search(text)):
            continue
        tags = e.setdefault("campaigns", [])
        if name not in tags:
            tags.append(name)
        if title.lower() in seen:
            continue
        seen.add(title.lower())
        headlines.append({"title": title, "link": e.get("link") or "",
                          "published": e.get("published") or "", "source": e.get("source") or ""})
    headlines.sort(key=_recency, reverse=True)

    blurb = _current_blurb(cfg, name, today)
    if not blurb and not headlines:
        return None
    links = [{"title": _one_line(l.get("title") or l["url"]), "url": l["url"]}
             for l in cfg.get("links") or [] if isinstance(l, dict) and safe_url(l.get("url"))]
    as_of = _as_date(cfg.get("as_of"))
    return {
        "name":      name,
        "blurb":     blurb,
        "as_of":     as_of.isoformat() if blurb and as_of else "",
        "links":     links if blurb else [],
        "headlines": headlines[:_positive_int(cfg.get("max_headlines"), DEFAULT_MAX_HEADLINES)],
    }


def collect_campaigns(entries: List[Dict], now: Optional[datetime] = None) -> List[Dict]:
    """Threat-context blocks in config order; tags matching ``entries`` in place.
    One broken config entry is logged and skipped. [] when not configured."""
    configured = (load_config() or {}).get("campaigns")
    if not isinstance(configured, list):
        return []
    today = (now or datetime.now(timezone.utc)).date()
    out = []
    for cfg in configured:
        try:
            block = _build(cfg, entries, today)
        except Exception as e:
            logger.warning(f"[campaigns] skipped a bad config entry: {e}")
            continue
        if block:
            logger.info(f"[campaigns] {block['name']}: {len(block['headlines'])} headline(s)")
            out.append(block)
    return out
