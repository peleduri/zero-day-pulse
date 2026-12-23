# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this project does

Zero Day Pulse is an automated vulnerability monitor that runs about every 6 hours via GitHub Actions (tried every 3, see below). It is for defenders: it reads public reports, and never scans, tests or attacks anything. It fetches 33 RSS/Atom feeds (including network-edge vendor PSIRTs), GitHub Security Advisories and the CISA KEV catalog, filters for zero-day signals, lists companies that disclosed a breach, and publishes a Markdown report, JSON output, an HTML dashboard, a page per watched CVE and Atom feeds to GitHub Pages. Generated files go to the `data` branch, never to `main`.

## Running locally

```bash
pip install -r requirements.txt

# No API key needed. Temp paths for everything: --output-dir also moves docs/ (written next to it)
OUT=$(mktemp -d)
python main.py --lookback-hours 48 --output-dir "$OUT/reports" \
  --state-file "$OUT/state/last_run.json" --signals-file "$OUT/state/first_signal.json" \
  --scoreboard-file "$OUT/state/kev_scoreboard.jsonl" --health-file "$OUT/state/feed_health.json" \
  --history-file "$OUT/state/history.jsonl"
```

All CLI flags:

| Flag | Default |
|------|---------|
| `--lookback-hours` | automatic: time since `covered_until` + 6h, floor 24, cap 168. A number is used as is |
| `--output-dir` | `reports` |
| `--state-file` | `$PULSE_STATE_PATH` or `state/last_run.json` |
| `--signals-file` | `$PULSE_SIGNALS_PATH` or `state/first_signal.json` |
| `--scoreboard-file` | `$PULSE_SCOREBOARD_PATH` or `state/kev_scoreboard.jsonl`. `kev_annotations.json` is written next to it |
| `--health-file` | `$PULSE_HEALTH_PATH` or `state/feed_health.json` |
| `--history-file` | `$PULSE_HISTORY_PATH` or `state/history.jsonl` |

Never run `main.py` against the repo's own `state/`, `reports/` or `docs/`, and never commit files it generates.

## Testing

Tests are offline (HTTP is mocked, no network or API key needed). `test_cards`, `test_intel`, `test_report`, `test_scoreboard`, `test_stack`, `test_state` and `test_workflow` are stdlib `unittest`; the rest are pytest-style. pytest runs both. `ci.yml` runs it on pull requests and `main`, and the report workflow runs it first, so a failing test blocks publishing:

```bash
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest tests/        # everything
python -m unittest -v          # unittest-style tests only
```

`tests/test_critical_path.py` is the merge gate: it runs `main.py` with only the network faked and fails if the site would break, state would be lost, the publish gate would refuse the output, or feed text could run as script. Keep it to those; other tests go in the module's own file.

Expectations when changing the pipeline:
- New date format? Add a `_parse_date` test with a real sample from that feed. Unparseable dates bypass the lookback cutoff, so this class of bug is silent — the warning in `_parse_date_logged` exists to surface it.
- New keyword class or gate change? Cover both the survive and drop paths, and assert severity flags aren't inflated.
- Fixing a bug? Add the regression test in the same commit.
- Stub the network at one place: `monkeypatch.setattr("pulse.fetch.get", stub)`.
- New state file with its own env var? Point it at a temp path in `conftest.py`, so no test writes into `state/`.
- A fork must be able to change or delete `breach_disclosures`, `campaigns`, `site` and `eu_exploited_list` without a failing test, so tests use their own config. `tests/fixtures/breach_disclosures.yaml` is a copy of the shipped section: change both. `site` must equal `DEFAULT_URL` and `DEFAULT_TAG` in `syndication.py`. Both checks run only in this repository's CI.

There is no Makefile or build step.

### Lock files

`requirements*.in` hold the direct dependencies, `requirements*.txt` are the locks with hashes. Never edit a lock by hand. Edit the `.in` file, then rebuild with Python 3.11 on Linux and `pip-tools`, runtime first because the dev lock is constrained by it:

