# Zero Day Pulse 🔴

[![Zero Day Pulse](https://github.com/peleduri/zero-day-pulse/actions/workflows/zero-day-pulse.yml/badge.svg)](https://github.com/peleduri/zero-day-pulse/actions/workflows/zero-day-pulse.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)

> **For defenders deciding what to patch first.** Zero Day Pulse watches 30+ public sources for vulnerabilities that attackers are already using, lists which companies disclosed a breach, and publishes a live dashboard to GitHub Pages. No API keys needed.

**[Live Dashboard →](https://peleduri.github.io/zero-day-pulse/)** &nbsp;|&nbsp; **[Latest Report →](https://github.com/peleduri/zero-day-pulse/blob/data/reports/latest.md)** &nbsp;|&nbsp; **[Subscribe →](#subscribe)**

---

## Who it's for

Security engineers, IT teams and MSPs who need to know which bugs are being exploited, whether that touches their stack, and what changed since the last run.

- It reads public reports only. It doesn't scan or test anyone's systems.
- It doesn't write or host exploit code. Exploit-DB is one of the sources, because a public exploit is a reason to patch sooner, so some reference links lead there.
- Breach entries link to the filing, the leak record or the news story behind them. Claims from ransomware gangs' leak sites aren't used as a source.

Found a security problem in this project? See [SECURITY.md](SECURITY.md).

---

## What it does

About every 6 hours a GitHub Action does the steps below. GitHub starts scheduled runs late or skips them, so the workflow tries every 3 hours and stops early when the last report is under 4 hours old. The dashboard shows a warning when its data is over 13 hours old.

1. **Collects** vulnerability signals from 33 public RSS/Atom feeds and the [CISA Known Exploited Vulnerabilities (KEV)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) catalog, including [GitHub Security Advisories](https://github.com/advisories) via the REST API. By default each run looks back to the last run that left no gap (24 hours to 7 days), so a skipped run doesn't lose entries
2. **Filters** for zero-day keywords, actively-exploited indicators, and CVE references — deduplicating across sources. Any CVE cited by any feed is checked against the full CISA KEV catalog (`in_kev`) and scored with [FIRST EPSS](https://www.first.org/epss/), no API key needed. Findings merged as duplicates keep the names of all their sources. The report then splits into **Exploited now** and **New advisories** (see [What to patch first](#what-to-patch-first))
3. **Lists breach disclosures**: which companies said they got hacked, from Have I Been Pwned, Washington State notices and news headlines, plus SEC filings if you turn them on (see [Breach disclosures](#breach-disclosures))
4. **Tracks what changed** since the last run: a rolling 14-day watchlist (`state/last_run.json`) is re-checked every run, and a CVE you already saw that **entered KEV**, whose **EPSS crossed 10% or 50%**, whose **KEV ransomware flag changed**, or that is a **new My Stack hit** is listed under "Changed since last run". The last 30 days of changes are kept in [`history.json`](https://peleduri.github.io/zero-day-pulse/history.json)
5. **Keeps score against CISA KEV** ("Beat KEV"): every KEV addition since go-live is checked against the first report here that said the CVE was being exploited, and the panel at the end of the report and dashboard says how often, and by how many days, Zero Day Pulse saw it first (see [Beat KEV scoreboard](#beat-kev-scoreboard))
6. **Publishes** a Markdown + JSON report committed to the [`data` branch](https://github.com/peleduri/zero-day-pulse/tree/data), an HTML dashboard with [Atom feeds](#subscribe) and a [page per watched CVE](#cve-pages) deployed to GitHub Pages, and updates the body of one tracking issue in place, commenting only when something changed

A CVE that isn't listed here is not known to be safe. The report covers what the sources wrote about recently, not every vulnerability.

```
RSS feeds + CISA KEV
        │
        ▼ pulse/feeds.py
  Feed collector
  (33 feeds · KEV · GitHub advisories)
        │
        ├──► pulse/breaches.py
        │    Breach disclosures
        │    (SEC 8-K · HIBP · headlines)
        │
        ▼ pulse/filter.py
  Zero-day signal filter
  (keywords · CVE IDs · dedup)
        │
        ▼ pulse/report.py
  HTML dashboard + MD/JSON report
  + CVE pages + Atom feeds
        │
        ▼ scripts/validate_artifact.py
  Separate publish job checks the files
  → data branch + GitHub Pages + tracker issue
```

---

## What to patch first

**Exploited now** holds a finding when at least one of these is true:

- one of its CVEs is in CISA KEV
- its text, or a merged report about the same CVE, says it is being exploited. This includes headlines like "Exploited Exchange Zero-Day", which Beat KEV doesn't count
- CISA's SSVC data says exploitation is active
- the EU exploited list names one of its CVEs

Everything else is under **New advisories**. That means we didn't recognise a report of exploitation, not that there is none. The section says how many of its CVEs could not be checked against CISA's SSVC data in that run.

When the KEV catalog can't be read, the page says so. CVEs that were in KEV when last checked stay under Exploited now, marked as last known.

Cards also show, when known:

- **Affected / fixed versions**, from the GitHub advisory or the CVE record. "Fixed in" is the end of an affected range. If single branches have earlier hotfixes, the card points to the advisory instead of naming one. A product whose record is unclear is left out. With several CVEs, each line names its CVE. Check your own version: Linux distributions often fix a bug without changing the upstream version number. Up to 50 packages per finding are kept in the JSON, and `packages_left_out` counts the rest.
- **KEV due date** with the days left. It binds US federal agencies, for others it is a guide. "CISA asks to check for compromise" means CISA set its forensic-triage flag.
- **CISA SSVC**: exploitation, automatable, technical impact, as CISA published them.
- **Possibly CVE-...**: a guess for a headline that names no CVE, matched by vendor and product name. Not confirmed.

The EU list comes from ENISA and the EU CSIRTs network, read through [CIRCL Vulnerability-Lookup](https://vulnerability.circl.lu/kev-catalogs). Set `eu_exploited_list.enabled: false` in [`config/feeds.yaml`](config/feeds.yaml) to turn it off. What it named before CISA is counted on its own under Beat KEV and never added to our numbers.

CVE records are looked up at most 120 times per run, first for findings not yet known as exploited. In a busy run some cards lack versions and SSVC.

---

## How it compares with OSV.dev

[OSV.dev](https://osv.dev) answers "does this package version have a known vulnerability?". Zero Day Pulse answers "what is being attacked now, so what do I patch first?". They work well together.

| | OSV.dev | Zero Day Pulse |
|---|---|---|
| Covers | Open source packages and Linux distributions, in depth | What recent reports say is exploited, closed products such as firewalls included |
| You use it to | Look up a package version or scan a project | Read a dashboard, a feed or a tracker issue |
| Shows | Affected versions and fixes | KEV status and due dates, the EU exploited list, EPSS, affected and fixed versions, breach disclosures |

To check all your dependencies, use [OSV-Scanner](https://github.com/google/osv-scanner). The `triage-repo` skill here only compares npm and pip lockfiles with the latest report.

---

## Subscribe

Three Atom feeds. Use them in any feed reader, or in Slack or Teams.

| Feed | What you get |
|---|---|
| [`findings.xml`](https://peleduri.github.io/zero-day-pulse/feeds/findings.xml) | Everything under [Exploited now](#what-to-patch-first). New advisories stay on the dashboard |
| [`changes.xml`](https://peleduri.github.io/zero-day-pulse/feeds/changes.xml) | A watched CVE entered KEV, its EPSS crossed 10% or 50%, or its KEV ransomware flag changed |
| [`breaches.xml`](https://peleduri.github.io/zero-day-pulse/feeds/breaches.xml) | Companies that disclosed a breach |

Each CVE gets one entry in `findings.xml`, dated when it was first listed here, so it isn't announced again on every run. After a busy run some entries follow in the next ones. The entry is not rewritten later: a CVE listed first as "Exploited" that then enters KEV shows up in `changes.xml`.

**Slack:** [add the RSS app](https://slack.com/help/articles/218688467-Add-RSS-feeds-to-Slack) to your workspace, then post this in the channel:

```
/feed subscribe https://peleduri.github.io/zero-day-pulse/feeds/findings.xml
```

**Email:** paste the feed address into an RSS-to-email service such as [Blogtrottr](https://blogtrottr.com). It gets your email address, this project doesn't. Its free plan shows ads.

**Teams:** in the Workflows app, build a flow from the RSS trigger ["When a feed item is published"](https://learn.microsoft.com/connectors/rss) that posts to a channel. We haven't tested this. Microsoft says the trigger can skip items that share a publish time, and entries from the same run do share one, so check the first posts against the dashboard.

A CVE that isn't in the feeds is not known to be safe. Keep your vendors' own advisories.

---

## CVE pages

Every CVE on the watchlist or the [Beat KEV scoreboard](#beat-kev-scoreboard) has a page and a JSON file: KEV status and due date, EPSS, affected and fixed versions, CISA SSVC, when it was first seen here, its Beat KEV result and the findings that name it in the latest run. CVE badges on the dashboard link to them.

- Address: `https://peleduri.github.io/zero-day-pulse/cve/<CVE>.html`, or `.json`.
- When the KEV catalog can't be read, a page shows the last known KEV status and says so.
- CVEs that CISA added to KEV since 2026-11-18 (the newest 1000) keep their page and are listed in [`sitemap.xml`](https://peleduri.github.io/zero-day-pulse/sitemap.xml). Any other page goes away about 14 days after the CVE was last reported.

---

## For AI agents and scripts

[`agent/v1/`](https://peleduri.github.io/zero-day-pulse/agent/v1/index.json) holds the results as JSON with schemas: findings, changes, KEV lead times and breaches. Titles, summaries and article links are left out, because text in a feed can be written to steer an agent. Package, product and company names are copied from outside sources when they fit a strict pattern. Treat them as data.

- Start with `status.json`: `generated_at` says how old the data is, `available` says what could not be read.
- `packages_left_out` and `left_out` count what is missing. A guess ("Possibly CVE-...") is never in these files.
- Something that isn't listed is not known to be safe.

The [plugin](plugin/README.md) adds three skills for Claude Code that read these files: a daily standup, the status of a CVE, and which locked npm and pip packages in your repo to check. It is experimental:

```bash
claude plugin marketplace add peleduri/zero-day-pulse
claude plugin install zero-day-pulse@zero-day-pulse
```

For clients that can't run skills there is a [local, read-only MCP server](plugin/README.md#for-clients-that-cant-run-skills-a-local-mcp-server). You set it up by hand, pinned to a commit.

---

## Beat KEV scoreboard

Measures one claim: *does Zero Day Pulse see exploitation before CISA KEV lists it?*

- **Signal:** a non-KEV entry whose own title + summary plainly says it is being exploited (`pulse/claims.py`), citing at most 2 CVEs, for a CVE not yet in KEV. The first one per CVE is stored in `state/first_signal.json` (180 days, max 5000).
- **Rows:** every run walks the whole KEV catalog; each CVE added on or after the go-live date gets one write-once row in `state/kev_scoreboard.jsonl`: **earlier** (seen ≥ 1 day before `dateAdded`), **same day/late**, or **missed**.
- **Numbers:** All and Edge (Fortinet, Ivanti, Cisco, Palo Alto Networks, Citrix, SonicWall, Check Point, F5, Juniper) over 30 and 90 days: % earlier, median/max lead, same day/late and missed. The first 14 days after go-live and old CVEs (CVE year more than 1 year before the KEV year) are excluded but counted. Windows with fewer than 10 counted additions show "collecting data since <go-live>".
- **Fairer count:** a second set of lines leaves out CVEs published on or after their KEV date, which no CVE feed could have beaten. It shows signals that first arrived in the same run as the KEV entry on their own. The first lines still count everything. Publication dates come from the CVE record, up to 20 lookups per run, so some may still show as unknown.
- **Corrections:** rows are never edited. Mistakes found by hand are listed with a reason and link in [`config/scoreboard_corrections.yaml`](config/scoreboard_corrections.yaml) and applied when the numbers are computed.
- **Limits per source:** one source can add at most 20 signals per run and 100 per 30 days.
- **Caveats:** a vendor saying a bug "may have been exploited" counts as a report of exploitation. Zero-days reported before a CVE ID exists can't be matched and count as missed; so do signals pruned before KEV lists the CVE. Lead is in whole days (±1).
- **Raw numbers:** [`scoreboard.json`](https://peleduri.github.io/zero-day-pulse/scoreboard.json) on Pages.

---

## Breach disclosures

Who got hacked, in its own section of the report and dashboard, and under `breaches` in `latest.json`.

| Source | What gets listed |
|---|---|
| [SEC EDGAR](https://www.sec.gov/edgar/search/) | Every 8-K or 8-K/A with Item 1.05 (Material Cybersecurity Incidents) from the last 7 days. Written by the company itself. **Off by default:** needs a contact email, see below |
| [Have I Been Pwned](https://haveibeenpwned.com) | Verified breaches of 1M+ accounts added in the last 7 days. The hack itself can be older |
| [Washington State Attorney General](https://www.atg.wa.gov/data-breach-notifications) | Breach notices filed in the last 30 days, counting Washington residents only. See below |
| Feeds tagged `news` | Headlines like "Acme confirms data breach" within the lookback window |

- Reports about the same company within three days become one item, led by the strongest source (SEC, then HIBP, then news). The rest are listed under it as "Also", and under `also` in the JSON.
- Tune it under `breach_disclosures` in [`config/feeds.yaml`](config/feeds.yaml): window, minimum accounts, headline terms. Delete the section to turn it off.
- **SEC filings are off.** The SEC refuses automated clients that don't give a name and a contact email. To turn them on, set `sec_user_agent` to yours and `sec_enabled` to `true`. The config file is public, so use an address you don't mind sharing.
- **Washington notices:** the [dataset](https://data.wa.gov/d/sb4j-ca4h) is public but states no licence. This project uses it; if you run a fork, that is your decision (`wa_enabled: false` turns it off). Items credit the Washington State Attorney General's Office. The numbers count residents of Washington only, not everyone affected, and are labelled that way. Notices can appear weeks after filing, so each shows its filing date.
- **Limits:** headline matching has no company-size filter. Headlines are merged only when the wording makes the victim clear, so some breaches still show up twice. Two incidents at one company within three days become one item. Companies that call an incident not material file under Item 8.01 instead, which isn't tracked.

---

## Malicious packages

Packages that [GitHub's advisory database](https://github.com/advisories?query=type%3Amalware) lists as malware. They rarely have a CVE, so they get their own section near the end of the report and dashboard: counts per day and ecosystem for the last 7 days, and a short list.

- **If you installed a listed version**, treat that machine as compromised and rotate, from a clean machine, every password, key and token it could reach. Updating or removing the package is not enough.
- **Name matches** come first. A package matches when its whole name or npm scope is in `my_stack`. It can be an impostor, and lookalikes such as `redis-helperz` are not matched.
- Similar names from one ecosystem and day become one line with a count. That doesn't mean one attacker made them all. The single reports are in [`malware.json`](https://peleduri.github.io/zero-day-pulse/malware.json).
- "At least" and "≥" mean the list was too long to read in full, a request failed or a record was incomplete.
- A package that isn't listed is not known to be safe.

They never affect the findings, the change list, the watchlist or Beat KEV. Turn it off with `malicious_packages.enabled: false` in [`config/feeds.yaml`](config/feeds.yaml).

---

## Threat context

Some stories matter but aren't vulnerabilities, like attackers using the ARTEX AI pentest framework. These get a short sourced blurb and their latest headlines, and cards that name them get a "Mentions ARTEX" badge.

- Configured under `campaigns` in [`config/feeds.yaml`](config/feeds.yaml). Use `campaigns: []` to turn it off.
- Every blurb needs a `review_by` date. After it, the blurb is hidden until someone re-checks it.
- It's context only. It never makes something a zero-day, and a mention doesn't mean that CVE was exploited with the tool.

---

## Example output

```
🔴 CISA KEV — CVE-2026-34926 — TrendAI Apex One Zero-Day Exploited in the Wild
   CVE: CVE-2026-34926 | Source: SecurityWeek | Published: 2026-05-22
```

---

## Feed sources

### Vulnerability databases
| Source | Type | Signal |
|---|---|---|
| [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | JSON | ⭐ Confirmed active exploitation |
| [GitHub Security Advisories](https://github.com/advisories) | JSON API | OSS ecosystem CVEs |
| [CISA US-CERT Alerts](https://www.cisa.gov/uscert/ncas/alerts) | RSS | ICS / critical infrastructure |
| [Exploit-DB](https://www.exploit-db.com) | RSS | Public exploits & PoCs |
| [Full Disclosure](https://seclists.org/fulldisclosure/) | RSS | Researcher disclosures |

### Cloud provider security
| Source | Type | Signal |
|---|---|---|
| [AWS Security Blog](https://aws.amazon.com/blogs/security/) | RSS | AWS threat research |
| [Google Security Blog](https://security.googleblog.com) | Atom | Google threat research |

### Cloud & container security research
| Source | Type | Signal |
|---|---|---|
| [Kubernetes Security](https://kubernetes.io) | RSS | K8s CVEs & announcements |
| [Falco](https://falco.org/blog) | RSS | Cloud-native runtime security |
| [Aqua Security](https://blog.aquasec.com) | RSS | Container & Kubernetes |
| [Wiz Research](https://www.wiz.io/blog) | RSS | Cloud misconfigs & vulns |
| [Unit 42](https://unit42.paloaltonetworks.com) | RSS | Cloud threat intel |
| [CrowdStrike](https://www.crowdstrike.com/en-us/blog/) | RSS | Cloud threat intel |
| [Tenable](https://www.tenable.com/blog) | RSS | Cloud vulnerability research |
| [Snyk](https://snyk.io/blog/) | RSS | Cloud dependencies & containers |

### AI agents, coding tools & IDE extensions
| Source | Type | Signal |
|---|---|---|
| [Embrace The Red](https://embracethered.com) | RSS | ⭐ Prompt injection & agent attacks |
| [Simon Willison](https://simonwillison.net) | Atom | LLM security research |
| [Trail of Bits](https://blog.trailofbits.com) | RSS | AI/ML security audits |
| [HuggingFace Blog](https://huggingface.co/blog) | RSS | Model & supply chain issues |
| [OpenAI Blog](https://openai.com/blog) | RSS | LLM safety & security |
| [JetBrains Security](https://blog.jetbrains.com/tag/security/) | RSS | IDE plugin vulnerabilities |
| [VS Code](https://code.visualstudio.com) | RSS | Extension & IDE security |
| [Checkmarx Research](https://checkmarx.com/blog) | RSS | AI supply chain & SAST |

### Security news
| Source | Type | Signal |
|---|---|---|
| [The Hacker News](https://thehackernews.com) | RSS | Breaking security news |
| [Bleeping Computer](https://www.bleepingcomputer.com) | RSS | Malware & breach coverage |
| [SecurityWeek](https://www.securityweek.com) | RSS | Research & analysis |
| [The Record](https://therecord.media) | RSS | Threat intelligence news |
| [SANS Internet Storm Center](https://isc.sans.edu) | RSS | Daily threat intel |
| [Rapid7](https://blog.rapid7.com) | RSS | Metasploit & research |
| [Google Project Zero](https://googleprojectzero.blogspot.com) | Atom | In-depth zero-day research |
| Palo Alto, Cisco PSIRT, Fortinet PSIRT, Ivanti, Check Point Research | RSS | Network-edge vendor advisories |

A `priority_product_keywords` watchlist (PAN-OS, FortiOS, Junos, NetScaler, BIG-IP, ...) keeps any entry that names a watched product **and** cites a CVE, ranked below high-severity findings and above everything else, without marking it high-severity.

If a feed fails four runs in a row it is listed under `failing` in [`health.json`](https://peleduri.github.io/zero-day-pulse/health.json), so a dead feed doesn't pass for a quiet one.

Feed list and all keywords are fully configurable in [`config/feeds.yaml`](config/feeds.yaml) — no code changes needed.

To highlight what you actually run, list products, vendors or languages under `my_stack` in the same file (e.g. `nginx`, `eks`, `openssl`). Matching is case-insensitive and whole-word (`eks` matches "Amazon EKS", not "weeks") against the title, summary, tags and KEV vendor/product. Matches get a **My Stack** section at the top of the dashboard and Markdown report. The repo ships with a fictional example stack; replace it with yours. With `my_stack: []` no My Stack section is shown.

**`my_stack` is public.** It is in your repo and in the published report. To keep what you run to yourself, use the **🔒 Private stack** panel on the dashboard instead:

- Add vendors, products or packages. Matching findings get a badge and a count, and **Show only my stack** hides the rest.
- The terms are saved in that browser only. They are never sent anywhere or put in an address, so they don't follow you to another device.
- It matches like `my_stack`, plus package names, but only on what the page shows. Long summaries are cut, and the cut part isn't searched.
- Browser storage is shared by every page on the same `<username>.github.io` address, so other Pages sites of that account could read the terms.

---

## Fork & run your own instance

### 1. Fork this repository

Keep **Copy the `main` branch only** checked, so your fork doesn't start with this project's `data` branch.

### 2. Turn on what the workflow needs

- **Actions tab:** enable workflows. Forks start with them off. Check that **Zero Day Pulse** itself is enabled, or the schedule won't run.
- **Settings → General → Features:** turn on **Issues**, for the tracking issue.
- **Settings → Pages → Source:** pick **GitHub Actions**.
- **Issues → Labels → New label:** name `zero-day-pulse`, color `#e11d48`.

### 3. Make it yours

The skills in `plugin/` always read this project's feed, not your fork's.

In [`config/feeds.yaml`](config/feeds.yaml), replace the example `my_stack` with what you run. It is published with your report, so list only what you're happy to make public. Otherwise set `my_stack: []` and use the dashboard's private stack panel.

Set `site.url` to your Pages address and `site.feed_tag` to a tag of your own, such as `tag:<your-username>.github.io,2026:zero-day-pulse/`. Do it before the first run and never change `feed_tag` after it: every feed entry would get a new id, and all your subscribers would be told about everything again.

To start with an empty watchlist and Beat KEV history, delete the `state/` folder from your fork before the first run. Otherwise you start from this project's.

### 4. Run it once

**Actions → Zero Day Pulse → Run workflow** on `main`. Leave the lookback empty for automatic.

The first run creates your own `data` branch, which holds `state/`, `reports/` and `docs/` from then on. Nothing is committed to `main`. A manual run on any other branch only tests and collects. It publishes nothing.

Your dashboard will be live at `https://<your-username>.github.io/zero-day-pulse/`. The tracking issue is created by the same run.

---

## Run locally

```bash
git clone https://github.com/peleduri/zero-day-pulse
cd zero-day-pulse
pip install -r requirements.txt

# Everything goes to a temp folder, so the tracked files stay untouched
OUT=$(mktemp -d)
python main.py --lookback-hours 48 \
  --output-dir "$OUT/reports" \
  --state-file "$OUT/state/last_run.json" \
  --signals-file "$OUT/state/first_signal.json" \
  --scoreboard-file "$OUT/state/kev_scoreboard.jsonl" \
  --health-file "$OUT/state/feed_health.json" \
  --history-file "$OUT/state/history.jsonl"
```

The report is in `$OUT/reports/latest.md` and `latest.json`, the dashboard in `$OUT/docs/index.html`.

Run the tests (offline, HTTP mocked; pytest runs both the pytest and the `unittest` suites — CI runs this on every pull request, and the workflow runs it before each report):

```bash
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest tests/
```

### CLI options

| Flag | Default | Description |
|---|---|---|
| `--lookback-hours` | automatic | How far back to collect entries. Automatic means the time since the last run that left no gap, plus 6 hours, never under 24 or over 168. A number is used as is |
| `--output-dir` | `reports` | Output directory for reports. The dashboard goes to `docs` next to it |
| `--state-file` | `$PULSE_STATE_PATH` or `state/last_run.json` | Watchlist state for "what changed" (no file = baseline run, no changes) |
| `--signals-file` | `$PULSE_SIGNALS_PATH` or `state/first_signal.json` | Beat KEV first signal per CVE |
| `--scoreboard-file` | `$PULSE_SCOREBOARD_PATH` or `state/kev_scoreboard.jsonl` | Beat KEV rows (no file = go-live today) |
| `--health-file` | `$PULSE_HEALTH_PATH` or `state/feed_health.json` | Feed health: last success, last item and failures in a row per source |
| `--history-file` | `$PULSE_HISTORY_PATH` or `state/history.jsonl` | 30-day change history |

---

## Project structure

```
zero-day-pulse/
├── .github/
│   ├── dependabot.yml       # Monthly grouped updates for pip and actions
│   └── workflows/
│       ├── ci.yml           # Tests and workflow lint on pull requests and main
│       └── zero-day-pulse.yml # Collect, publish, tracker issue, Pages
├── config/
│   ├── feeds.yaml           # Feed URLs, keywords, stack, breaches, threat context, site address
│   └── scoreboard_corrections.yaml # Hand corrections to Beat KEV, with reasons
├── pulse/
│   ├── fetch.py             # Every network request, with size, time and address limits
│   ├── feeds.py             # RSS/Atom, CISA KEV and GitHub advisory entries
│   ├── health.py            # Feed health: which sources stopped answering
│   ├── limits.py            # Per-source limits, so one feed can't crowd out the rest
│   ├── cve.py               # The one CVE id pattern
│   ├── intel.py             # CISA KEV catalog lookup + FIRST EPSS scores
│   ├── filter.py            # Zero-day signal detection, dedup & sort
│   ├── exploited.py         # What counts as "exploited now", and possible CVEs for headlines
│   ├── exploited_lists.py   # EU exploited list, read through CIRCL
│   ├── cve_record.py        # CVE records: versions, SSVC, publication dates
│   ├── claims.py            # Does a text say a bug IS being exploited?
│   ├── breaches.py          # Breach disclosures: SEC 8-K, HIBP, headlines
│   ├── malware.py           # Malicious packages from GitHub's advisory database
│   ├── campaigns.py         # Threat context: blurbs + headlines for tracked tools/actors
│   ├── report.py            # HTML dashboard + MD/JSON generation
│   ├── private_stack.py     # The dashboard's private stack, kept in the reader's browser
│   ├── pages.py             # One page and JSON file per watched CVE
│   ├── syndication.py       # Atom feeds
│   ├── state.py             # Watchlist state, "what changed" diff, automatic lookback
│   ├── agent_file.py        # Results for AI agents and scripts, without feed text
│   ├── history.py           # 30-day change history
│   ├── scoreboard.py        # Beat KEV lead-time scoreboard
│   └── urls.py              # Link checks and hidden-character clean-up
├── plugin/                  # Skills and a local MCP server that read the agent file (.claude-plugin/ is the marketplace)
├── scripts/
│   ├── validate_artifact.py # Checks collected files before they are published
│   ├── data_branch.sh       # Reads and writes the data branch
│   └── schedule_guard.py    # Skips a scheduled run when the last report is fresh
├── tests/                   # Test suite (python -m pytest tests/)
├── requirements*.in         # Direct dependencies
├── requirements*.txt        # Lock files with hashes, built from the .in files
├── SECURITY.md              # How to report a vulnerability
└── main.py                  # CLI entry point
```

Generated files live on the [`data` branch](https://github.com/peleduri/zero-day-pulse/tree/data). The copies on `main` only seed the first run and aren't updated after it.

```
├── docs/                    # Served by GitHub Pages
│   ├── index.html           # Dashboard
│   ├── latest.json          # Same as reports/latest.json
│   ├── scoreboard.json      # Beat KEV numbers
│   ├── health.json          # Feed health
│   ├── malware.json         # Malicious packages of the last 7 days
│   ├── history.json         # Changes of the last 30 days
│   ├── feeds/               # findings.xml, changes.xml, breaches.xml
│   ├── agent/v1/            # Agent file: JSON and schemas
│   └── cve/                 # One page and JSON file per watched CVE (served, not committed)
├── reports/
│   ├── latest.md            # Latest report (Markdown)
│   ├── latest.json          # Latest report (JSON, includes `changes`, `breaches`, `campaigns`)
│   └── changes.json         # This run's change list, stamped with run_id
└── state/
    ├── last_run.json        # Rolling 14-day CVE watchlist
    ├── first_signal.json    # Beat KEV: first report of exploitation per CVE
    ├── kev_scoreboard.jsonl # Beat KEV: go-live header + one row per KEV addition
    ├── kev_annotations.json # CVE publication dates, looked up once
    ├── catalogue_claims.json # When we first saw each CVE on the EU exploited list
    ├── history.jsonl        # One change per line, 30 days
    └── feed_health.json     # Last success, last item, failures in a row
```

---

## Security

This tool reads content it doesn't control and publishes the result. What's in place:

- **Rendering:** external text is HTML-escaped on the dashboard and printed as plain text in the Markdown report. Only plain `http` and `https` links are kept, and headlines show the host they link to.
- **Dashboard:** a strict Content Security Policy allows only the page's own style and script, each by hash.
- **Fetching:** every request goes through one helper: `https` only, public addresses only, with caps on size, time and redirects. Feeds are parsed with [`defusedxml`](https://github.com/tiran/defusedxml).
- **Workflow:** the job that reads feeds has no write access. A separate job checks its files against a fixed list and publishes them. It installs nothing.
- **Dependencies:** Python packages are locked with hashes and installed as wheels only. Actions are pinned to commit SHAs. Dependabot proposes updates seven days after release.
- **Secrets:** none. The pipeline uses no API keys.

To report a vulnerability, see [SECURITY.md](SECURITY.md).

---

## Contributing

Pull requests are welcome. To add a new feed, edit [`config/feeds.yaml`](config/feeds.yaml) — no Python changes needed. Wording that means "being exploited" lives in `pulse/claims.py`: add the real headline to `tests/test_claims.py` with it. It decides the Beat KEV numbers too.

Please open an issue before submitting large changes.

---

## License

[MIT](LICENSE) — free to fork, modify, and run your own instance.
