"""One small page and one JSON file per CVE: ``docs/cve/<CVE>.html`` / ``.json``.

Every watched CVE has one until it leaves the watchlist. A CVE on the Beat KEV scoreboard
keeps its page, and only those lasting pages go into ``docs/sitemap.xml``.

Everything is rebuilt from this run's data, so the folder needs no history and is
kept out of git. Only an id that ``pulse.cve.norm_cve`` accepts unchanged becomes a file name.
"""
import logging
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Set

from pulse.cve import CVE_PATTERN, norm_cve, valid_cves
from pulse.history import utc_stamp
from pulse.cve_record import add_packages
from pulse.report import (FORENSIC_TRIAGE, KEV_LAST_KNOWN, LISTS_URL, SSVC_LABEL, _badge_key, _claims, _clip, _csp_hash, _CSS,
                          _date_or_unknown, _day, _epss, _epss_label, _epss_level, _esc, _headline_html,
                          _HTML_BADGE, _json_text, _packages, _ssvc, _title, _write, size_of)
from pulse.state import WATCH_CAP
from pulse.urls import safe_url

logger = logging.getLogger(__name__)

KEPT_CAP = 1000          # lasting pages, newest KEV additions first; the publish gate takes 5000 files
MAX_RELATED = 10
MAX_OTHER_SOURCES = 5
MAX_VERSION_LINES = 10
# scripts/validate_artifact.py refuses the whole run if one file is over 256 KB
MAX_PAGE_BYTES = 60_000
MAX_FOLDER_BYTES = 20_000_000    # over this, further pages hold the basic facts only
NOTE = ("This feed watches a CVE for about 14 days after it was last reported. CISA KEV additions "
        "on the Beat KEV scoreboard keep their page. "
        "A CVE that is missing here is not known to be safe.")
_FILE_RE = re.compile(rf"(?:{CVE_PATTERN})\.(?:html|json)")

# The dashboard's colours and base rules, plus the few this page needs
_PAGE_CSS = _CSS.split("/* ── header ── */")[0] + """
main { max-width: 640px; margin: 0 auto; padding: 1.5rem; overflow-wrap: anywhere; }
h1 { font-size: 1.4rem; margin: .75rem 0; }
h2 { font-size: 1rem; margin: 1.5rem 0 .5rem; }
dl { display: grid; grid-template-columns: 8rem 1fr; gap: .5rem 1rem; background: var(--surface);
     border: 1px solid var(--border); border-radius: 8px; padding: 1rem 1.25rem; }
dt, .muted, .host { color: var(--muted); }
.muted, .host { font-size: .8rem; }
ul { list-style: none; display: flex; flex-direction: column; gap: .75rem; }
.note { margin-top: 1.5rem; padding-top: 1rem; border-top: 1px solid var(--border); }
.badge { font-size: .68rem; font-weight: 700; padding: .2rem .5rem; border-radius: 4px; color: #fff;
         background: var(--grey); }
.badge-kev, .epss-red { background: var(--red); }
.badge-zeroday { background: var(--orange); }
.badge-high, .epss-yellow { background: var(--yellow); }
"""
_PAGE_CSP = f"default-src 'none'; style-src {_csp_hash(_PAGE_CSS)}; base-uri 'none'; form-action 'none'"


def kept_entries(scoreboard: Optional[Dict], watched) -> Dict[str, Dict]:
    """CVE -> watchlist-like entry for scoreboard CVEs that are no longer watched."""
    rows = sorted((scoreboard or {}).get("rows") or [], key=lambda r: (r["kev_date_added"], r["cve"]), reverse=True)
    return {r["cve"]: {"in_kev": True, "first_seen": r.get("observed_at"), "last_seen": None}
            for r in rows[:KEPT_CAP] if r["cve"] not in watched}


