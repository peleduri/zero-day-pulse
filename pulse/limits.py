"""Per-source limits, so one feed (broken or hostile) cannot crowd out the rest.

The numbers are far above real volumes seen up to December 2026: at most 100
entries per run (one page of GitHub advisories), 51 CVEs in one report, and 11
Beat KEV signals from one source in a month.
"""
import logging
from collections import Counter
from typing import Callable, Dict, Iterable, List, Set

logger = logging.getLogger(__name__)

MAX_ENTRIES_PER_SOURCE = 300          # entries read from one source per run
MAX_FIELD_LEN = {"title": 1000, "id": 2000, "published": 100}
MAX_LINK_LEN = 2000                   # a longer link is dropped: cutting it would change where it goes
MAX_NEW_CVES_PER_SOURCE = 200         # CVEs one source can add to the watchlist per run
MAX_NEW_SIGNALS_PER_SOURCE = 20       # Beat KEV signals per source per run ...
MAX_SIGNALS_PER_SOURCE_30D = 100      # ... and per rolling 30 days


def _bound_fields(e: Dict) -> None:
    """Cut oversized text in place, so one entry cannot make the report too big to publish."""
    for key, limit in MAX_FIELD_LEN.items():
        if isinstance(e.get(key), str):
            e[key] = e[key][:limit]
    if isinstance(e.get("link"), str) and len(e["link"]) > MAX_LINK_LEN:
        e["link"] = ""


def cap_entries(entries: List[Dict], cap: int = MAX_ENTRIES_PER_SOURCE) -> List[Dict]:
    """The first ``cap`` entries of each source, in feed order (normally newest
    first). KEV catalog entries are never dropped."""
    seen: Counter = Counter()
    kept = []
    for e in entries:
        if not e.get("is_kev"):
            src = str(e.get("source") or "")
            seen[src] += 1
            if seen[src] > cap:
                continue
        _bound_fields(e)
        kept.append(e)
    for src, n in seen.items():
        if n > cap:
            logger.warning(f"[{src}] {n} entries in one run: only the first {cap} are used")
    return kept


def fair_keep(keys: Iterable[str], cap: int, sources_of: Callable[[str], Iterable[str]],
              newest: Callable) -> Set[str]:
    """Choose ``cap`` of ``keys``, taking each source's newest in turn.

    A source over its share loses its own oldest keys before any other source
    loses one. A key cited by several sources keeps its best place.
    """
    order = sorted(keys, key=newest, reverse=True)
    count: Counter = Counter()
    rank: Dict[str, int] = {}
    for k in order:
        places = []
        for s in set(sources_of(k)) or {""}:
            places.append(count[s])
            count[s] += 1
        rank[k] = min(places)
    return set(sorted(order, key=rank.__getitem__)[:cap])
