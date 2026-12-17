# Zero Day Pulse

> **Generated:** 2026-12-17 21:35 UTC &nbsp;|&nbsp; **Total:** 14 &nbsp;|&nbsp; 🔴 KEV: 8 &nbsp;|&nbsp; 📈 High EPSS: 4 &nbsp;|&nbsp; 🟠 Zero-Day: 3 &nbsp;|&nbsp; 🟡 High: 3 &nbsp;|&nbsp; 🎯 My Stack: 5 &nbsp;|&nbsp; ✨ Enriched: 0

---

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 35 · Earlier 2 (6%) · Median lead 16d · Max lead 21d · Same day/late 1 · Missed 32
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- Excluded: 28 warm-up, 8 old CVEs

**Last 90 days**  
- All: Counted 35 · Earlier 2 (6%) · Median lead 16d · Max lead 21d · Same day/late 1 · Missed 32
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- Excluded: 28 warm-up, 8 old CVEs

**Biggest leads (90 days)**

- CVE-2026-123903 Broadcom +21d ← The Hacker News Security <https://thehackernews.com/2026/11/vmware-vcenter-hit-by-another-critical.html>
- CVE-2026-58072 Veeam +11d ← The Hacker News Security <https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html>

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

## 🎯 My Stack Highlights

- 🔴 CISA KEV — MONAILabel: Path traversal in datastore upload endpoints allows arbitrary file write — `CVE-2026-133968` — EPSS 78% — `aws`
- 🔴 CISA KEV — Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability — `CVE-2026-145705` — EPSS 75% — `windows`
- 🔴 CISA KEV — Hackers Exploit Critical FortiWeb Flaw to Plant Admin Backdoors that Survive Patching — `CVE-2026-142383` — EPSS 5% — `fortinet`
- 🟡 High Severity — Vulnerabilities in nginx Affecting Cisco Products: November 2026 — `CVE-2026-113425`, `CVE-2026-121810`, `CVE-2026-123007`, `CVE-2026-123633`, `CVE-2026-123634` — EPSS 49% — `nginx`
- 🟠 Zero-Day — Your 2027 Security Priorities: A Plan for the First 90 Days — _No CVE_ — EPSS n/a — `outlook`

---

## 1. 🔴 CISA KEV — CVE-2026-131524: Frequently asked questions about the Cisco Secure Firewall ASA and FTD VPN web server RCE vulnerability

**CVE:** `CVE-2026-131524` | `CVE-2026-131525` | `CVE-2026-131526` | `CVE-2026-131527` | `CVE-2026-131529` | `CVE-2026-20349` | `CVE-2026-76418` | `CVE-2025-20333` | `CVE-2025-20362` &nbsp;|&nbsp; **Source:** Tenable Security Research &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 86.9% (percentile 100%)
**KEV:** in catalog, due 2025-09-26
**Reference:** <https://www.tenable.com/blog/cve-2026-131524-frequently-asked-questions-about-the-cisco-secure-firewall-asa-and-ftd-vpn-web>

> CVE-2026-131524, a maximum severity heap-based buffer overflow in the VPN web server of Cisco Secure Firewall ASA and FTD Software, could allow an unauthenticated attacker to execute code as root, and Cisco says it has been exploited in the wild. Key takeaways CVE-2026-131524 is a CVSS 10.0 heap-based buffer overflow in the VPN web server of Cisco Secure Firewall Adaptive Security Appliance (ASA) …

---

## 2. 🔴 CISA KEV — Hackers Exploit Critical FortiWeb Flaw to Plant Admin Backdoors that Survive Patching

**CVE:** `CVE-2026-142383` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 4.8% (percentile 92%)
**KEV:** in catalog, due 2026-12-19
**My Stack:** `fortinet`
**Reference:** <https://thehackernews.com/2026/12/hackers-exploit-critical-fortiweb-flaw.html>

> A newly patched critical security flaw impacting Fortinet FortiWeb has come under active exploitation in the wild.

