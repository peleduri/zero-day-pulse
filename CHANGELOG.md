# Changelog

All notable changes to Zero Day Pulse are documented in this file.
Format: [X.Y.Z.W] - YYYY-MM-DD, newest first.

## [0.5.1.1] - 2026-12-23

### Fixed
- Google Security Blog: use its https feed address. The old one redirects to plain http, which the new fetch rules refuse.

### Changed
- SEC filings are off until a contact email is set. The SEC refused every request as an "Undeclared Automated Tool", so the section never received filings on the live site. The README now says so.

## [0.5.1.0] - 2026-12-23

### Fixed
- **Beat KEV counted the wrong things.** It reused the zero-day keyword list, which has topics like "prompt injection" and "unpatched" and lacked wording like "Exploited in Attacks". It now needs the text to say the bug is being exploited (`pulse/claims.py`).
- The same check marks a finding as a zero-day signal, so "Exploited in Attacks" headlines rank with the other exploited items.

### Added
- `config/scoreboard_corrections.yaml`: public hand corrections with reasons. It voids the false 21-day vCenter lead, credits four reports the old rules missed, and drops 14 stored signals that never mentioned exploitation. Original rows are unchanged.

## [0.5.0.0] - 2026-12-23

### Removed
- **Parallel AI enrichment**: `pulse/enrich.py`, the `parallel-web-tools` dependency, the `PARALLEL_API_KEY` secret, the `--max-enrich` and `--skip-enrichment` flags, and the `max_enrich` workflow input. Commands that still pass those flags now fail.
- Output only enrichment could fill: PoC and Advisory buttons, the affected/fixed versions line, the "Enriched" stat, and `enriched` in `latest.json`.

## [0.4.0.0] - 2026-12-23

### Added
- **Breach disclosures** (`pulse/breaches.py`): a "who got hacked" section in the report, dashboard and `latest.json` (`breaches`). Sources: SEC 8-K Item 1.05 filings, verified Have I Been Pwned breaches of 1M+ accounts (both last 7 days), and breach headlines from the `news` feeds. Configured under `breach_disclosures` in `config/feeds.yaml`. A failing source is logged and never fails the pipeline.
- **Threat context** (`pulse/campaigns.py`): a sourced, dated blurb plus matching headlines for tools or actors listed under `campaigns` in `config/feeds.yaml`, starting with ARTEX, and a "Mentions ARTEX" badge on cards. Context only: no effect on the filter, zero-day labels, watchlist or Beat KEV.

### Fixed
- Atom feeds: plain-text `<summary>` and `<content>` were silently dropped, so those entries were filtered on their title alone.

### Changed
- README: Parallel AI enrichment is documented as optional and not in use on the live instance. The dashboard footer credits Parallel only when a report contains its enrichment.

## [0.3.0.0] - 2026-11-17

### Added
- **"Beat KEV" lead-time scoreboard** (`pulse/scoreboard.py`, design in `design/beat-kev-scoreboard.md`): measures how often, and by how many days, Zero Day Pulse sees a CVE being exploited before CISA adds it to KEV.
  - The first zero-day keyword signal per CVE (title + summary, at most 2 CVEs per entry, CVE not yet in KEV) is stored in `state/first_signal.json` (180 days, max 5000).
  - Every run walks the full KEV catalog and writes one write-once row per addition since go-live to `state/kev_scoreboard.jsonl`: earlier, same day/late, or missed. Corrupt or duplicate lines are skipped and the file rewritten atomically; a lost go-live header is rebuilt from the earliest row.
  - A "Beat KEV" panel at the top of `latest.md` and the dashboard shows All and Edge-vendor numbers for 30 and 90 days, the biggest leads, and excluded counts (14-day warm-up, old CVEs). Raw numbers go to `docs/scoreboard.json` (served by Pages).
  - New CLI flags `--signals-file` / `--scoreboard-file` (env `PULSE_SIGNALS_PATH` / `PULSE_SCOREBOARD_PATH`).
  - Scoreboard errors are logged and never fail the pipeline.

## [0.2.0.0] - 2026-11-17

First versioned release. It covers the intel layer (#11), dashboard cards and My Stack (#12), "what changed" alerts (#13), and the network-edge vendor work first proposed in July as 0.1.0.0 (#9). That 0.1.0.0 was never merged on its own; it is ported onto the current pipeline here.

### Added
- **Intel layer (#11):** the full CISA KEV catalog is downloaded once per run and every finding citing a KEV CVE is flagged `in_kev` (a zero-day signal, so old exploited CVEs pass the filter); FIRST EPSS scores for every finding; enrichment hygiene.
- **Dashboard cards and My Stack (#12):** EPSS and KEV badges (due date, ransomware), PoC/Advisory buttons, and a My Stack section for findings that match the `my_stack` config.
- **"What changed" alerts (#13):** a rolling 14-day per-CVE watchlist in `state/last_run.json`; the tracker issue gets a comment only when a CVE enters KEV, crosses an EPSS threshold, or newly matches your stack.
- **Network-edge vendor advisory feeds:** Palo Alto, Cisco PSIRT, Fortinet PSIRT, Ivanti, and Check Point Research.
- **Product watchlist** (`priority_product_keywords`, 37 terms): an entry naming a watched product (PAN-OS, Junos, FortiOS, NetScaler, BIG-IP, SonicOS, ...) and citing a CVE survives the filter, including vendors with no public feed (Juniper, Citrix, F5, SonicWall) caught via news feeds and KEV. Watchlist matches sort below high-severity and above everything else, without being marked high-severity.
- Ten exploitation-class severity keywords (authentication bypass, command injection, path traversal, buffer overflow, ...).
- pytest suites for feed parsing (`tests/test_feeds.py`) and the filter (`tests/test_filter.py`), alongside the existing `unittest` suites. `requirements-dev.txt` pins `pytest==8.4.1`; GitHub Actions runs `python -m pytest tests/` before the pipeline, so a red suite blocks report publishing.

### Changed
- `cisa_kev_url` in `config/feeds.yaml` is now actually used for the KEV download (falls back to the built-in URL).
- Sort order: KEV → zero-day → high-severity → priority product → recency.

### Fixed
- Date parsing for Palo Alto, Cisco, Google Security Blog, CISA US-CERT (named US time zones such as `EDT`), and CrowdStrike: their formats previously failed to parse, silently bypassing the lookback window. Unparseable dates now log a warning naming the feed.
- CVE ids that appear only in link URLs or past the summary truncation limit (common in Ivanti roll-ups) are extracted from the raw feed element in both RSS and Atom parsers, capped at 10 per entry so a "Patch Tuesday" round-up can't claim hundreds. A capped round-up that cites a KEV CVE is reported as a KEV finding.
- Deduplication: KEV-feed entries win even though they are collected last, and a non-zero-day multi-CVE roll-up can no longer swallow a dedicated zero-day article about one of its CVEs (zero-day articles are still deduplicated against each other).
- Dashboard cards wrap long unbroken tokens instead of widening the page on phones.
