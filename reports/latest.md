# Zero Day Pulse

> **Generated:** 2026-12-17 17:42 UTC &nbsp;|&nbsp; **Total:** 11 &nbsp;|&nbsp; 🔴 KEV: 5 &nbsp;|&nbsp; 📈 High EPSS: 3 &nbsp;|&nbsp; 🟠 Zero-Day: 4 &nbsp;|&nbsp; 🟡 High: 2 &nbsp;|&nbsp; 🎯 My Stack: 5 &nbsp;|&nbsp; ✨ Enriched: 0

---

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 32 · Earlier 2 (6%) · Median lead 16d · Max lead 21d · Same day/late 1 · Missed 29
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- Excluded: 28 warm-up, 8 old CVEs

**Last 90 days**  
- All: Counted 32 · Earlier 2 (6%) · Median lead 16d · Max lead 21d · Same day/late 1 · Missed 29
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- Excluded: 28 warm-up, 8 old CVEs

**Biggest leads (90 days)**

- CVE-2026-123903 Broadcom +21d ← The Hacker News Security <https://thehackernews.com/2026/11/vmware-vcenter-hit-by-another-critical.html>
- CVE-2026-58072 Veeam +11d ← The Hacker News Security <https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html>

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

## ⚡ Changed since last run (5)

- 📈 CVE-2023-45648 EPSS 6% → 25% (crossed 10%)
- 📈 CVE-2024-37152 EPSS 2% → 19% (crossed 10%)
- 📈 CVE-2025-4388 EPSS 4% → 17% (crossed 10%)
- 📈 CVE-2025-54249 EPSS 2% → 25% (crossed 10%)
- 📈 CVE-2026-131530 EPSS 10% → 10% (crossed 10%)

---

## 🎯 My Stack Highlights

- 🔴 CISA KEV — MONAILabel: Path traversal in datastore upload endpoints allows arbitrary file write — `CVE-2026-133968` — EPSS 78% — `aws`
- 🔴 CISA KEV — Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability — `CVE-2026-145705` — EPSS 75% — `windows`
- 🔴 CISA KEV — Hackers Exploit Critical FortiWeb Flaw to Plant Admin Backdoors that Survive Patching — `CVE-2026-142383` — EPSS 5% — `fortinet`
- 🟡 High Severity — New Linux &#x27;Dirty Wrap&#x27; Exploit Lets Unprivileged Users Gain Root Across Major Distributions — `CVE-2026-145930` — EPSS 1% — `docker`, `linux`
- 🟠 Zero-Day — Your 2027 Security Priorities: A Plan for the First 90 Days — _No CVE_ — EPSS n/a — `outlook`

---

## 1. 🔴 CISA KEV — Hackers Exploit Critical FortiWeb Flaw to Plant Admin Backdoors that Survive Patching

**CVE:** `CVE-2026-142383` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 4.8% (percentile 92%)
**KEV:** in catalog, due 2026-12-19
**My Stack:** `fortinet`
**Reference:** <https://thehackernews.com/2026/12/hackers-exploit-critical-fortiweb-flaw.html>

> A newly patched critical security flaw impacting Fortinet FortiWeb has come under active exploitation in the wild.

The vulnerability, tracked as CVE-2026-142383 (CVSS score: 9.8), refers to a path traversal flaw in the GUI component of FortiWeb that could allow a remote unauthenticated attacker to bypass authentication and execute any requests as an administrator.

Patches for the vulnerability

---

## 2. 🔴 CISA KEV — Outpacing a Zero-Day Outbreak: How Continuous Red Teaming Contained the NemesIIS Threat

**CVE:** `CVE-2026-142748` &nbsp;|&nbsp; **Source:** Rapid7 Blog &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 99.8% (percentile 100%)
**KEV:** in catalog, due 2026-12-12 · ☠️ known ransomware use
**Reference:** <https://www.rapid7.com/blog/post/so-outpacing-zero-day-outbreaks-continuous-red-teaming-contained-nemesiis-threat>

> Trevor O&#x27;Donnal is Vector Command Pod 2 Lead at Rapid7. When the NemesIIS vulnerability was disclosed overnight on December 9, security leaders worldwide woke up to a worst-case scenario. A single, specially crafted request to a public-facing Microsoft IIS web server gave attackers trivial remote code execution. Within hours, threat actors were using AI to weaponize exploits at scale. For CIS…

---

## 3. 🔴 CISA KEV — MONAILabel: Path traversal in datastore upload endpoints allows arbitrary file write

**CVE:** `CVE-2026-133968` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-16
**EPSS:** 78.2% (percentile 100%)
**KEV:** in catalog, due 2026-11-26
**My Stack:** `aws`
**Reference:** <https://github.com/advisories/GHSA-qc22-rmgc-vg94>

> Originally reported by @aws-sec-vdp at https://github.com/Project-MONAI/MONAI/security/advisories/GHSA-cxx7-378q-5622