def _kev(entry: Dict, record: Optional[Dict], catalog_ok: bool) -> Dict:
    """``listed`` is None when unknown. Without a catalog the last known status stands."""
    listed = record is not None if catalog_ok else entry.get("in_kev")
    r = record or {}
    return {
        "listed":     listed,
        "last_known": not catalog_ok and listed is True,     # from an earlier run
        "date_added": _day(r.get("date_added")) or None,
        "due_date":   _day(r.get("due_date")) or None,
        "ransomware": bool(r.get("ransomware")) if record else entry.get("kev_ransomware"),
        "forensic_triage": bool(r.get("forensic_triage")),
        "vendor":     _clip(r.get("vendor"), 100) or None,
        "product":    _clip(r.get("product"), 100) or None,
    }


def other_sources(f: Dict, cve: Optional[str] = None) -> List[str]:
    """Names of the other sources whose reports were merged into ``f`` (about ``cve``)."""
    names = [_clip(s.get("source"), 100) for s in f.get("sources") or []
             if s.get("source") != f.get("source") and (cve is None or cve in (s.get("cve_ids") or []))]
    return [n for n in names if n][:MAX_OTHER_SOURCES]


def _related(f: Dict, cve: str) -> Dict:
    return {
        "title":     _title(f),
        "link":      safe_url(f.get("link")),
        "source":    _clip(f.get("source"), 100),
        "published": _day(f.get("published")) or None,
        "level":     _badge_key(f),
        "exploited_now": bool(f.get("exploited_now")),
        "also_reported_by": other_sources(f, cve),
    }


def _own_facts(cve: str, findings: List[Dict]) -> Dict:
    """``packages`` that name this CVE, plus ``ssvc``, ``exploited_claims`` and packages
    without a CVE from findings about this CVE only: in others they may belong to another one."""
    out: Dict = {}
    for f in findings:
        alone = valid_cves(f.get("cve_ids")) == [cve]
        ours = [p for p in f.get("packages") or [] if isinstance(p, dict) and (p.get("cve") == cve or alone and not p.get("cve"))]
        if ours:
            add_packages(out, ours)
            if f.get("packages_left_out"):
                out["packages_left_out"] = out.get("packages_left_out", 0) + f["packages_left_out"]
        for key in ("ssvc", "exploited_claims"):
            if alone and f.get(key):
                out.setdefault(key, f[key])
    return out


def _bounded(record: Dict, limit: int, site_url: str) -> tuple:
    """``(record, JSON text, page)`` within ``limit`` bytes each: packages go first, then
    findings. What is dropped is counted."""
    r = dict(record)
    while True:
        text, page = _json_text(r), cve_page(r, site_url)
        if max(size_of(text), size_of(page)) <= limit:
            return r, text, page
        for key, count in (("packages", "packages_left_out"), ("findings", "findings_left_out")):
            if r.get(key):
                keep = len(r[key]) // 2
                r[count] = r.get(count, 0) + len(r[key]) - keep
                r[key] = r[key][:keep]
                break
        else:
            return r, text, page


def _beat_kev(row: Optional[Dict], fair: Optional[str]) -> Optional[Dict]:
    """The scoreboard row, hand corrections included: ``result`` in the main count,
    ``fair_result`` in the fairer one (see pulse.scoreboard)."""
    if not row:
        return None
    lead = row.get("lead_days")
    return {
        "result":         row.get("bucket"),
        "fair_result":    fair or row.get("bucket"),
        "kev_date_added": _day(row.get("kev_date_added")) or None,
        "first_signal":   _day(row.get("observed_at")) or None,
        "lead_days":      lead if type(lead) is int else None,
    }


def cve_record(cve: str, entry: Dict, findings: List[Dict], kev_lookup: Optional[Dict],
               row: Optional[Dict], now: datetime, fair: Optional[str] = None) -> Dict:
    """The JSON file for one CVE. No My Stack terms."""
    return {
        "cve":          cve,
        "generated_at": utc_stamp(now),
        "note":         NOTE,
        "kev":          _kev(entry, (kev_lookup or {}).get(cve), kev_lookup is not None),
        "epss":         _epss(entry),
        "first_seen":   _day(entry.get("first_seen")) or None,
        "last_seen":    _day(entry.get("last_seen")) or None,
        "beat_kev":     _beat_kev(row, fair),
        **_own_facts(cve, findings),
        "findings":     [_related(f, cve) for f in findings[:MAX_RELATED]],
    }