The vulnerability, tracked as CVE-2026-142383 (CVSS score: 9.8), refers to a path traversal flaw in the GUI component of FortiWeb that could allow a remote unauthenticated attacker to bypass authentication and execute any requests as an administrator.

Patches for the vulnerability

---

## 3. 🔴 CISA KEV — Outpacing a Zero-Day Outbreak: How Continuous Red Teaming Contained the NemesIIS Threat

**CVE:** `CVE-2026-142748` &nbsp;|&nbsp; **Source:** Rapid7 Blog &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 99.8% (percentile 100%)
**KEV:** in catalog, due 2026-12-12 · ☠️ known ransomware use
**Reference:** <https://www.rapid7.com/blog/post/so-outpacing-zero-day-outbreaks-continuous-red-teaming-contained-nemesiis-threat>

> Trevor O&#x27;Donnal is Vector Command Pod 2 Lead at Rapid7. When the NemesIIS vulnerability was disclosed overnight on December 9, security leaders worldwide woke up to a worst-case scenario. A single, specially crafted request to a public-facing Microsoft IIS web server gave attackers trivial remote code execution. Within hours, threat actors were using AI to weaponize exploits at scale. For CIS…

---

## 4. 🔴 CISA KEV — CVE-2026-151754 — Barracuda Email Security Gateway OS Command Injection Vulnerability

**CVE:** `CVE-2026-151754` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 1.1% (percentile 68%)
**KEV:** in catalog, due 2026-12-20
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-151754>

> Vendor: Barracuda Networks | Product: Email Security Gateway (ESG). Barracuda Email Security Gateway (ESG) contains an OS command injection vulnerability that allows an unauthenticated remote attacker with access to the web interface to execute arbitrary operating system commands. Successful exploitation may result in root-level access to the appliance. Required action: Apply mitigations in accord…

---

## 5. 🔴 CISA KEV — MONAILabel: Path traversal in datastore upload endpoints allows arbitrary file write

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

## 6. 🔴 CISA KEV — Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability

**CVE:** `CVE-2026-145705` &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 74.6% (percentile 100%)
**KEV:** in catalog, due 2026-12-19
**My Stack:** `windows`
**Reference:** <https://www.securityweek.com/microsoft-flags-in-the-wild-exploitation-of-iis2bleed-vulnerability/>

> Tracked as CVE-2026-145705, the HTTP.sys driver flaw allows remote, unauthenticated attackers to view memory from a privileged process. The post Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability appeared first on SecurityWeek .

---

## 7. 🔴 CISA KEV — CVE-2026-154269 — Drupal Core Missing Authorization Vulnerability

**CVE:** `CVE-2026-154269` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-17
**KEV:** in catalog, due 2026-12-20
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-154269>

> Vendor: Drupal | Product: Core. Drupal Core contains a missing authorization vulnerability in the JSON:API component that does not sufficiently enforce access restrictions on certain data and values. An unauthenticated remote attacker could exploit this vulnerability to access and disclose information that should otherwise be restricted. Required action: Apply mitigations in accordance with vendor…

---

## 8. 🔴 CISA KEV — CVE-2026-133146 — Ping Identity PingAM Incomplete List of Disallowed Inputs Vulnerability

**CVE:** `CVE-2026-133146` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-17
**KEV:** in catalog, due 2026-12-20
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-133146>

> Vendor: Ping Identity | Product: PingAM. Ping Identity PingAM contains an incomplete list of disallowed inputs vulnerability that could allow an attacker to register a username matching a reserved identity and gain temporary, unintended elevated access. The issue affects default, unhardened self-hosted deployments when self-service registration is exposed in the top-level realm, including certain …

---

## 9. 🟠 Zero-Day — Your 2027 Security Priorities: A Plan for the First 90 Days

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Rapid7 Blog &nbsp;|&nbsp; **Published:** 2026-12-17
**My Stack:** `outlook`
**Reference:** <https://www.rapid7.com/blog/post/it-2027-security-priorities-first-90-days>