```bash
pip-compile --generate-hashes --no-emit-index-url --strip-extras requirements.in
pip-compile --generate-hashes --no-emit-index-url --strip-extras requirements-dev.in
pip-compile --generate-hashes --no-emit-index-url --strip-extras requirements-zizmor.in  # workflow linter only
```

CI installs with `--require-hashes --only-binary :all:`, so every package needs a wheel.

## Architecture

The pipeline is linear: **KEV catalog + state load → automatic lookback → collect → EU exploited list → Washington notices → malicious packages → feed health → cap per source → CVE ids + KEV lookup → Beat KEV scoreboard (all entries, pre-dedup) → EU list count → breach disclosures → threat context → filter → EPSS (findings + watchlist, one call) → sort → CVE records (versions, SSVC) → exploited now, sort again → possible KEV for headlines → stack match → state diff → change history → CVE pages → report → Atom feeds → agent file → state save**.

| Module | Role |
|--------|------|
| `pulse/fetch.py` | `get()`, the only place that talks to the network. https only (redirects too), public addresses only, 5 redirects, 10 MB decompressed, 60 s in total. Per-feed headers are dropped when a redirect changes host. Raises `requests.RequestException` on any failure, 4xx/5xx included. Call it as `fetch.get(...)` through the module so tests can stub it |
| `pulse/cve.py` | The one CVE id pattern (4 to 19 digits, a longer number is rejected, not cut): `CVE_RE`, `norm_cve`, `valid_cves` |
| `pulse/limits.py` | Limits per source: 300 entries per run, 200 new watched CVEs per run, 20 Beat KEV signals per run and 100 per 30 days. KEV entries are never capped. `fair_keep` prunes the watchlist and signals by taking each source's newest in turn |
| `pulse/health.py` | Last success, last item date and failures in a row per source, in `state/feed_health.json`, published as `docs/health.json`. 4 failures in a row put the source under `failing` and log a warning. Never fatal |
| `pulse/feeds.py` | Fetches RSS/Atom/JSON feeds and builds new-KEV entries from the catalog records; uses `defusedxml` to prevent XXE; strips HTML from descriptions; RSS/Atom `cve_ids` come from the serialized raw element (hrefs, text past the `SUMMARY_MAX_LEN` cut), capped at `MAX_CVE_IDS_PER_ENTRY` (10); unparseable dates log a warning (`_parse_date_logged`). KEV entries are kept by whole day, since `dateAdded` has no time |
| `pulse/intel.py` | Downloads the CISA KEV catalog once per run from `cisa_kev_url` (fallback `KEV_URL`) (lookup for every CVE, `in_kev`) and FIRST EPSS scores (batches of 100); failures return `None`, never fatal |
| `pulse/filter.py` | CVE-ID extraction for every entry (pre-gate; keeps ids a parser/structured source already set), keyword matching against `config/feeds.yaml`, `in_kev` and `claims_exploitation` count as zero-day signals, gate + deduplication (see below), separate sort by exploited now → KEV (`in_kev or is_kev`) → zero-day → severity → priority product → recency; `stack_match` (whole-word, case-insensitive match of `my_stack` terms) |
| `pulse/breaches.py` | "Who got hacked", kept separate from findings (no CVE; never touches the watchlist, scoreboard or filter). SEC EDGAR full-text search, kept only if the filing header lists Item 1.05 (one retry, EDGAR returns sporadic 5xx; a 403 is final for the run and a short excerpt of the reply is logged); HIBP verified breaches ≥ `hibp_min_accounts` by `AddedDate`; titles from `news`-tagged feeds matching an incident term AND a disclosure term and no exclude term (whole-word). Washington State notices (`load_wa_notices`, only with `wa_enabled: true`, called before the health step): by filing date, 30 days at most because the history forgets a breach after that and would announce it again; newest 25. Their count is `washington_residents` and **never `accounts`**: it is one state's residents, not a total, and every title says so. `merge_duplicates` folds reports about one company within 3 days into the strongest source (SEC, HIBP, Washington, news) and lists the rest under `also`; a headline takes part only when its wording makes the victim clear, because a wrong merge hides an incident. Each source fails independently, never fatal |
| `pulse/malware.py` | Malicious packages from one source, GitHub's advisories API with `type=malware` (`feeds.github_headers`). Own section and `docs/malware.json`; must never reach the filter, watchlist, EPSS, Beat KEV, the change list, `latest.json` or the agent file (names are attacker-chosen). 20 pages, 120 s, 5000 reports. Cut off or incomplete means `complete: false` and "at least"; nothing read is never shown as zero. `name_matches`: whole name or npm scope only, never a word match. `collapse` folds similar names per ecosystem and day, matches apart from the rest. Links are built from the checked GHSA id; never link to a package. Never fatal |
| `pulse/campaigns.py` | "Threat context" for tools/actors in `campaigns` config: whole-word alias match on title + summary of raw entries (pre-gate), sets `entry["campaigns"]` for the "Mentions X" badge. Must never influence the gate, zero-day label, watchlist or scoreboard. Blurb hidden after `review_by` (or if it is missing) |
| `pulse/state.py` | Rolling 14-day CVE watchlist in `state/last_run.json` (cap 1000, pruned after the diff, oldest `first_seen` first and shared fairly between sources). Per-CVE diff emits `entered_kev`, `epss_crossed` (0.1 / 0.5), `ransomware_flag` (the KEV ransomware flag changed) and `new_stack_hit`; first-seen CVEs only emit stack hits; KEV/EPSS fetch failure keeps stored values and emits nothing; a `my_stack` edit (per-CVE `stack_terms_hash`) re-baselines silently; missing/corrupt state = baseline run. `covered_until` is how far feeds were read without a gap: `auto_lookback_hours` starts from it, and `advance_coverage` moves it only when the run's window reaches back to the old value, so a short manual run can't hide a gap. Coverage is per run, not per feed |
| `pulse/history.py` | 30-day change history in `state/history.jsonl` (one event per line, 2000 lines at most), published as `docs/history.json`. Ids, dates, numbers and flags only: never titles, links or My Stack terms. Repeats are skipped. `straight_to_kev` adds CVEs that are new here and entered KEV in the last 7 days; they are not in `changes`, so they cause no tracker comment. A breach is known by every report merged into it (`find_breach`), so it is listed once |
| `pulse/pages.py` | `docs/cve/<CVE>.html` and `.json` for every watched CVE and every scoreboard CVE (newest 1000, `kept_entries`), rebuilt in full each run; other pages are removed. `docs/sitemap.xml` lists the scoreboard ones only, because the rest expire. Versions come from packages that name the CVE; SSVC and list claims only from findings about it alone. 60 KB per file, 20 MB per run. Only ids that `norm_cve` accepts unchanged become file names. Own CSP, no script. The dashboard links only to pages this run wrote |
| `pulse/syndication.py` | `docs/feeds/findings.xml` (the `exploited_now` items, one entry per CVE; a CVE that is not in KEV gets one only if the text says it is exploited or the finding is about it alone), `changes.xml` (from the history, without breaches and My Stack hits; links to NVD, because our CVE pages go away first) and `breaches.xml`. An entry's id and date are fixed when it is first listed. `findings` and `breaches` read their own previous file back for that, so those files must stay on the `data` branch. 500 entries per feed (fewer would push out entries that are still being reported, and announce them again), 25 new ones per run, 25 current ones per source. Text goes through `_x`, links through `_uri` |
| `pulse/agent_file.py` | `docs/agent/v1/*.json` plus a JSON Schema per file. **Never add feed text** (titles, summaries, article links): it could steer the reader's agent. A new value must be computed, from a fixed list, or an `EXTERNAL` string with a strict pattern, marked `x-external`. Reads `docs/history.json`, so it runs after the history. `possible_kev` is left out on purpose. At most 500 findings and 3.5 MB of them, the rest is counted in `left_out`. An incompatible change needs a new `v2` folder. Never fatal |
| `pulse/scoreboard.py` | "Beat KEV" lead-time scoreboard (`design/beat-kev-scoreboard.md`). Signal = non-`is_kev` entry whose title+summary passes `claims.claims_exploitation` (never the zero-day keywords, `in_kev` or `is_zero_day`), citing ≤ 2 CVEs, CVE not in this run's KEV lookup (recorded anyway if the catalog failed); earliest `published` wins per CVE. First signal per CVE in `state/first_signal.json` (180 days / 5000 cap, oldest `observed_at` pruned, shared fairly between sources; a pruned signal later counts as missed). Rows: whole-catalog walk for `dateAdded ≥ go_live` into write-once `state/kev_scoreboard.jsonl` (line 1 `{"go_live": ...}` header, no `cve` key; bad/duplicate lines skipped and the file rewritten atomically; lost header rebuilt from the earliest `kev_date_added`). Buckets `earlier` (lead ≥ 1) / `same_day_or_late` / `missed`; lead = `dateAdded` − UTC date of `observed_at`. Excludes warm-up (first 14 days) and old CVEs (year < `dateAdded` year − 1). All/Edge (case-insensitive vendorProject prefix match, `EDGE_VENDORS`) × 30/90 days. **Fairer count** (`RULE_VERSION` 2, `fair_bucket`): adds `not_beatable` (CVE published on or after the KEV date) and `same_run` (first signal in the run that first saw the KEV entry). CVE dates come through `cve_record.CveRecords`, at most 20 lookups per run, cached in `state/kev_annotations.json`. Never rewrite old rows or change the main buckets: the design's go/no-go check uses them. Hand corrections live in `config/scoreboard_corrections.yaml` (`void` / `credit`, each with a reason) and are applied to copies (`corrected_rows`) when the numbers are computed. Any error is logged, never fatal |
| `pulse/cve_record.py` | `CveRecords`: the only reader of CVE records (`cveawg.mitre.org`). One instance per run is shared by Beat KEV and the report: 120 lookups, 120 s in total, stops after 3 failures in a row, each record read once. `packages_from_record` (affected and fixed versions; GitHub advisories fill the same field in `feeds.py`) and `ssvc_from_record` (CISA's container, by `orgId`). **A wrong "fixed" is the worst error here:** `fixed` is only ever the end of an affected range, never a hotfix from `changes` (those set `branch_fixes`), never a version another range lists as affected (`fixes_only`), and never cut short. `defaultStatus: affected` means the gaps between the unaffected ranges (`_all_but`); what can't be stated is left out. Real records are in `tests/fixtures/cve_affected.json`. Each package has the `cve` it belongs to. Lookups go first to findings not known as exploited; the rest get `ssvc_unchecked`. `set_packages` keeps 50 per finding and counts the rest in `packages_left_out`. Do not derive a BOD tier or deadline from SSVC |
| `pulse/exploited.py` | `is_exploited_now`: KEV, `kev_last_known` (catalog down, CVE in KEV in the state file), a report of exploitation (`says_exploited`), SSVC `active`, or a listed CVE. `says_exploited` adds headline wording to `claims.py`; keep it here, or the Beat KEV numbers move. Never a zero-day keyword alone. `link_headlines` sets `possible_kev` on exploitation headlines without a CVE: a guess, always labelled, never added to `cve_ids`, the watchlist or Beat KEV |
| `pulse/exploited_lists.py` | EU exploited list through CIRCL, one request per run. Only catalogues in `CATALOGUES` are used. Never add CIRCL's copy of CISA KEV (KEV would be its own early warning) or a list whose terms restrict reuse. Sets `exploited_claims`, which keeps an entry through the gate without changing its labels. First sightings go to `state/catalogue_claims.json` and a separate count. Never a Beat KEV signal. Never fatal |
| `pulse/claims.py` | `claims_exploitation(title, summary)`: does the text say a bug IS being exploited. Sentence-level; hedged, negated and "after ... exploitation" wording does not count. Used by the Beat KEV signal and as an extra zero-day trigger in the filter. Add real headlines to `tests/test_claims.py` when tuning |
| `pulse/urls.py` | `safe_url` (plain http/https links with a clear host, else `""`), `link_host`, `clean_text` (drops hidden and text-direction characters), `replace_surrogates` |
| `pulse/report.py` | Writes timestamped + `latest.*` Markdown/JSON; generates `docs/index.html` dark-mode dashboard (order in both reports: exploited now, changes, My Stack, new advisories, breaches, threat context, malicious packages, Beat KEV last) and `docs/scoreboard.json`. The page's only script shows the stale banner when data is over 13 hours old and runs the private stack panel |
| `pulse/private_stack.py` | The dashboard's "Private stack" panel: markup, CSS and script (both under the page's CSP hashes). Terms live in `localStorage` only: never add a request, link, title or address that carries one. DOM by `textContent`, no `RegExp` from a term. `MATCH_JS` must agree with `filter.stack_match` (`tests/test_private_stack.py` compares them in Node) |
| `plugin/`, `.claude-plugin/` | Skills that read the agent file, and the marketplace manifest. Read-only, no hooks, no MCP server that starts by itself. `tests/test_plugin.py` pins the file list. Raise `version` in both manifests when a skill changes, or users keep the old copy. Check with `claude plugin validate --strict plugin` |
| `plugin/mcp/server.py` | Local MCP server (stdio) for clients that can't run skills. Four read-only tools, standard library only, reads only `agent/v1/`. **Never return a name, version or other outside text**, never put an argument in a request, never add a setting for the address (tests replace `download`). Never reference it in a manifest or an `mcp.json`: plugin users have the skills. `VERSION` equals the plugin's. Each release needs the maintainer's approval by hand: no workflow or registry may publish it |
| `scripts/validate_artifact.py` | Gate between the collect and publish jobs. `pack` copies the allowed files, `apply` checks the zip in memory and writes it. Standard library only. Checks the allow-list, sizes, counts, content type, run id and that old scoreboard rows are unchanged |
| `scripts/data_branch.sh` | `restore`, `prepare` and `push` for the `data` branch. Never force-pushes |
| `scripts/schedule_guard.py` | Skips a scheduled run when the last report is under 4 hours old. Any doubt means run |
| `main.py` | CLI entry point; lazy imports for clear error surfacing |

