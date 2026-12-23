#!/usr/bin/env python3
import argparse
import logging
import sys
from datetime import datetime, timezone
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s — %(message)s",
    stream=sys.stderr,
)
logger = logging.getLogger("zero-day-pulse")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Zero Day Pulse — public security vulnerability monitor"
    )
    parser.add_argument(
        "--lookback-hours", type=int, default=None,
        help="Collect entries published within this many hours "
             "(default: automatic, back to the last covering run; 24 to 168)",
    )
    parser.add_argument(
        "--output-dir", default="reports",
        help="Directory to write reports into (default: reports)",
    )
    parser.add_argument(
        "--state-file", default=None,
        help="Watchlist state file for 'what changed' alerts "
             "(default: $PULSE_STATE_PATH or state/last_run.json)",
    )
    parser.add_argument(
        "--signals-file", default=None,
        help="Beat KEV first-signal state "
             "(default: $PULSE_SIGNALS_PATH or state/first_signal.json)",
    )
    parser.add_argument(
        "--scoreboard-file", default=None,
        help="Beat KEV scoreboard rows "
             "(default: $PULSE_SCOREBOARD_PATH or state/kev_scoreboard.jsonl)",
    )
    parser.add_argument(
        "--health-file", default=None,
        help="Feed health state "
             "(default: $PULSE_HEALTH_PATH or state/feed_health.json)",
    )
    parser.add_argument(
        "--history-file", default=None,
        help="30-day change history "
             "(default: $PULSE_HISTORY_PATH or state/history.jsonl)",
    )
    args = parser.parse_args(argv)

    # Lazy imports so errors surface clearly
    from pulse.feeds  import collect_all_feeds, load_config
    from pulse.exploited_lists import CLAIMS_NAME, annotate_claims, count_claims, load_claims, update_seen
    from pulse.intel  import load_kev_catalog, fetch_epss, annotate_kev, annotate_epss
    from pulse.filter import (attach_cve_ids, filter_zero_days, sort_findings,
                              load_my_stack, annotate_stack)
    from pulse.cve_record import CveRecords, annotate_records
    from pulse.exploited import annotate_exploited_now, annotate_last_known_kev, link_headlines
    from pulse.limits import cap_entries
    from pulse.report import save_reports
    from pulse.state  import load_state, save_state, diff_state, watched_cves, current_run_id
    from pulse.state  import auto_lookback_hours, advance_coverage

    # One KEV catalog download per run: feeds "new KEV additions" + the CVE lookup.
    kev_catalog = load_kev_catalog()
    kev_records, kev_lookup = kev_catalog if kev_catalog is not None else (None, None)

    # Rolling watchlist from the last run (None = baseline: no state file, or corrupt).
    state = load_state(args.state_file)
    watchlist = watched_cves(state)

    started = datetime.now(timezone.utc)
    automatic = args.lookback_hours is None
    lookback = auto_lookback_hours(state, started) if automatic else args.lookback_hours
    logger.info(f"Starting Zero Day Pulse  lookback={lookback}h ({'automatic' if automatic else 'explicit'})")

    feed_results = {}
    entries = collect_all_feeds(lookback_hours=lookback, kev_records=kev_records,
                                results=feed_results)

    # EU exploited list: one request, {} when switched off or down.
    claims = {}
    try:
        claims = load_claims(load_config(), feed_results)
    except Exception as e:
        logger.warning(f"[EU exploited list] skipped: {e}")

    # Washington State breach notices: one request, [] when switched off or down.
    wa_notices = []
    try:
        from pulse.breaches import load_wa_notices
        wa_notices = load_wa_notices(load_config(), feed_results)
    except Exception as e:
        logger.warning(f"[Washington notices] skipped: {e}")

    # Malicious packages: their own section, never findings (no CVE). Before the health
    # record, so that a dead source shows up there. Never fatal.
    malware = None
    try:
        from pulse.malware import collect_malware
        malware = collect_malware(feed_results)
    except Exception as e:
        logger.warning(f"[malicious packages] skipped: {e}")

    # Feed health: a dead feed otherwise looks like a quiet one. Never fatal.
    failing_feeds = []
    try:
        from pulse.health import record_health
        failing_feeds = record_health(feed_results, args.output_dir, args.health_file)
    except Exception as e:
        logger.warning(f"[health] skipped: {e}")

    if not entries:
        logger.error("No entries collected — check network connectivity")
        return 1
    entries = cap_entries(entries)
    covered = advance_coverage(state, started, datetime.now(timezone.utc), lookback, entries)

    # Pre-gate: CVE ids for every entry, then KEV lookup so old KEV CVEs pass the gate.
    attach_cve_ids(entries)
    annotate_kev(entries, kev_lookup)
    if kev_lookup is None:
        annotate_last_known_kev(entries, (state or {}).get("cves") or {})
    annotate_claims(entries, claims)

    # Shared by Beat KEV and the findings: one limit on CVE record lookups per run.
    records = CveRecords()

    # Beat KEV: signals come from EVERY entry, before dedup drops repeat copies.
    # Never fatal — a scoreboard failure only loses the panel for this run.
    scoreboard = None
    try:
        from pulse.scoreboard import run_scoreboard
        scoreboard = run_scoreboard(entries, kev_records, kev_lookup,
                                    signals_file=args.signals_file,
                                    scoreboard_file=args.scoreboard_file,
                                    records=records)
    except Exception as e:
        logger.warning(f"[scoreboard] skipped: {e}")

    # What the EU list had before CISA: its own state file and its own count. Never fatal.
    try:
        from pulse.scoreboard import signals_path
        seen = update_seen(str(Path(signals_path(args.signals_file)).with_name(CLAIMS_NAME)),
                           claims, kev_lookup, started)
        if scoreboard:
            scoreboard["catalogue_claims"] = count_claims(seen, scoreboard, started)
    except Exception as e:
        logger.warning(f"[EU exploited list] not counted: {e}")

    # Who got hacked: separate from findings (no CVEs). Never fatal.
    breaches = []
    try:
        from pulse.breaches import collect_breaches
        breaches = collect_breaches(entries, wa_notices=wa_notices)
    except Exception as e:
        logger.warning(f"[breaches] skipped: {e}")

    # Threat context: tags entries that mention a tracked tool/actor. Never fatal.
    campaigns = []
    try:
        from pulse.campaigns import collect_campaigns
        campaigns = collect_campaigns(entries)
    except Exception as e:
        logger.warning(f"[campaigns] skipped: {e}")

    findings = filter_zero_days(entries)
    logger.info(f"Findings after filter: {len(findings)}")

    # ONE EPSS fetch covers this run's CVEs and the whole watchlist:
    # at most ceil((1000 + new CVEs) / 100) requests.
    epss = fetch_epss([c for f in findings for c in f.get("cve_ids") or []] + watchlist)
    annotate_epss(findings, epss)
    findings = sort_findings(findings)
    try:
        annotate_records(findings, records)
    except Exception as e:
        logger.warning(f"[cve record] skipped: {e}")
    # Sort again: CISA's SSVC can move a finding into "exploited now".
    findings = sort_findings(annotate_exploited_now(findings))
    try:
        link_headlines(findings, kev_records)
    except Exception as e:
        logger.warning(f"[possible KEV] skipped: {e}")

    my_stack = load_my_stack()
    annotate_stack(findings, my_stack)

    run_id = current_run_id()
    new_state, changes = diff_state(state, findings, kev_lookup, epss, my_stack, run_id=run_id,
                                    covered=covered)

    docs_dir = Path(args.output_dir).parent / "docs"

    # 30-day change history. Never fatal.
    history = None
    try:
        from pulse.history import record_history, straight_to_kev
        history = record_history(changes + straight_to_kev(state, new_state, kev_lookup), breaches, run_id, docs_dir, args.history_file)
    except Exception as e:
        logger.warning(f"[history] skipped: {e}")

    # One page per watched or scoreboard CVE; the dashboard links only to those written. Never fatal.
    cve_pages = set()
    try:
        from pulse.pages import kept_entries, write_cve_pages
        kept = kept_entries(scoreboard, new_state["cves"])
        # Its own request: a failure here must not cost the findings their scores.
        for cve, score in (fetch_epss(kept) or {}).items():
            kept[cve]["epss"] = score["epss"]
        cve_pages = write_cve_pages(docs_dir, new_state["cves"], findings, kev_lookup, scoreboard, kept=kept)
    except Exception as e:
        logger.warning(f"[pages] skipped: {e}")

    paths = save_reports(findings, args.output_dir, my_stack=my_stack, changes=changes, run_id=run_id,
                         scoreboard=scoreboard, breaches=breaches,
                         campaigns=campaigns, cve_pages=cve_pages, kev_read=kev_lookup is not None,
                         malware=malware)

    # Atom feeds. Never fatal.
    try:
        from pulse.syndication import write_feeds
        write_feeds(docs_dir, findings, breaches, history, kev_lookup, new_state["cves"])
    except Exception as e:
        logger.warning(f"[feeds] skipped: {e}")

    # Agent file: the same results without any feed text. Reads docs/history.json, so it
    # comes after the change history. Logs its own failures.
    from pulse.agent_file import write_agent_files
    write_agent_files(docs_dir, findings, state=new_state, changes=changes,
                      scoreboard=scoreboard, breaches=breaches, kev_lookup=kev_lookup, epss=epss,
                      failing_feeds=failing_feeds, run_id=run_id)

    # State last: if anything above failed, the next run still diffs against the previous state.
    state_file = save_state(new_state, args.state_file)

    kev = sum(1 for f in findings if f.get("in_kev") or f.get("is_kev"))
    exploited = sum(1 for f in findings if f.get("exploited_now"))
    zd  = sum(1 for f in findings if f.get("is_zero_day") and not (f.get("in_kev") or f.get("is_kev")))

    print(f"\nZero Day Pulse complete")
    print(f"  Total findings : {len(findings)}")
    print(f"  Exploited now  : {exploited}")
    print(f"  CISA KEV       : {kev}")
    print(f"  Zero-days      : {zd}")
    print(f"  Breaches       : {len(breaches)}")
    if malware:
        print(f"  Bad packages   : {malware['total'] if malware['read'] else 'could not be read'}"
              f"{'' if malware['complete'] or not malware['read'] else ' or more'}")
    print(f"  Failing feeds  : {len(failing_feeds)}")
    if my_stack:
        print(f"  My Stack       : {sum(1 for f in findings if f.get('stack_match'))}")
    print(f"  Changes        : {len(changes)}{' (baseline run)' if state is None else ''}")
    print(f"  JSON report    : {paths['json']}")
    print(f"  Markdown report: {paths['markdown']}")
    print(f"  State file     : {state_file}")
    if paths.get("scoreboard"):
        print(f"  Scoreboard     : {paths['scoreboard']}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