> Your team may be responsible for controlling AI access, investigating suspicious activity, and fixing exposures, while the authority to approve changes sits elsewhere in the business. Making progress in the first quarter means getting the right people involved, agreeing what they can deliver, and deciding how you’ll test whether it works. In Rapid7’s 2027 Security Predictions webinar , now viewabl…

---

## 10. 🟠 Zero-Day — Drupal Warns of Actively Exploited Critical JSON:API Flaw That Can Expose Restricted Data

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-17
**Reference:** <https://thehackernews.com/2026/12/drupal-warns-of-actively-exploited.html>

> Attackers are exploiting a critical vulnerability in Drupal&#x27;s core JSON:API module that can expose restricted site data, the Drupal security team said yesterday.

The module gives applications a web interface to site content, and only sites with it installed are affected. Fixed versions were released yesterday for the three supported branches and, as an exception, for Drupal 10, which reached

---

## 11. 🟠 Zero-Day — The Future of OAuth Threats

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Unit 42 (Palo Alto) &nbsp;|&nbsp; **Published:** 2026-12-16
**Reference:** <https://unit42.paloaltonetworks.com/future-of-oauth-threats/>

> Static OAuth tokens leave AI agents vulnerable to prompt injection hijacks. Read Unit 42’s analysis on securing workflows by verifying execution intent. The post The Future of OAuth Threats appeared first on Unit 42 .

---

## 12. 🟡 High Severity — Vulnerabilities in nginx Affecting Cisco Products: November 2026

**CVE:** `CVE-2026-113425` | `CVE-2026-121810` | `CVE-2026-123007` | `CVE-2026-123633` | `CVE-2026-123634` &nbsp;|&nbsp; **Source:** Cisco Security Advisories (PSIRT) &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 48.8% (percentile 99%)
**My Stack:** `nginx`
**Reference:** <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerabilities%20in%20nginx%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>

> On November 18, 2026, nginx announced the availability of a fix for multiple critical vulnerabilities in nginx that could lead to remote code execution. These vulnerabilities affect nginx releases 1.9.5 through 1.31.8 and is fixed in releases 1.31.9 (mainline) and 1.30.7 (stable). These vulnerabilities were identified by the following CVEs: CVE-2026-113425: NGINX ngx_mail_proxy_module vulnerabilit…

---

## 13. 🟡 High Severity — AVideo: SSRF in encoder URL fetch after incomplete fix

**CVE:** `CVE-2026-27732` | `CVE-2026-39370` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 0.3% (percentile 21%)
**Reference:** <https://github.com/advisories/GHSA-fr98-mjq9-7jmj>

> ## Summary
AVideo&#x27;s encoder download-by-URL flow was hardened for SSRF (CVE-2026-27732 -&gt; CVE-2026-39370) by adding an
unconditional `isSSRFSafeURL()` check and a DNS-pinned, per-redirect-validated fetch (`ssrfPinnedFetchToFile`).
However, a fallback added in the same hardening retries the fetch **without the DNS pin** when the pinned attempt
fails. The unpinned call routes into `ssrfPinne…

---

## 14. 🟡 High Severity — Four Roads to Root: Local Privilege Escalation in Zimbra (Part 4)

**CVE:** `CVE-2026-50057` | `CVE-2026-50056` | `CVE-2026-93645` | `CVE-2026-93640` | `CVE-2026-93647` | `CVE-2026-93643` | `CVE-2026-73571` &nbsp;|&nbsp; **Source:** Rapid7 Blog &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 1.0% (percentile 63%)
**Reference:** <https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4>

> Overview Rapid7 reported more than 80 vulnerabilities during its assessment of Zimbra Collaboration Suite (ZCS). Part 1 covered account compromise, email impersonation and unauthorized mailbox access, while Part 2 followed malicious email into the signed-in web client. Part 3 examined Zimbra&#x27;s document services and reached command execution as the Unix account zimbra . This final post continu…

---
