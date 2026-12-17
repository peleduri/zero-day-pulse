# Zero Day Pulse

> **Generated:** 2026-12-17 12:00 UTC &nbsp;|&nbsp; **Total:** 12 &nbsp;|&nbsp; 🔴 KEV: 5 &nbsp;|&nbsp; 📈 High EPSS: 4 &nbsp;|&nbsp; 🟠 Zero-Day: 5 &nbsp;|&nbsp; 🟡 High: 2 &nbsp;|&nbsp; 🎯 My Stack: 4 &nbsp;|&nbsp; ✨ Enriched: 0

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

## ⚡ Changed since last run (1)

- 🎯 New My Stack hit: CVE-2026-145705 [windows] — Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability <https://www.securityweek.com/microsoft-flags-in-the-wild-exploitation-of-iis2bleed-vulnerability/>

---

## 🎯 My Stack Highlights

- 🔴 CISA KEV — MONAILabel: Path traversal in datastore upload endpoints allows arbitrary file write — `CVE-2026-133968` — EPSS 78% — `aws`
- 🔴 CISA KEV — Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability — `CVE-2026-145705` — EPSS 77% — `windows`
- 🔴 CISA KEV — Hackers Exploit Critical FortiWeb Flaw to Plant Admin Backdoors that Survive Patching — `CVE-2026-142383` — EPSS 2% — `fortinet`
- 🟡 High Severity — New Linux &#x27;Dirty Wrap&#x27; Exploit Lets Unprivileged Users Gain Root Across Major Distributions — `CVE-2026-145930` — EPSS n/a — `docker`, `linux`

---

## 1. 🔴 CISA KEV — Hackers Exploit Critical FortiWeb Flaw to Plant Admin Backdoors that Survive Patching

**CVE:** `CVE-2026-142383` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 2.5% (percentile 85%)
**KEV:** in catalog, due 2026-12-19
**My Stack:** `fortinet`
**Reference:** <https://thehackernews.com/2026/12/hackers-exploit-critical-fortiweb-flaw.html>

> A newly patched critical security flaw impacting Fortinet FortiWeb has come under active exploitation in the wild.

The vulnerability, tracked as CVE-2026-142383 (CVSS score: 9.8), refers to a path traversal flaw in the GUI component of FortiWeb that could allow a remote unauthenticated attacker to bypass authentication and execute any requests as an administrator.

Patches for the vulnerability

---

## 2. 🔴 CISA KEV — Cisco Advance Notification for Publication of December 16, 2026, Security Advisories

**CVE:** `CVE-2026-131524` | `CVE-2026-131525` | `CVE-2026-131526` | `CVE-2026-131527` | `CVE-2026-131529` &nbsp;|&nbsp; **Source:** Cisco Security Advisories (PSIRT) &nbsp;|&nbsp; **Published:** 2026-12-16
**KEV:** in catalog, due 2026-12-19
**Reference:** <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-notice-j8koP0jH?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Cisco%20Advance%20Notification%20for%20Publication%20of%20December%2016,%202026,%20Security%20Advisories%26vs_k=1>

> On December 16, 2026, the Cisco Product Security Incident Response Team (PSIRT) published the following advisories: Cisco Security Advisory CVE ID Security Impact Rating CVSS Base Score Cisco Secure Firewall Adaptive Security Appliance and Secure Firewall Threat Defense Software VPN Web Server Remote Code Execution Vulnerability CVE-2026-131524 Critical 10.0 Cisco Secure Firewall Adaptive Security…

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

## 4. 🔴 CISA KEV — Vite: Network-exposed development server permits remote code execution

**CVE:** `CVE-2026-140097` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-16
**EPSS:** 56.4% (percentile 99%)
**KEV:** in catalog, due 2026-12-14
**Reference:** <https://github.com/advisories/GHSA-p4f5-76q4-ffq7>

> ### Summary

By sending an HTTP request to the dev server, a arbitrary code execution was possible.

### Impact

Only apps that match the following condition are affected:

