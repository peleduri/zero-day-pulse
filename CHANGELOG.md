# Changelog

All notable changes to Zero Day Pulse are documented in this file.
Format: [X.Y.Z.W] - YYYY-MM-DD, newest first.

## [0.10.0.0] - 2026-12-23

### Changed
- **Exploited now comes first** on the dashboard and in the report. Beat KEV moved to the end. In between: changes, My Stack, new advisories, breaches, threat context and malicious packages.
- **Washington State breach notices are on.** The dataset states no licence, so forks should decide for themselves (`wa_enabled`).

### Added
- README: how Zero Day Pulse compares with OSV.dev.

## [0.9.0.0] - 2026-12-23

### Added
- **Private stack** on the dashboard (`pulse/private_stack.py`): list what you run and see what matches. It stays in your browser and is never sent anywhere. `my_stack` in the config is unchanged, and public.
- **Malicious packages** (`pulse/malware.py`): a section with daily counts and a short list from GitHub's advisory database. The full list is `malware.json` on Pages, not committed.
- **Local MCP server** (`plugin/mcp/server.py`) for clients that can't run skills. Four read-only tools that read only the agent file. The plugin never starts it.
- **Washington State breach notices**, off by default (`wa_enabled`): the dataset states no licence. They count residents of that state only.

## [0.8.0.0] - 2026-12-23

For AI agents and scripts: the same results without any text from a feed.

### Added
- **Agent file** (`pulse/agent_file.py`): `agent/v1/` on Pages holds findings, changes, KEV lead times and breaches as JSON with schemas. Only ids, dates, numbers, flags and values from fixed lists. Names and versions are the one exception: they must fit a strict pattern and are marked `x-external`.
- **Plugin** (`plugin/`, experimental) with three read-only skills: `standup`, `cve-status` and `triage-repo`. This repo is its marketplace. No hooks, no MCP server, no API key. `triage-repo` names every folder and included file it did not read.

## [0.7.1.0] - 2026-12-23

### Added
- CVEs on the Beat KEV scoreboard keep their page after they leave the watchlist, so links and search results don't break.
- CVE pages have the product in the title, a description, a canonical address and link-preview text.
- `docs/sitemap.xml` lists the dashboard and the pages that stay.

## [0.7.0.0] - 2026-12-23

What to patch first: what is exploited now, and which versions are affected.

### Added
- **Exploited now / New advisories:** the report and the dashboard are split in two. The definition is in `pulse/exploited.py`. A zero-day keyword alone is not enough. New advisories says how many CVEs were not checked against CISA's SSVC data. When the KEV catalog can't be read, the last known status stays and the page says so.
- **Affected and fixed versions** from GitHub advisories and the CVE record (`packages` in the JSON, each with its CVE). "Fixed in" is only ever the end of an affected range. Check your own version: distributions backport fixes.
- **CISA decision data:** the KEV forensic-triage flag, a countdown to the due date, and CISA's SSVC values.
- **EU exploited list** (ENISA and the EU CSIRTs network, read through CIRCL). Listed CVEs stay in the report with their source named. A separate count shows what the list named before CISA. It never changes the Beat KEV numbers. Turn it off with `eu_exploited_list.enabled`.
- **Possible CVE** for an exploitation headline without one, when its vendor and product fit exactly one recent KEV entry. Labelled "possibly", and kept out of the watchlist and Beat KEV.
- Cards list the other sources that reported the same thing.
- **Atom feeds** (`pulse/syndication.py`): `feeds/findings.xml` (exploited now), `feeds/changes.xml` (entered KEV, EPSS crossed 10% or 50%, KEV ransomware flag changed) and `feeds/breaches.xml`. An entry keeps its id and date, so readers are not told twice. Setup for Slack and Teams is in the README. Teams is untested.
- **`site`** in `config/feeds.yaml`: the public address and the id prefix of feed entries. Forks set both before their first run.
- **A page and JSON file per watched CVE** (`pulse/pages.py`) under `cve/`, linked from the dashboard's CVE badges. Rebuilt every run and not committed.
- **Size limits:** a run with far too much text now drops the least urgent items and says how many, instead of failing to publish.
- **30-day change history** (`pulse/history.py`): `state/history.jsonl`, published as `docs/history.json`. New flag `--history-file`.
- **New change:** a watched CVE's KEV ransomware flag changed. It also triggers a comment on the tracker issue.

## [0.6.0.0] - 2026-12-23

Security and reliability. Generated files move off `main`, and a missed run no longer means missed entries.

### Added
- **`SECURITY.md`** with private vulnerability reporting.
- **Dashboard:** a strict Content Security Policy, and a warning when the data is over 13 hours old.
- **Feed health** (`pulse/health.py`): `docs/health.json` lists each source's last success, last item date and failures in a row. Four in a row put it under `failing`. New flag `--health-file`.
- **Fairer Beat KEV count** under the original lines. It leaves out CVEs published on or after their KEV date and shows signals from the same run as the KEV entry on their own. The main numbers are unchanged. CVE dates are cached in `state/kev_annotations.json`.
- **`sec_enabled`** under `breach_disclosures` turns only the SEC source on or off. It is off by default.
- README, dashboard and report say who the project is for: defenders.
- **CI** on pull requests (`ci.yml`: tests and zizmor) and monthly Dependabot updates.

### Changed
- **`data` branch:** `state/`, `reports/` and `docs/` are committed there. No job pushes to `main`. The first run seeds the branch from the files on the default branch. Links to `reports/latest.*` on `main` go stale; use `blob/data/reports/latest.md`.
- **Workflow** split into guard, test, collect, publish, tracker and deploy jobs, each with only the permissions it needs. The job that reads feeds can't write. The publish job checks its files first (`scripts/validate_artifact.py`).
- **Schedule:** tried every 3 hours, skipped when the last report is under 4 hours old. GitHub starts scheduled runs late or drops them, so the old 6-hour cron often left longer gaps.
- **`--lookback-hours`** defaults to automatic: the time since the last run that left no gap, plus 6 hours, never under 24 or over 168.
- **Limits per source** on entries, new watched CVEs and Beat KEV signals, so one feed can't crowd out the rest. When the watchlist or the signals are full, pruning is shared between sources.
- **Breach reports about the same company** within three days become one item, with the others listed under it (`also` in the JSON).
- **Findings** list every source that reported them (`sources` in the JSON).
- **SEC requests**, when turned on, are not retried after a 403.
- **Requests** all go through `pulse/fetch.py`, with limits on size, time, redirects and addresses.
- **Dependencies** are locked with hashes and installed as wheels only. `requests` 2.34.2, `pytest` 9.2.0.
- Rapid7 moves to its new feed address.

### Fixed
- External text in the Markdown report and the tracker issue is printed as plain text. Links without a clear destination are dropped, and headlines show the host they link to.
- Exploitation claims (`pulse/claims.py`) handle more wording seen in past reports, such as "none have been exploited", "to exploit this" and "use-after-free".
- KEV entries added late in the day no longer fall outside the lookback window.
- A round-up no longer hides a narrower article about one of its CVEs.
- One bad date no longer drops a whole feed or the breach section.
- CVE ids are parsed by one shared rule (`pulse/cve.py`), and invalid ones already stored are dropped.
- Forks can change `sec_user_agent` or delete `breach_disclosures` or `campaigns` without failing their own tests.
- Two breach headline forms that were missed ("Hackers breach ...", "... hack began").

### Removed
- Protect AI feed: its newest post is from August 2025. 33 feeds remain.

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
