# Zero Day Pulse

> **Generated:** 2026-12-22 04:39 UTC &nbsp;|&nbsp; **Total:** 8 &nbsp;|&nbsp; 🔴 KEV: 2 &nbsp;|&nbsp; 📈 High EPSS: 2 &nbsp;|&nbsp; 🟠 Zero-Day: 1 &nbsp;|&nbsp; 🟡 High: 5 &nbsp;|&nbsp; 🎯 My Stack: 3 &nbsp;|&nbsp; ✨ Enriched: 0

---

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 45 · Earlier 2 (4%) · Median lead 16d · Max lead 21d · Same day/late 1 · Missed 42
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- Excluded: 20 warm-up, 8 old CVEs

**Last 90 days**  
- All: Counted 45 · Earlier 2 (4%) · Median lead 16d · Max lead 21d · Same day/late 1 · Missed 42
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- Excluded: 28 warm-up, 8 old CVEs

**Biggest leads (90 days)**

- CVE-2026-123903 Broadcom +21d ← The Hacker News Security <https://thehackernews.com/2026/11/vmware-vcenter-hit-by-another-critical.html>
- CVE-2026-58072 Veeam +11d ← The Hacker News Security <https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html>

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

## ⚡ Changed since last run (1)

- 🎯 New My Stack hit: CVE-2026-137940 [python] — Pillow: ImageMath integer division and modulo can trigger a hardware exception <https://github.com/advisories/GHSA-rr9w-vmjp-9cg9>

---

## 🎯 My Stack Highlights

- 🟡 High Severity — Vulnerabilities in nginx Affecting Cisco Products: November 2026 — `CVE-2026-113425`, `CVE-2026-121810`, `CVE-2026-123007`, `CVE-2026-123633`, `CVE-2026-123634` — EPSS 91% — `nginx`
- 🟡 High Severity — numcodecs: Arbitrary code execution when decoding data with the Pickle codec — `CVE-2026-149205` — EPSS 1% — `python`
- 🟡 High Severity — Pillow: ImageMath integer division and modulo can trigger a hardware exception — `CVE-2026-137940` — EPSS <1% — `python`

---

## 1. 🔴 CISA KEV — 21st December– Threat Intelligence Report

**CVE:** `CVE-2026-131524` | `CVE-2026-127507` | `CVE-2026-151084` &nbsp;|&nbsp; **Source:** Check Point Research &nbsp;|&nbsp; **Published:** 2026-12-21
**EPSS:** 9.8% (percentile 96%)
**KEV:** in catalog, due 2026-12-19
**Reference:** <https://research.checkpoint.com/2026/21st-december-threat-intelligence-report/>

> For the latest discoveries in cyber research for the week of 21st December, please download our Threat Intelligence Bulletin. TOP ATTACKS AND BREACHES The U.S. Social Security Administration suspended digital connections to state agencies after AI-backed attacks disrupted 17 state unemployment systems, aiming to prevent incidents from spreading through systems used to verify applicants’ identities…

---

## 2. 🔴 CISA KEV — How One Script Turned Thousands of Honeypot Events Into Attack Observations [Guest Diary], (Mon, Dec 21st)

**CVE:** `CVE-2025-55182` | `CVE-2018-14714` &nbsp;|&nbsp; **Source:** SANS Internet Storm Center &nbsp;|&nbsp; **Published:** 2026-12-21
**EPSS:** 99.7% (percentile 100%)
**KEV:** in catalog, due 2025-12-12 · ☠️ known ransomware use
**Reference:** <https://isc.sans.edu/diary/rss/33644>

> [This is a Guest Diary by Alain Jesulus (The Tech Dr.), an ISC intern as part of the SANS.edu BACS program]

---

## 3. 🟠 Zero-Day — Apple Patches iPhone Zero-Day Vulnerability Suspected of Exploitation in Targeted Attacks

**CVE:** `CVE-2026-145459` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-22
**Reference:** <https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html>

> Apple on Monday released a new version of iOS and iPadOS to address a security flaw that it said may have been exploited in sophisticated attacks.