Solved here (https://github.com/Project-MONAI/MONAILabel/pull/1915) and re-reported to generate CVE in the correct repository. 
### Impact

The `PUT /datastore/image` endpoint accepts a caller-controlled `image` query parameter that is used as the image ID without validation. `Loc…

---

## 4. 🔴 CISA KEV — Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls

**CVE:** `CVE-2026-131524` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-16
**EPSS:** 9.4% (percentile 96%)
**KEV:** in catalog, due 2026-12-19
**Reference:** <https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html>

> A critical flaw in Cisco Secure Firewall ASA and FTD software has been exploited in the wild, Cisco warned yesterday.

Tracked as CVE-2026-131524 (CVSS score: 10.0), the bug could allow a remote attacker with no login access to run code as root or crash the device. It sits in the VPN web server, which runs when remote-access VPN is turned on.

The company said it learned of the attacks in

---

## 5. 🔴 CISA KEV — Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability

**CVE:** `CVE-2026-145705` &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 74.6% (percentile 100%)
**KEV:** in catalog, due 2026-12-19
**My Stack:** `windows`
**Reference:** <https://www.securityweek.com/microsoft-flags-in-the-wild-exploitation-of-iis2bleed-vulnerability/>

> Tracked as CVE-2026-145705, the HTTP.sys driver flaw allows remote, unauthenticated attackers to view memory from a privileged process. The post Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability appeared first on SecurityWeek .

---

## 6. 🟠 Zero-Day — Your 2027 Security Priorities: A Plan for the First 90 Days

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Rapid7 Blog &nbsp;|&nbsp; **Published:** 2026-12-17
**My Stack:** `outlook`
**Reference:** <https://www.rapid7.com/blog/post/it-2027-security-priorities-first-90-days>

> Your team may be responsible for controlling AI access, investigating suspicious activity, and fixing exposures, while the authority to approve changes sits elsewhere in the business. Making progress in the first quarter means getting the right people involved, agreeing what they can deliver, and deciding how you’ll test whether it works. In Rapid7’s 2027 Security Predictions webinar , now viewabl…

---

## 7. 🟠 Zero-Day — Drupal Warns of Actively Exploited Critical JSON:API Flaw That Can Expose Restricted Data

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-17
**Reference:** <https://thehackernews.com/2026/12/drupal-warns-of-actively-exploited.html>

> Attackers are exploiting a critical vulnerability in Drupal&#x27;s core JSON:API module that can expose restricted site data, the Drupal security team said yesterday.

The module gives applications a web interface to site content, and only sites with it installed are affected. Fixed versions were released yesterday for the three supported branches and, as an exception, for Drupal 10, which reached

---

## 8. 🟠 Zero-Day — The Future of OAuth Threats

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Unit 42 (Palo Alto) &nbsp;|&nbsp; **Published:** 2026-12-16
**Reference:** <https://unit42.paloaltonetworks.com/future-of-oauth-threats/>

> Static OAuth tokens leave AI agents vulnerable to prompt injection hijacks. Read Unit 42’s analysis on securing workflows by verifying execution intent. The post The Future of OAuth Threats appeared first on Unit 42 .

---

## 9. 🟠 Zero-Day — Cisco warns of max severity ASA, FTD firewall flaw exploited in attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-16
**Reference:** <https://www.bleepingcomputer.com/news/security/cisco-warns-of-max-severity-asa-ftd-firewall-flaw-exploited-in-attacks/>

> Cisco is warning of a maximum-severity remote code execution vulnerability in its Secure Firewall ASA and FTD software that is being actively exploited and could allow hackers to take complete control of affected devices. [...]

---

## 10. 🟡 High Severity — Four Roads to Root: Local Privilege Escalation in Zimbra (Part 4)

**CVE:** `CVE-2026-50057` | `CVE-2026-50056` | `CVE-2026-93645` | `CVE-2026-93640` | `CVE-2026-93647` | `CVE-2026-93643` | `CVE-2026-73571` &nbsp;|&nbsp; **Source:** Rapid7 Blog &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 1.0% (percentile 63%)
**Reference:** <https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4>

> Overview Rapid7 reported more than 80 vulnerabilities during its assessment of Zimbra Collaboration Suite (ZCS). Part 1 covered account compromise, email impersonation and unauthorized mailbox access, while Part 2 followed malicious email into the signed-in web client. Part 3 examined Zimbra&#x27;s document services and reached command execution as the Unix account zimbra . This final post continu…

---

## 11. 🟡 High Severity — New Linux &#x27;Dirty Wrap&#x27; Exploit Lets Unprivileged Users Gain Root Across Major Distributions

**CVE:** `CVE-2026-145930` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-16
**EPSS:** 0.9% (percentile 61%)
**My Stack:** `docker`, `linux`
**Reference:** <https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html>

> A newly disclosed flaw in the Linux kernel, called Dirty Wrap, lets an unprivileged local user gain root on affected systems. A security researcher also reported using it to escape from Docker containers to the host under certain conditions.

The flaw is tracked as CVE-2026-145930 and sits in kTLS, the part of the kernel that handles TLS encryption for programs. Its vulnerable code dates back to

---
