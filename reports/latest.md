# Zero Day Pulse

> **Generated:** 2026-12-19 11:10 UTC &nbsp;|&nbsp; **Total:** 6 &nbsp;|&nbsp; 🔴 KEV: 2 &nbsp;|&nbsp; 📈 High EPSS: 1 &nbsp;|&nbsp; 🟠 Zero-Day: 2 &nbsp;|&nbsp; 🟡 High: 2 &nbsp;|&nbsp; 🎯 My Stack: 0 &nbsp;|&nbsp; ✨ Enriched: 0

---

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 45 · Earlier 2 (4%) · Median lead 16d · Max lead 21d · Same day/late 1 · Missed 42
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- Excluded: 24 warm-up, 8 old CVEs

**Last 90 days**  
- All: Counted 45 · Earlier 2 (4%) · Median lead 16d · Max lead 21d · Same day/late 1 · Missed 42
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- Excluded: 28 warm-up, 8 old CVEs

**Biggest leads (90 days)**

- CVE-2026-123903 Broadcom +21d ← The Hacker News Security <https://thehackernews.com/2026/11/vmware-vcenter-hit-by-another-critical.html>
- CVE-2026-58072 Veeam +11d ← The Hacker News Security <https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html>

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

## 1. 🔴 CISA KEV — Hackers Exploit Eight Mitel MiCollab and MiVoice Flaws, Including Critical RCE Bugs

**CVE:** `CVE-2026-146888` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-18
**KEV:** in catalog, due 2026-12-21
**Reference:** <https://thehackernews.com/2026/12/hackers-exploit-eight-mitel-micollab.html>

> Mitel on Thursday confirmed that threat actors are exploiting eight vulnerabilities in MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI), days after it released an updated hardening script to help customers mitigate their exposure.

The list of exploited vulnerabilities is below -


  CVE-2026-146888 (CVSS score: 9.0) - A command injection vulnerability in the Audio, Web and

---

## 2. 🔴 CISA KEV — British tax agency was hacked and never told 8.5 million people their data was stolen

**CVE:** `CVE-2017-10271` &nbsp;|&nbsp; **Source:** The Record by Recorded Future &nbsp;|&nbsp; **Published:** 2026-12-18
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2022-08-10 · ☠️ known ransomware use
**Reference:** <https://therecord.media/british-tax-agency-hacked-and-never-told-victims>

> The Information Commission, Britain’s data protection watchdog, reprimanded HMRC on Friday over its failure to patch CVE-2017-10271 — an “easily exploitable” vulnerability in Oracle’s WebLogic server first disclosed in 2017.

---

## 3. 🟠 Zero-Day — New Barracuda ESG vulnerability exploited in zero-day attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-18
**Reference:** <https://www.bleepingcomputer.com/news/security/barracuda-patches-security-gateway-zero-day-exploited-in-attacks/>

> Barracuda Networks has released security patches to fix an Email Security Gateway (ESG) vulnerability exploited in command injection attacks. [...]

---

## 4. 🟠 Zero-Day — How to Prove Your AI Guardrails Stop Real Attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-18
**Reference:** <https://thehackernews.com/2026/12/how-to-prove-your-ai-guardrails-stop.html>

> Security teams test their firewalls, EDR systems, and email gateways on a schedule, because experience has taught them that a configured control is not necessarily an effective one.

The controls around AI applications haven&#x27;t progressed to the same standard yet. Most went into production configured, switched on, and reported as done, without facing a real prompt injection or jailbreak. And

---

## 5. 🟡 High Severity — CVE-2026-0340 Idira PAM Self-Hosted: Authenticated Remote Code Execution (Severity: MEDIUM)

**CVE:** `CVE-2026-0340` &nbsp;|&nbsp; **Source:** Palo Alto Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-19
**EPSS:** 0.7% (percentile 55%)
**Reference:** <https://security.paloaltonetworks.com/CVE-2026-0340>

---

## 6. 🟡 High Severity — TerriaJS Server allows server-side request forgery through incomplete reserved IP filtering

**CVE:** `CVE-2026-34583` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-18
**Reference:** <https://github.com/advisories/GHSA-r86g-382c-jjp2>

> The `blacklistedAddresses` array does not include all reserved and special-purpose IPv4 and IPv6 ranges. This allows direct-IP SSRF to certain non-global address spaces.

### Details

The current blacklist includes common private ranges but omits several important blocks.

#### Missing IPv4 ranges

* `0.0.0.0/8`
* `100.64.0.0/10` (Carrier-Grade NAT)
* `192.0.0.0/24`
* `192.0.2.0/24` (TEST-NET-1)
*…

---
