# Zero Day Pulse 🔴

[![Zero Day Pulse](https://github.com/peleduri/zero-day-pulse/actions/workflows/zero-day-pulse.yml/badge.svg)](https://github.com/peleduri/zero-day-pulse/actions/workflows/zero-day-pulse.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)

> **For defenders deciding what to patch first.** Zero Day Pulse watches 30+ public sources for vulnerabilities that attackers are already using, lists which companies disclosed a breach, and publishes a live dashboard to GitHub Pages. No API keys needed.

**[Live Dashboard →](https://peleduri.github.io/zero-day-pulse/)** &nbsp;|&nbsp; **[Latest Report →](reports/latest.md)**

---

## Who it's for

Security engineers, IT teams and MSPs who need to know which bugs are being exploited, whether that touches their stack, and what changed since the last run.

- It reads public reports only. It doesn't scan or test anyone's systems.
- It doesn't write or host exploit code. Exploit-DB is one of the sources, because a public exploit is a reason to patch sooner, so some reference links lead there.
- Breach entries link to the filing, the leak record or the news story behind them. Claims from ransomware gangs' leak sites aren't used as a source.

Found a security problem in this project? See [SECURITY.md](SECURITY.md).

---

## What it does

Every 6 hours a GitHub Action:

1. **Collects** vulnerability signals from 30+ public RSS/Atom feeds and the [CISA Known Exploited Vulnerabilities (KEV)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) catalog, including [GitHub Security Advisories](https://github.com/advisories) via the REST API
2. **Filters** for zero-day keywords, actively-exploited indicators, and CVE references — deduplicating across sources. Any CVE cited by any feed is checked against the full CISA KEV catalog (`in_kev`) and scored with [FIRST EPSS](https://www.first.org/epss/), no API key needed
3. **Lists breach disclosures**: which companies said they got hacked, from Have I Been Pwned and news headlines, plus SEC filings if you turn them on (see [Breach disclosures](#breach-disclosures))
4. **Tracks what changed** since the last run: a rolling 14-day watchlist (`state/last_run.json`) is re-checked every run, and a CVE you already saw that **entered KEV**, whose **EPSS crossed 10% or 50%**, or that is a **new My Stack hit** is listed under "Changed since last run"
5. **Keeps score against CISA KEV** ("Beat KEV"): every KEV addition since go-live is checked against the first report here that said the CVE was being exploited, and the panel at the top of the report and dashboard says how often, and by how many days, Zero Day Pulse saw it first (see [Beat KEV scoreboard](#beat-kev-scoreboard))
6. **Publishes** a Markdown + JSON report committed to this repo, an HTML dashboard deployed to GitHub Pages, and updates the body of one tracking issue in place, commenting only when something changed

```
RSS feeds + CISA KEV
        │
        ▼ pulse/feeds.py
  Feed collector (30+ sources)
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
  → GitHub Pages + repo commit
```

---

## Beat KEV scoreboard

Measures one claim: *does Zero Day Pulse see exploitation before CISA KEV lists it?*

- **Signal:** a non-KEV entry whose own title + summary plainly says it is being exploited (`pulse/claims.py`), citing at most 2 CVEs, for a CVE not yet in KEV. The first one per CVE is stored in `state/first_signal.json` (180 days, max 5000).
- **Rows:** every run walks the whole KEV catalog; each CVE added on or after the go-live date gets one write-once row in `state/kev_scoreboard.jsonl`: **earlier** (seen ≥ 1 day before `dateAdded`), **same day/late**, or **missed**.
- **Numbers:** All and Edge (Fortinet, Ivanti, Cisco, Palo Alto Networks, Citrix, SonicWall, Check Point, F5, Juniper) over 30 and 90 days: % earlier, median/max lead, same day/late and missed. The first 14 days after go-live and old CVEs (CVE year more than 1 year before the KEV year) are excluded but counted. Windows with fewer than 10 counted additions show "collecting data since <go-live>".
- **Corrections:** rows are never edited. Mistakes found by hand are listed with a reason and link in [`config/scoreboard_corrections.yaml`](config/scoreboard_corrections.yaml) and applied when the numbers are computed.
- **Caveats:** a vendor saying a bug "may have been exploited" counts as a report of exploitation. Zero-days reported before a CVE ID exists can't be matched and count as missed; so do signals pruned before KEV lists the CVE. Lead is in whole days (±1).
- **Raw numbers:** [`scoreboard.json`](https://peleduri.github.io/zero-day-pulse/scoreboard.json) on Pages.

---

## Breach disclosures

Who got hacked, in its own section of the report and dashboard, and under `breaches` in `latest.json`.

| Source | What gets listed |
|---|---|
| [SEC EDGAR](https://www.sec.gov/edgar/search/) | Every 8-K or 8-K/A with Item 1.05 (Material Cybersecurity Incidents) from the last 7 days. Written by the company itself. **Off by default:** needs a contact email, see below |
| [Have I Been Pwned](https://haveibeenpwned.com) | Verified breaches of 1M+ accounts added in the last 7 days. The hack itself can be older |
| Feeds tagged `news` | Headlines like "Acme confirms data breach" within the lookback window |

- Tune it under `breach_disclosures` in [`config/feeds.yaml`](config/feeds.yaml): window, minimum accounts, headline terms. Delete the section to turn it off.
- **SEC filings are off.** The SEC refuses automated clients that don't give a name and a contact email. To turn them on, set `sec_user_agent` to yours and `sec_enabled` to `true`. The config file is public, so use an address you don't mind sharing.
- **Limits:** headline matching has no company-size filter, and two outlets covering one breach show up twice. Companies that call an incident not material file under Item 8.01 instead, which isn't tracked.

---

## Threat context

Some stories matter but aren't vulnerabilities, like attackers using the ARTEX AI pentest framework. These get a short sourced blurb and their latest headlines, and cards that name them get a "Mentions ARTEX" badge.

- Configured under `campaigns` in [`config/feeds.yaml`](config/feeds.yaml). Delete the section to turn it off.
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
| [Protect AI](https://protectai.com/blog) | RSS | MLSecOps research |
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

Feed list and all keywords are fully configurable in [`config/feeds.yaml`](config/feeds.yaml) — no code changes needed.

To highlight what you actually run, list products, vendors or languages under `my_stack` in the same file (e.g. `nginx`, `eks`, `openssl`). Matching is case-insensitive and whole-word (`eks` matches "Amazon EKS", not "weeks") against the title, summary, tags, KEV vendor/product and AI-reported affected products. Matches get a **My Stack** section at the top of the dashboard and Markdown report. The repo ships with a fictional example stack; replace it with yours. With `my_stack: []` nothing stack-related is shown.

---

## Fork & run your own instance

### 1. Fork this repository

### 2. Enable GitHub Pages

**Settings → Pages → Source → GitHub Actions**

### 3. Create the tracking issue label

**Issues → Labels → New label** — name: `zero-day-pulse`, color: `#e11d48`

### 4. Trigger the first run

**Actions → Zero Day Pulse → Run workflow**

Your dashboard will be live at `https://<your-username>.github.io/zero-day-pulse/`.

---

## Run locally

```bash
git clone https://github.com/peleduri/zero-day-pulse
cd zero-day-pulse
pip install -r requirements.txt

python main.py --lookback-hours 48
```

Reports are written to `reports/latest.md` and `reports/latest.json`.

Run the tests (offline, HTTP mocked; pytest runs both the pytest and the `unittest` suites — CI runs this before the pipeline):

```bash
pip install -r requirements-dev.txt
python -m pytest tests/
```

### CLI options

| Flag | Default | Description |
|---|---|---|
| `--lookback-hours` | `24` | How far back to collect entries |
| `--output-dir` | `reports` | Output directory for reports |
| `--state-file` | `$PULSE_STATE_PATH` or `state/last_run.json` | Watchlist state for "what changed" (no file = baseline run, no changes) |
| `--signals-file` | `$PULSE_SIGNALS_PATH` or `state/first_signal.json` | Beat KEV first signal per CVE |
| `--scoreboard-file` | `$PULSE_SCOREBOARD_PATH` or `state/kev_scoreboard.jsonl` | Beat KEV rows (no file = go-live today) |

---

## Project structure

```
zero-day-pulse/
├── .github/workflows/
│   └── zero-day-pulse.yml   # Scheduled GitHub Action (every 6h)
├── config/
│   └── feeds.yaml           # Feed URLs and zero-day keywords
├── pulse/
│   ├── feeds.py             # RSS/Atom + CISA KEV collection
│   ├── intel.py             # CISA KEV catalog lookup + FIRST EPSS scores
│   ├── filter.py            # Zero-day signal detection, dedup & sort
│   ├── breaches.py          # Breach disclosures: SEC 8-K, HIBP, headlines
│   ├── campaigns.py         # Threat context: blurbs + headlines for tracked tools/actors
│   ├── report.py            # HTML dashboard + MD/JSON generation
│   ├── state.py             # Watchlist state + "what changed" diff
│   ├── scoreboard.py        # Beat KEV lead-time scoreboard
│   └── urls.py              # Shared http/https-only URL check
├── tests/                   # test suite (python -m pytest tests/)
├── docs/
│   ├── index.html           # GitHub Pages dashboard (auto-generated)
│   └── scoreboard.json      # Beat KEV numbers (auto-generated)
├── reports/
│   ├── latest.md            # Latest report (Markdown)
│   ├── latest.json          # Latest report (JSON, includes `changes`, `breaches`, `campaigns`)
│   └── changes.json         # This run's change list, stamped with run_id
├── state/
│   ├── last_run.json        # Rolling 14-day CVE watchlist (created by the first run)
│   ├── first_signal.json    # Beat KEV: first zero-day signal per CVE
│   └── kev_scoreboard.jsonl # Beat KEV: go-live header + one row per KEV addition
└── main.py                  # CLI entry point
```

---

## Security

This tool fetches content from external sources and renders it publicly. The following mitigations are in place:

- **XSS**: All external content is HTML-escaped before rendering; `javascript:` and `data:` URL schemes are blocked
- **XML bomb / XXE**: Feed parsing uses [`defusedxml`](https://github.com/tiran/defusedxml)
- **Supply chain**: All GitHub Actions are pinned to immutable commit SHAs; Python dependencies are pinned with `==`
- **Shell injection**: `workflow_dispatch` inputs are passed via environment variables, never interpolated into shell commands
- **Secrets**: none. The pipeline uses no API keys

---

## Contributing

Pull requests are welcome. To add a new feed, edit [`config/feeds.yaml`](config/feeds.yaml) — no Python changes needed. To add new zero-day keywords, update the `zero_day_keywords` list in the same file.

Please open an issue before submitting large changes.

---

## License

[MIT](LICENSE) — free to fork, modify, and run your own instance.