The vulnerability, tracked as CVE-2026-145459 (CVSS score: 7.0), impacts MobileBackup and could allow arbitrary code execution when processing a maliciously crafted SQLite database.

The iPhone maker said the issue was addressed by restricting

---

## 4. 🟡 High Severity — Pillow: ImageMath integer division and modulo can trigger a hardware exception

**CVE:** `CVE-2026-137940` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.2% (percentile 15%)
**My Stack:** `python`
**Reference:** <https://github.com/advisories/GHSA-rr9w-vmjp-9cg9>

> ### Summary
ImageMath&#x27;s integer divide and modulo operators guard against a zero divisor but not against `INT32_MIN` divided by `-1`, which overflows and raises a hardware divide exception. A mode-`I` image carrying `INT32_MIN` is obtainable from a crafted TIFF, so an application that runs an ImageMath divide or modulo against a `-1` operand can be crashed.

### Details
The macros check only …

---

## 5. 🟡 High Severity — numcodecs: Arbitrary code execution when decoding data with the Pickle codec

**CVE:** `CVE-2026-149205` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-21
**EPSS:** 0.7% (percentile 55%)
**My Stack:** `python`
**Reference:** <https://github.com/advisories/GHSA-jqc8-qjfv-5m6r>

> ### Summary

The `numcodecs.pickles.Pickle` codec decodes data by calling `pickle.loads` on
the input buffer. Deserializing untrusted pickle data can execute arbitrary code
during decoding. Because the `Pickle` codec is registered by default and is
selected from the codec id stored in array metadata, a maliciously crafted
array can cause arbitrary code execution in the reading process the moment a…

---

## 6. 🟡 High Severity — ultrajson leaks objects returned by a recursive `default` handler

**CVE:** `CVE-2026-145573` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-21
**EPSS:** 0.7% (percentile 53%)
**Reference:** <https://github.com/advisories/GHSA-8g3h-c45c-7pg3>

> ### Summary

ultrajson leaks one reference on every failed `ujson.dumps()`/`ujson.dump()`/`ujson.encode()` call if it uses a `default=` handler and that handler recursively returns an unserializable object until ultrajson&#x27;s recursion limit kicks in.

### Details

ultrajson&#x27;s serialisation functions take an optional `default()` function to convert non-serialisable types into serialisable …

---

## 7. 🟡 High Severity — Vulnerabilities in nginx Affecting Cisco Products: November 2026

**CVE:** `CVE-2026-113425` | `CVE-2026-121810` | `CVE-2026-123007` | `CVE-2026-123633` | `CVE-2026-123634` &nbsp;|&nbsp; **Source:** Cisco Security Advisories (PSIRT) &nbsp;|&nbsp; **Published:** 2026-12-21
**EPSS:** 90.6% (percentile 100%)
**My Stack:** `nginx`
**Reference:** <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerabilities%20in%20nginx%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>

> On November 18, 2026, nginx announced the availability of a fix for multiple critical vulnerabilities in nginx that could lead to remote code execution. These vulnerabilities affect nginx releases 1.9.5 through 1.31.8 and is fixed in releases 1.31.9 (mainline) and 1.30.7 (stable). These vulnerabilities were identified by the following CVEs: CVE-2026-113425: NGINX ngx_mail_proxy_module vulnerabilit…

---

## 8. 🟡 High Severity — mysql2: SQL injection under the server&#x27;s NO_BACKSLASH_ESCAPES SQL mode

**CVE:** `CVE-2026-139877` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-21
**EPSS:** 0.8% (percentile 58%)
**Reference:** <https://github.com/advisories/GHSA-f763-mv98-7rv9>

> ## Summary

When a MySQL server runs with the `NO_BACKSLASH_ESCAPES` SQL mode, `mysql2`&#x27;s
client-side escaping is unsafe and values passed to `connection.query()` are
vulnerable to SQL injection - including through the standard parameterised
`connection.query(&#x27;… WHERE x = ?&#x27;, [value])` pattern that is relied on as safe.

- **Root cause:** mysql2 escapes a single quote as `\&#x27;` r…

---