def _kev_text(kev: Dict) -> str:
    if kev["listed"] is None:
        return "Unknown: the catalog could not be read"
    if not kev["listed"]:
        return "Not in the KEV catalog"
    if kev["last_known"]:
        return f"{KEV_LAST_KNOWN}. The catalog could not be read in this run"
    parts = ["In the KEV catalog"]
    if kev["date_added"]:
        parts[0] += f" since {kev['date_added']}"
    if kev["due_date"]:
        parts.append(f"due {kev['due_date']}")
    if kev["ransomware"]:
        parts.append("known ransomware use")
    if kev["forensic_triage"]:
        parts.append(FORENSIC_TRIAGE)
    return " · ".join(parts)


def _beat_kev_text(b: Dict) -> str:
    result = b["fair_result"]
    if result == "earlier":
        return f"Reported here {b['lead_days']} day(s) before CISA listed it"
    if result == "same_day_or_late":
        return "Reported here, but not before CISA listed it"
    if result == "same_run":
        return "First reported here in the run that also found it in KEV"
    if result == "not_beatable":
        return "Not counted: the CVE was published on or after its KEV date"
    return "No early signal here before CISA listed it"


def _product(kev: Dict) -> str:
    vendor, product = kev["vendor"] or "", kev["product"] or ""
    # "ServiceNow" + "ServiceNow AI Platform" says the name twice
    return product if vendor and product.lower().startswith(vendor.lower()) else f"{vendor} {product}".strip()


def _head(r: Dict, product: str, site_url: str) -> str:
    """Title, description and address for search results and link previews."""
    title = f'{r["cve"]}{f": {product}" if product else ""}'
    about = f'{title}. {_kev_text(r["kev"])}. {_epss_label(r)}.'
    if r["beat_kev"]:
        about += f' {_beat_kev_text(r["beat_kev"])}.'
    title, about, url = _esc(title), _esc(about), _esc(f'{site_url}cve/{r["cve"]}.html')
    return (f'<title>{title} · Zero Day Pulse</title>\n<meta name="description" content="{about}">\n'
            f'<link rel="canonical" href="{url}">\n<meta property="og:type" content="article">\n'
            f'<meta property="og:site_name" content="Zero Day Pulse">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{about}">')


def write_sitemap(docs_dir, cves, site_url: str) -> None:
    site = _esc(site_url)
    urls = [site] + [f"{site}cve/{c}.html" for c in sorted(cves, reverse=True)]
    _write(Path(docs_dir) / "sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")


