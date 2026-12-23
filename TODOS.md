# TODOS

## Feeds

### VS Code Release Notes adds ~49 noisy entries per run

- **Priority:** P2
- **What:** `https://code.visualstudio.com/feed.xml` contributes ~49 raw entries every run (release notes, not advisories). Almost none pass the gate, but they inflate the raw count and the log.
- **Why:** Noise in the collection step makes real feed changes harder to spot, and any release note that mentions a CVE plus a broad keyword can slip through.
- **Pros:** Cleaner raw counts and logs; fewer accidental findings.
- **Cons:** Dropping it loses the (rare) VS Code security fix that is only announced in release notes; filtering per feed adds config surface.
- **Context:** Observed in pipeline logs. Options: drop the feed, replace it with a security-only source, or add a per-feed title filter in `config/feeds.yaml`.
- **Depends on / blocked by:** Nothing.

### Full Disclosure feed times out intermittently

- **Priority:** P4
- **What:** `seclists.org/rss/fulldisclosure.rss` intermittently exceeded the request timeout, then 20s; it returned 200 when re-probed. The limits are now 30s per read and 60s in total (`pulse/fetch.py`), so this may be gone. Check "Full Disclosure" in `docs/health.json` before doing anything.
- **Why:** A timed-out feed silently contributes nothing for that run. Two runs 2 minutes apart differed by one finding purely because of this.
- **Pros:** A retry (or a longer per-feed timeout) would stop findings appearing and disappearing between runs.
- **Cons:** Adds retry complexity to a pipeline that currently degrades gracefully; seclists is slow, not broken.
- **Context:** Observed twice by /qa on 2026-07-27 (`Read timed out. (read timeout=20)` in `pulse/feeds.py` `fetch_feed`). Low priority: the lookback is at least 24 hours, so the next run picks up a miss.
- **Depends on / blocked by:** Nothing.

## Forks

### Editing some shipped settings fails the tests

- **Priority:** P2
- **What:** the workflow runs the tests before each report, and some of them check values in `config/feeds.yaml`. Changing `sec_user_agent`, or deleting `breach_disclosures` or `campaigns`, turns them red.
- **Why:** the README asks forks to change `sec_user_agent`. A fork that does so gets no report until it edits the test too.
- **Pros:** forks could change settings without touching tests.
- **Cons:** the tests also guard this project's own values, so those checks need another home.
- **Context:** `tests/test_breaches.py`, `tests/test_campaigns.py`. The README tells forks what to change until then.
- **Depends on / blocked by:** Nothing.

## Completed

### Protect AI Blog feed is dead (404 on every run)

- **Completed:** 2026-12-23. Dropped: its newest post is from August 2025. AI/ML supply-chain coverage now rests on Checkmarx, HuggingFace and Trail of Bits. Feed health (`docs/health.json`) flags the next feed that dies.

### Rapid7 feed XML malformed (parse error)

- **Completed:** 2026-12-23. Now points at `https://www.rapid7.com/rss.xml`. Not yet tested live: check "Rapid7 Blog" in `docs/health.json` after the first run.

### Persistent seen-state across runs (snapshot → diff reports)

- **Completed:** 2026-11-17 in #13 ("What changed" alerts). A rolling per-CVE watchlist in `state/last_run.json` drives `entered_kev`, `epss_crossed` and `new_stack_hit` change alerts on the tracker issue; the report itself stays a snapshot of the lookback window.