## Configuration

All feed URLs and keywords live in `config/feeds.yaml` — no code changes needed to add feeds or tune signal detection. Sections:
- `feeds`: list of URLs with tags
- `zero_day_keywords`: high-confidence signals (28 terms). Beat KEV does not use them. New ways to say "exploited" belong in `pulse/claims.py`
- `high_severity_keywords`: broader triage keywords (72 terms)
- `priority_product_keywords`: watched products (37 terms — PAN-OS, Junos, FortiOS, NetScaler, BIG-IP, ...). An entry naming one of these AND carrying a CVE survives the filter and ranks above generic matches, but is NOT marked high-severity. Use product names only; broad substrings (`vpn`, `firewall`, bare vendor names) would flood the report. A missing section means none
- `my_stack`: **public** (the private one is `pulse/private_stack.py`). Products/vendors/languages you run (ships with a fictional example stack — replace it); when non-empty, matching findings get a My Stack section, badges and stat. Empty means no stack-related output
- `breach_disclosures`: `window_days` (SEC + HIBP), `hibp_min_accounts`, `sec_enabled` (off by default: the SEC refuses clients without a contact email), `sec_user_agent` (public; the shipped value is the project URL, and it must never get an email address here), `wa_enabled` (on by the owner's decision, although the dataset states no licence; missing or `false` means off, and then no output or schema mentions it), `wa_window_days` (at most 30), `incident_terms` / `disclosure_terms` / `exclude_terms`. Missing section = feature off. When tuning terms, change `tests/fixtures/breach_disclosures.yaml` too and add the real headline to `tests/test_breaches.py`
- `campaigns`: list of `name`, `aliases`, `exclude_terms`, `blurb`, `as_of`, `review_by` (required to show the blurb), `max_headlines`, `links`. Attribute every claim in a blurb and link a primary source. Never put a tool or actor name in `zero_day_keywords`: it mislabels stories
- `eu_exploited_list`: `enabled`. `false` or a missing section means off
- `malicious_packages`: `enabled`, `window_days` (≤ 14), `max_pages` (≤ 50), `max_items` (≤ 50). `false` or a missing section means off
- `site`: `url` (where Pages serves the dashboard) and `feed_tag` (prefix of every feed entry id). **Never change `feed_tag` on a live instance**: every entry gets a new id and all subscribers are told about everything again. A missing or invalid value falls back to this project's own
- `cisa_kev_url`: CISA Known Exploited Vulnerabilities JSON endpoint (read by `intel.load_kev_catalog`; falls back to `KEV_URL`)

Survival gate (`filter_zero_days`): an entry is kept if it is zero-day (`is_kev` KEV-feed entry, OR `in_kev`, OR a zero-day keyword, OR `claims_exploitation`), OR the EU list names one of its CVEs, OR it has a CVE id AND matches a severity or a priority-product keyword. Dedup by CVE: KEV-feed entries are processed first and never dropped; a non-zero-day entry is dropped when all its CVEs were already claimed; a zero-day entry is dropped only when all its CVEs were already claimed by a zero-day/KEV entry (a non-zero-day roll-up can't swallow it). An entry citing more than 2 CVEs (`MAX_CLAIM_CVES`) can't make a narrower one a duplicate. The dropped copy's source is kept in the finding's `sources`. Note: a capped round-up citing one KEV CVE becomes `in_kev`/zero-day. Sort (`sort_findings`, after EPSS and again after the CVE records): exploited now → KEV → zero-day → high-severity → priority-product → recency.

## Output artifacts

"Committed" means to the `data` branch, by the publish job. No workflow job writes to `main`. The copies of `state/`, `reports/` and `docs/` on `main` only seed the first run; don't update them.

| Path | Description |
|------|-------------|
| `reports/latest.md` | Latest Markdown report (committed) |
| `reports/latest.json` | Latest findings JSON (committed) |
| `reports/pulse_<timestamp>.*` | Timestamped archives (gitignored, not published) |
| `reports/changes.json` | `{run_id, generated_at, changes}` for this run (committed; `run_id` = `$GITHUB_RUN_ID` or `local`) |
| `reports/changes.md` | Change list rendered for the tracker comment (in the artifact, not committed) |
| `docs/index.html` | GitHub Pages dashboard (committed) |
| `docs/latest.json` | JSON copy served by Pages (committed) |
| `docs/scoreboard.json` | Beat KEV numbers + rows, served at `https://peleduri.github.io/zero-day-pulse/scoreboard.json` (committed) |
| `docs/health.json` | Feed health and the `failing` list (committed) |
| `docs/malware.json` | Malicious package reports and counts (served by Pages, not committed) |
| `docs/sitemap.xml` | Dashboard and lasting CVE pages (committed) |
| `docs/history.json` | 30-day change history, newest first (committed) |
| `docs/feeds/*.xml` | Atom feeds (committed, because the next run reads them back) |
| `docs/agent/v1/*.json` | Agent file and its schemas (committed) |
| `docs/cve/*` | CVE pages and JSON (served by Pages, **not committed**: rebuilt every run) |
| `state/last_run.json` | Watchlist and `covered_until` (committed) |
| `state/first_signal.json` | Beat KEV signals (committed) |
| `state/kev_scoreboard.jsonl` | Beat KEV rows, write-once (committed) |
| `state/kev_annotations.json` | CVE publication dates (committed) |
| `state/catalogue_claims.json` | When we first saw each CVE on the EU list (committed) |
| `state/feed_health.json` | Feed health counters (committed) |
| `state/history.jsonl` | Change history (committed) |

**A file over its cap makes the publish job refuse the whole run**, so every writer has its own lower limit and drops the least urgent items first, with a count (`findings_left_out`, `packages_left_out`). `tests/test_size_limits.py` runs `main.py` at every limit at once against the gate's list.

**A new output or state file needs a line in `FILES` or `DIRS` in `scripts/validate_artifact.py`, and a test.** Without it the file never leaves the collect job. A new state file then starts from zero on every run. The collect log names files that were left out.

## GitHub Actions

`.github/workflows/zero-day-pulse.yml` runs on cron `17 */3 * * *` and by hand. GitHub starts scheduled runs late or drops them, so it tries every 3 hours and the guard skips a run when the last report is under 4 hours old. The result is a report about every 6 hours. Manual runs always go. The `lookback_hours` input is empty by default (automatic).

| Job | Permissions | What it does |
|-----|-------------|--------------|
| `guard` | `contents: read` | Decides whether a scheduled run goes ahead |
| `test` | `contents: read` | Runs the test suite |
| `collect` | `contents: read` | Restores state from `data`, runs `main.py`, packs the allowed files |
| `publish` | `contents: write`, `actions: read` | Checks the artifact, commits to `data`, uploads the Pages artifact. Installs nothing |
| `tracker` | `issues: write`, `actions: read` | Updates the tracker issue |
| `deploy-pages` | `pages: write`, `id-token: write` | Deploys to GitHub Pages |

- **Trust boundary:** `collect` reads untrusted feeds and runs third-party packages, so it never gets a write token. `publish` treats the artifact as hostile. Don't add an install step or a checkout of other code to it.
- **`data` branch:** the first run creates it from the files on the default branch. A run is refused if `data` moved since it read it. Start a new run instead of re-running an old one. If the branch is deleted, restore it.
- **Manual runs on another branch** stop after `collect`: a dry run.
- **Secrets:** none. `collect` passes the built-in read-only `GITHUB_TOKEN` to `main.py` for the advisories API. **Concurrency:** group `zero-day-pulse`, `cancel-in-progress: false` (runs never race on `state/`).
- **Tracker issue:** the open `zero-day-pulse`-labelled issue titled exactly `🚨 Zero Day Pulse — Active Vulnerability Tracker` gets its **body** replaced with `latest.md`. A **comment** (change list only, no mentions) is posted only when the commit and push succeeded, `changes.json`'s `run_id` equals this run, and `changes` is non-empty.

`.github/workflows/ci.yml` runs on pull requests and pushes to `main` with `contents: read`. Its job names `tests` and `zizmor` are meant to be the required status checks, so keep them stable. Dependabot opens grouped pip and actions updates monthly, seven days after release.

## Security invariants to maintain

- Use `defusedxml` (never `xml.etree`) for parsing any XML.
- Every request goes through `pulse.fetch.get`. Never call `requests` directly.
- Every CVE id goes through `pulse.cve`, above all before it reaches a URL, a file name or a state file.
- External text in Markdown goes through `_md_text` (or `_md_code` for a code span), once, on raw text. In HTML it goes through `_esc`. Dates go through `_day`, links through `safe_url`. In Atom feeds, text goes through `_x` in `syndication.py`.
- The dashboard and the CVE pages have a strict CSP. No `style=` or `on*` attributes, no external assets. CSS lives in `_CSS` (`_PAGE_CSS` in `pages.py`) and the script in `_STALE_JS` in `report.py`; their hashes are computed from the text.
- The job that reads feeds never gets write permissions, and the publish job installs nothing.
- Pass workflow inputs through environment variables only, never interpolate them into shell strings. The pipeline has no secrets; keep it that way.
- Python dependencies: `==` in the `.in` file, then rebuild the locks.
- Pin GitHub Actions refs to full commit SHAs.
- Commit messages and docs say what was fixed, not how it could be exploited. Reports follow `SECURITY.md`.