def cve_page(r: Dict, site_url: str) -> str:
    cve, kev = r["cve"], r["kev"]   # cve passed norm_cve
    rows = [("KEV", _esc(_kev_text(kev)))]
    product = _product(kev)
    if product:
        rows.append(("Product", _esc(product)))
    rows.append(("EPSS", f'<span class="badge epss-{_epss_level(r)}">{_esc(_epss_label(r))}</span>'))
    versions = _packages(r, MAX_VERSION_LINES)
    if versions:
        rows.append(("Versions", '<div class="muted">Affected / fixed. Check your version.</div>'
                     + "".join(f"<div>{_esc(v)}</div>" for v in versions)))
    if _ssvc(r):
        rows.append((SSVC_LABEL, _esc(_ssvc(r))))
    if _claims(r):
        rows.append(("Exploited per", _esc(", ".join(_claims(r)))
                     + f' <a class="muted" href="{LISTS_URL}" target="_blank" rel="noopener noreferrer">via CIRCL</a>'))
    rows.append(("First seen here", r["first_seen"] or "unknown"))
    rows.append(("Last reported", r["last_seen"] or "unknown"))
    if r["beat_kev"]:
        rows.append(("Beat KEV", _esc(_beat_kev_text(r["beat_kev"]))))
    facts = "".join(f"<dt>{k}</dt><dd>{v}</dd>\n" for k, v in rows)
    items = "".join(
        f'<li>{_HTML_BADGE[f["level"]][0]} {_headline_html(f["link"], f["title"])}'
        f'<div class="muted">{_esc(", ".join([f["source"], *f["also_reported_by"]]))} · {_date_or_unknown(f)}</div></li>\n' for f in r["findings"])
    if r.get("findings_left_out"):
        items += f'<li class="muted">{r["findings_left_out"]} more not shown</li>\n'
    related = f"<ul>\n{items}</ul>" if items else '<p class="muted">None in the latest run.</p>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta http-equiv="Content-Security-Policy" content="{_PAGE_CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
{_head(r, product, site_url)}
<style>{_PAGE_CSS}</style>
</head>
<body>
<main>
<a href="../index.html">← Zero Day Pulse</a>
<h1>{cve}</h1>
<dl>
{facts}</dl>
<h2>Findings in the latest run</h2>
{related}
<p class="muted note">{_esc(NOTE)}</p>
<p class="muted">Data as of {r["generated_at"]} · <a href="{cve}.json">JSON</a> ·
<a href="https://nvd.nist.gov/vuln/detail/{cve}" target="_blank" rel="noopener noreferrer">NVD</a></p>
</main>
</body>
</html>
"""


def write_cve_pages(docs_dir, cves: Dict[str, Dict], findings: List[Dict], kev_lookup: Optional[Dict],
                    scoreboard: Optional[Dict], now: Optional[datetime] = None,
                    kept: Optional[Dict[str, Dict]] = None) -> Set[str]:
    """Write a page and JSON per CVE in ``cves`` (watched, then kept) and remove the others.
    The sitemap lists the scoreboard's CVEs, whose pages stay.
    Returns the CVEs that have a page. One that fails is logged and has none."""
    from pulse.syndication import load_site     # imports this module
    now, site_url = now or datetime.now(timezone.utc), load_site().url
    rows = {r.get("cve"): r for r in (scoreboard or {}).get("rows") or []}
    fair = (scoreboard or {}).get("fair_buckets") or {}
    by_cve: Dict[str, List[Dict]] = {}
    for f in findings:
        for cve in dict.fromkeys(f.get("cve_ids") or []):
            by_cve.setdefault(cve, []).append(f)

    folder = Path(docs_dir) / "cve"
    folder.mkdir(parents=True, exist_ok=True)
    done: Set[str] = set()
    used = 0
    watched = [c for c in sorted(cves, reverse=True) if norm_cve(c) == c and c not in (kept or {})][:WATCH_CAP]
    for cve in watched + [c for c in kept or {} if norm_cve(c) == c]:
        try:
            record = cve_record(cve, (kept or {}).get(cve) or cves[cve], by_cve.get(cve, []), kev_lookup, rows.get(cve), now, fair.get(cve))
            _, text, page = _bounded(record, MAX_PAGE_BYTES if used < MAX_FOLDER_BYTES else 0, site_url)
            used += size_of(text) + size_of(page)
            _write(folder / f"{cve}.json", text)
            _write(folder / f"{cve}.html", page)
            done.add(cve)
        except Exception as e:
            logger.warning(f"[pages] {cve} skipped: {e}")
    for p in folder.iterdir():
        if _FILE_RE.fullmatch(p.name) and p.stem not in done and not p.is_dir():
            p.unlink()
    try:
        if done & set(rows):
            write_sitemap(docs_dir, done & set(rows), site_url)
    except Exception as e:
        logger.warning(f"[pages] sitemap skipped: {e}")
    logger.info(f"[pages] {len(done)} CVE page(s) -> {folder}")
    return done