- explicitly exposes the Vite dev server to the network (using `--host` or [`server.host` config option](https://vitejs.dev/config/server-options.html#server-host))

### Details

Vite&#x27;s resolver plugin has `__vite-browser-…

---

## 5. 🔴 CISA KEV — Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability

**CVE:** `CVE-2026-145705` &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-17
**EPSS:** 76.9% (percentile 100%)
**KEV:** in catalog, due 2026-12-19
**My Stack:** `windows`
**Reference:** <https://www.securityweek.com/microsoft-flags-in-the-wild-exploitation-of-iis2bleed-vulnerability/>

> Tracked as CVE-2026-145705, the HTTP.sys driver flaw allows remote, unauthenticated attackers to view memory from a privileged process. The post Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability appeared first on SecurityWeek .

---

## 6. 🟠 Zero-Day — Drupal Warns of Actively Exploited Critical JSON:API Flaw That Can Expose Restricted Data

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-17
**Reference:** <https://thehackernews.com/2026/12/drupal-warns-of-actively-exploited.html>

> Attackers are exploiting a critical vulnerability in Drupal&#x27;s core JSON:API module that can expose restricted site data, the Drupal security team said yesterday.

The module gives applications a web interface to site content, and only sites with it installed are affected. Fixed versions were released yesterday for the three supported branches and, as an exception, for Drupal 10, which reached

---

## 7. 🟠 Zero-Day — The Future of OAuth Threats

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Unit 42 (Palo Alto) &nbsp;|&nbsp; **Published:** 2026-12-16
**Reference:** <https://unit42.paloaltonetworks.com/future-of-oauth-threats/>

> Static OAuth tokens leave AI agents vulnerable to prompt injection hijacks. Read Unit 42’s analysis on securing workflows by verifying execution intent. The post The Future of OAuth Threats appeared first on Unit 42 .

---

## 8. 🟠 Zero-Day — Cisco warns of max severity ASA, FTD firewall flaw exploited in attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-16
**Reference:** <https://www.bleepingcomputer.com/news/security/cisco-warns-of-max-severity-asa-ftd-firewall-flaw-exploited-in-attacks/>

> Cisco is warning of a maximum-severity remote code execution vulnerability in its Secure Firewall ASA and FTD software that is being actively exploited and could allow hackers to take complete control of affected devices. [...]

---

## 9. 🟠 Zero-Day — CISA warns of critical VMware vCenter Server flaw exploited in attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-16
**Reference:** <https://www.bleepingcomputer.com/news/security/cisa-warns-of-critical-vmware-vcenter-server-flaw-exploited-in-attacks/>

> The U.S. Cybersecurity and Infrastructure Security Agency (CISA) is warning that attackers are exploiting two critical vulnerabilities in VMware vCenter Server and ONLYOFFICE Workspace to gain unauthenticated access and execute arbitrary commands. [...]

---

## 10. 🟠 Zero-Day — Test AI Systems from msfconsole: Metasploit Meets NVIDIA garak

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Rapid7 Blog &nbsp;|&nbsp; **Published:** 2026-12-16
**Reference:** <https://www.rapid7.com/blog/post/ai-test-systems-from-metasploit-msfconsole-nvidia-garak>

> If you already test networks with Metasploit , you can now test the AI services running on them from the same console. A new Metasploit plugin connects the framework to NVIDIA garak , the open-source LLM vulnerability scanner. You discover an AI endpoint, run garak probes against it, and keep the results in the Metasploit database next to the rest of your findings. Since 2003, Metasploit has been …

---

## 11. 🟡 High Severity — New Linux &#x27;Dirty Wrap&#x27; Exploit Lets Unprivileged Users Gain Root Across Major Distributions

**CVE:** `CVE-2026-145930` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-16
**My Stack:** `docker`, `linux`
**Reference:** <https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html>

> A newly disclosed flaw in the Linux kernel, called Dirty Wrap, lets an unprivileged local user gain root on affected systems. A security researcher also reported using it to escape from Docker containers to the host under certain conditions.

The flaw is tracked as CVE-2026-145930 and sits in kTLS, the part of the kernel that handles TLS encryption for programs. Its vulnerable code dates back to

---

## 12. 🟡 High Severity — Vulnerability in Oracle OpenJDK (Java4Shell) Affecting Cisco Products: November 2026

**CVE:** `CVE-2026-114938` &nbsp;|&nbsp; **Source:** Cisco Security Advisories (PSIRT) &nbsp;|&nbsp; **Published:** 2026-12-16
**EPSS:** 72.0% (percentile 99%)
**Reference:** <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerability%20in%20Oracle%20OpenJDK%20(Java4Shell)%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>

> On November 17, 2026, Oracle announced the availability of fixes for a vulnerability in OpenJDK that could lead to remote code execution identified by CVE-2026-114938. The vulnerability affects OpenJDK Java 17.0.6 and later on x86-64 platforms when processing Base64 encoded content. For more information, see the Oracle Critical Security Patch Update Advisory - November 2026 and the OpenJDK Vulnera…

---
