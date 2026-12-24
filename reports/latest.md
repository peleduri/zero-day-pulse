# Zero Day Pulse

_For defenders: what's being exploited, so you know what to patch first._

> **Generated:** 2026-12-24 20:39 UTC &nbsp;|&nbsp; **Total:** 13 &nbsp;|&nbsp; 🔴 KEV: 4 &nbsp;|&nbsp; 📈 High EPSS: 1 &nbsp;|&nbsp; 🟠 Zero-Day: 9 &nbsp;|&nbsp; 🟡 High: 0 &nbsp;|&nbsp; 🎯 My Stack: 2 &nbsp;|&nbsp; 🏴 Breaches: 15

---

## 🔥 Exploited now (8)

_In CISA KEV, reported as exploited, or marked as actively exploited by CISA or the EU list._

### 1. 🔴 CISA KEV — CVE-2026-156441 — Quantum CatDV Server Missing Authentication for Critical Function Vulnerability

**CVE:** `CVE-2026-156441` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 1.4% (percentile 74%)
**Also reported by:** The Hacker News Security <https://thehackernews.com/2026/12/hackers-exploit-two-quantum-catdv-zero.html>
**KEV:** in catalog, due 2026-12-26 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** Quantum CatDV: &lt; 10.8.1 → fixed in 10.8.1
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-156441>

> Vendor: Quantum \| Product: CatDV. Quantum CatDV Server contains a missing authentication for critical function vulnerability that allows a remote unauthenticated attacker to create a user account, including an administrator account, and use the account to obtain authenticated access to the application. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance w…

---

### 2. 🔴 CISA KEV — CVE-2026-125615 — Six Apart Movable Type OS Command Injection Vulnerability

**CVE:** `CVE-2026-125615` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 74.6% (percentile 100%)
**KEV:** in catalog, due 2026-12-26 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** Six Apart Ltd. Movable Type: all versions except the fixed ones → fixed in 9.3.2; 9.0.12; 8.8.8 \(by branch\) · Six Apart Ltd. Movable Type Advanced: all versions except the fixed ones → fixed in 9.3.2; 9.0.12; 8.8.8 \(by branch\) · Alfasado Inc. PowerCMS: &gt;= 7.00, &lt;= 7.2; &gt;= 6.00, &lt;= 6.84; &gt;= 5.00, &lt;= 5.44 → no fixed version listed
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-125615>

> Vendor: Six Apart \| Product: Movable Type. Six Apart Movable Type contains an OS command injection vulnerability in mt-wizard.cgi that allows an unauthenticated remote attacker to execute arbitrary operating system commands by sending a specially crafted request. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Securi…

---

### 3. 🔴 CISA KEV — CVE-2026-156442 — Quantum CatDV Server Improper Neutralization of Special Elements used in an SQL Command Vulnerability

**CVE:** `CVE-2026-156442` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 0.9% (percentile 61%)
**KEV:** in catalog, due 2026-12-26 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** Quantum CatDV: &lt; 10.8.1 → fixed in 10.8.1
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-156442>

> Vendor: Quantum \| Product: CatDV. Quantum CatDV Server contains an improper neutralization of special elements used in an SQL command vulnerability that allows a highly privileged authenticated user to impact application confidentiality and integrity over the network. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing S…

---

### 4. 🔴 CISA KEV — CVE-2026-144980 — Six Apart Movable Type Observable Discrepancy Vulnerability

**CVE:** `CVE-2026-144980` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 1.2% (percentile 69%)
**KEV:** in catalog, due 2026-12-26 (2 days left)
**CISA SSVC:** exploitation active · automatable yes · technical impact partial
**Affected / Fixed (check your version):** Six Apart Ltd. Movable Type: all versions except the fixed ones → fixed in 9.3.3; 9.0.13; 8.8.9 \(by branch\) · Six Apart Ltd. Movable Type Advanced: all versions except the fixed ones → fixed in 9.3.3; 9.0.13; 8.8.9 \(by branch\)
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-144980>

> Vendor: Six Apart \| Product: Movable Type. Six Apart Movable Type contains an observable discrepancy vulnerability in its Data API that allows a remote, unauthenticated attacker to obtain sensitive information through list endpoints. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Updates Based on Risk \(see…

---

### 5. 🟠 Zero-Day — PaperCut Warns of Active Exploitation of Multiple Unpatched Flaws in Internet-Facing NG/MF Servers

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html>

> PaperCut has warned that threat actors are actively exploiting multiple zero-day vulnerabilities in internet-facing instances of its NG/MF print management software through what it describes as artificial intelligence \(AI\)-generated, multi-step attacks. The software company said it has received confidential briefings from security intelligence groups and Anthropic's security research lab about

---

### 6. 🟠 Zero-Day — Attackers Exploit 3 Critical Trellix HX Flaws, Including a CVSS 10.0 Command Execution Flaw

**CVE:** `CVE-2026-107101` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-24
**EPSS:** 0.7% (percentile 55%)
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-16\)
**CISA SSVC:** exploitation none · automatable yes · technical impact partial
**Affected / Fixed (check your version):** Trellix HX Console: 10.0.5 and all prior versions → no fixed version listed
**Reference:** <https://thehackernews.com/2026/12/attackers-exploit-3-critical-trellix-hx.html>

> Multiple security vulnerabilities impacting Trellix HX appliances have come under active exploitation, European cybersecurity agencies have warned. The three critical-severity security flaws are listed below - CVE-2026-107101 \(CVSS score: 9.2\) - An authentication bypass via host header injection vulnerability that could allow an attacker to gain access to protected information.

---

### 7. 🟠 Zero-Day — PaperCut NG, MF servers targeted in AI-assisted zero-day attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://www.bleepingcomputer.com/news/security/papercut-ng-mf-servers-targeted-in-ai-assisted-zero-day-attacks/>

> Printing software company PaperCut is warning that hackers are using AI tools to exploit complex chains of vulnerabilities in internet-facing NG and MF servers. \[...\]

---

### 8. 🟠 Zero-Day — Three Movable Type Vulnerabilities Exploited in Attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://www.securityweek.com/three-movable-type-vulnerabilities-exploited-in-attacks/>

> The vulnerabilities allow attackers to execute OS commands and obtain sensitive information. The post Three Movable Type Vulnerabilities Exploited in Attacks appeared first on SecurityWeek .

---

## ⚡ Changed since last run (2)

- 📈 CVE-2026-125615 EPSS 26% → 75% \(crossed 50%\) — CVE-2026-125615 — Six Apart Movable Type OS Command Injection Vulnerability <https://nvd.nist.gov/vuln/detail/CVE-2026-125615>
- 📈 CVE-2026-154269 EPSS 2% → 11% \(crossed 10%\)

---

## 🎯 My Stack Highlights

- 🟠 Zero-Day — Microsoft shares mitigations for unpatched Windows SMB flaw — _No CVE_ — EPSS n/a — `windows`
- 🟠 Zero-Day — Microsoft Warns of Unpatched SMB Flaw That Defeats Signing in Windows 11 and Windows Server — _No CVE_ — EPSS n/a — `windows`

---

## 📋 New advisories (5)

_We did not recognise a report of exploitation in our sources. There may still be one._

### 9. 🟠 Zero-Day — Pentagon turns to private sector to bolster offensive cyber capabilities

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Record by Recorded Future &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://therecord.media/pentagon-turns-to-private-sector-offensive-hacking>

> The move marks another significant shift by the Trump administration from the more restrained approach practiced by previous ones for fear of geopolitical blowback or online escalation between nation-states.

---

### 10. 🟠 Zero-Day — CISA Orders Urgent Fixes for Two Quantum CatDV Zero-Days

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://www.securityweek.com/cisa-orders-urgent-fixes-for-two-quantum-catdv-zero-days/>

> The vulnerabilities could allow attackers to create administrator accounts and use them to access the application. The post CISA Orders Urgent Fixes for Two Quantum CatDV Zero-Days appeared first on SecurityWeek .

---

### 11. 🟠 Zero-Day — ScyllaDB Cloud Breach Exposes Customer Data and Source Code

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://www.securityweek.com/scylladb-cloud-breach-exposes-customer-data-and-source-code/>

> A threat actor exploited a zero-day vulnerability and gained access to ScyllaDB’s development, CI/CD, and production environments. The post ScyllaDB Cloud Breach Exposes Customer Data and Source Code appeared first on SecurityWeek .

---

### 12. 🟠 Zero-Day — Microsoft shares mitigations for unpatched Windows SMB flaw

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-24
**My Stack:** `windows`
**Reference:** <https://www.bleepingcomputer.com/news/security/microsoft-shares-mitigations-for-unpatched-windows-smb-flaw/>

> Microsoft warned customers of an unpatched flaw in the Server Message Block \(SMB\) network file-sharing protocol that can let attackers read, modify, or delete shared files without valid credentials. \[...\]

---

### 13. 🟠 Zero-Day — Microsoft Warns of Unpatched SMB Flaw That Defeats Signing in Windows 11 and Windows Server

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-24
**My Stack:** `windows`
**Reference:** <https://thehackernews.com/2026/12/microsoft-warns-of-unpatched-smb-flaw.html>

> Windows 11 and Windows Server carry an unpatched flaw in SMB signing, the protection meant to stop file-sharing traffic from being tampered with in transit, Microsoft warned yesterday. An attacker who can intercept a session signed with the AES-GMAC algorithm could forge session traffic and read, change, or delete any files the signed-in user can access, without having an account on the server.

---

## 🏴 Breach disclosures (15)

- **🔓 Leak** — Stanley Black &amp; Decker: 4,571,203 accounts leaked — Breached 2026-12-17 · Email addresses, Names, Phone numbers, Physical addresses +2 more — Have I Been Pwned, 2026-12-23 <https://haveibeenpwned.com/Breach/StanleyBlackAndDecker>
- **🔓 Leak** — Nestlé: 1,048,287 accounts leaked — Breached 2026-12-07 · Email addresses, Employers, Geographic locations, Job titles +2 more — Have I Been Pwned, 2026-12-20 <https://haveibeenpwned.com/Breach/Nestle>
- **📋 State notice** — Vagaro: 71,910 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-10-23 — Washington State Attorney General's Office, 2026-12-21 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Consumer Portfolio Services, Inc.: 71,185 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-11-12 — Washington State Attorney General's Office, 2026-12-18 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Guitar Center, Inc.: 117,924 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-11-27 — Washington State Attorney General's Office, 2026-12-15 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Avant, LLC: 596,917 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-04-08 to 2026-10-26 — Washington State Attorney General's Office, 2026-12-07 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Proliance Surgeons, Inc.: 1,689,801 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-07-30 to 2026-09-02 — Washington State Attorney General's Office, 2026-12-01 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Osaic Wealth, Inc.: 55,131 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-11-01 to 2026-11-09 — Washington State Attorney General's Office, 2026-11-30 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Giftly Inc.: 2,139 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-08-08 to 2026-08-09 — Washington State Attorney General's Office, 2026-11-30 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Northwest Montessori School: 698 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-10-29 — Washington State Attorney General's Office, 2026-11-28 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — GoFundMe, Inc.: 7,045 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-10-10 to 2026-11-09 — Washington State Attorney General's Office, 2026-11-25 <https://www.atg.wa.gov/data-breach-notifications>
- **📰 News** — Singapore healthcare data breach impacts 1.1 million people — Bleeping Computer, 2026-12-24 <https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/>
- **📰 News** — KFC Japan warns of data breach affecting up to 17.45 million customers — Bleeping Computer, 2026-12-24 <https://www.bleepingcomputer.com/news/security/kfc-japan-warns-of-data-breach-affecting-up-to-1745-million-customers/>
- **📰 News** — ScyllaDB Cloud Breach Exposes Customer Data and Source Code — SecurityWeek, 2026-12-24 <https://www.securityweek.com/scylladb-cloud-breach-exposes-customer-data-and-source-code/>
- **📰 News** — Casio says Yotpo breach exposed 1.35 million customer records — Bleeping Computer, 2026-12-23 <https://www.bleepingcomputer.com/news/security/casio-says-yotpo-breach-exposed-135-million-customer-records/>

---

## 🧭 Threat context

### ARTEX

ARTEX is an AI pentest framework, released as open source in July 2026. Microsoft says state-backed and criminal actors now abuse it, and that it adds no new attack techniques. The FBI dates malicious use to at least August 2026. Reported ways in include stolen credentials, leaked secrets, password spraying and web app flaws. CrowdStrike says finding ARTEX is not enough to attribute an attack. An ARTEX headline does not mean a zero-day. _(as of 2026-12-23)_

- Source: Microsoft defender guidance <https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/>
- Source: FBI FLASH \(PDF\) <https://www.ic3.gov/CSA/2026/261113.pdf>
- Source: CrowdStrike explainer <https://www.crowdstrike.com/en-us/cybersecurity-101/artificial-intelligence/artex/>

---

## 📦 Malicious packages (374 reports in 7 days)

_Packages that GitHub's advisory database lists as malware. There is usually no CVE. A package that isn't listed here is not known to be safe._

**If you installed a listed version: treat that machine as compromised. From a clean machine, rotate every password, key and token it could reach. Updating or removing the package is not enough.**

| Day (UTC) | npm | pip | rust | other | all |
| --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 12 | 12 | 0 | 3 | 27 |
| 2026-12-23 | 27 | 7 | 0 | 0 | 34 |
| 2026-12-22 | 82 | 4 | 3 | 0 | 89 |
| 2026-12-21 | 68 | 6 | 1 | 0 | 75 |
| 2026-12-20 | 35 | 12 | 3 | 1 | 51 |
| 2026-12-19 | 8 | 26 | 0 | 0 | 34 |
| 2026-12-18 | 29 | 33 | 0 | 2 | 64 |

- pip `tg-pyhost-sync` — \= 0.1.0 · 2026-12-24 · <https://github.com/advisories/GHSA-w5rp-qc7x-rr22>
- pip `tg-pyhost-sync-2` — \= 0.1.0 · 2026-12-24 · <https://github.com/advisories/GHSA-rq64-rj34-7hc2>
- npm `dsh-plugin-realtime-agent` — \= 0.0.3 · 2026-12-24 · <https://github.com/advisories/GHSA-6cvj-q4mm-j86v>
- npm `@khafaxyz2010/baileys` — all versions · 2026-12-24 · <https://github.com/advisories/GHSA-h5mm-c65m-7jjg>
- npm `@vantaloom/plugin-conversations` — \= 3.3.0-win32-x64 · 2026-12-24 · <https://github.com/advisories/GHSA-qhhp-j634-xjq4>
- npm `dsh-whaley` — \= 0.6.1; = 0.6.0 · 2026-12-24 · <https://github.com/advisories/GHSA-xq7x-pqmx-c786>
- pip `tg-cyber-token-get` — \= 0.1.0 · 2026-12-24 · <https://github.com/advisories/GHSA-rxgr-jgf7-rfvp>
- npm `mtsso-token-exchange` — \= 1.0.0; = 99.0.0; = 3.4.0 · 2026-12-24 · <https://github.com/advisories/GHSA-6jmc-253r-j85w>
- npm `oa-skill` — \= 10.1.0 · 2026-12-24 · <https://github.com/advisories/GHSA-m6hf-p459-vfxw>
- npm `mtsso-skills-official` — \= 10.1.0 · 2026-12-24 · <https://github.com/advisories/GHSA-28gc-48v4-fmc3>
- npm `mtsso-introspect-token` — \= 10.1.0 · 2026-12-24 · <https://github.com/advisories/GHSA-r73q-5p9x-2p74>
- npm `mtsso-identity-skills-official` — \= 10.1.0 · 2026-12-24 · <https://github.com/advisories/GHSA-35qh-fxfp-6gxp>
- npm `ip-simple-helper` — \= 1.0.0 · 2026-12-24 · <https://github.com/advisories/GHSA-g8f9-chgx-mx2h>
- rubygems `newrelic_nsq_plugin` — \= 9.9.9; = 9.9.11; = 9.9.12 · 2026-12-24 · <https://github.com/advisories/GHSA-gv39-x2v4-573g>
- pip, 8 similar names, such as `tg-flash-cloud-97`, `tg-flash-cloud-99`, `tg-flash-cloud-94` — 2026-12-24 · newest: <https://github.com/advisories/GHSA-fc2g-9w8f-h7q4>
- rubygems `awsma_rails` — \= 9.9.9; = 9.9.11; = 9.9.12 · 2026-12-24 · <https://github.com/advisories/GHSA-jx4h-jr5x-5736>
- rubygems `chemtrails` — \= 9.9.9; = 9.9.11; = 9.9.12; = 9.9.10 · 2026-12-24 · <https://github.com/advisories/GHSA-g7ph-x62r-933q>
- pip `tg-cyber-sync-2` — \= 0.1.0 · 2026-12-24 · <https://github.com/advisories/GHSA-frp7-3g4r-794h>
- npm `mzazibaileys` — \= 2.3.0; = 2.3.2; = 2.3.1 · 2026-12-24 · <https://github.com/advisories/GHSA-pqpg-737m-7q87>
- npm `@invulnerabile/baileys` — \= 1.0.0 · 2026-12-24 · <https://github.com/advisories/GHSA-gw7q-q6vp-4mpx>

_347 more reports are counted but not listed here._  
_Source: GitHub Advisory Database, CC BY 4.0_ <https://github.com/advisories?query=type%3Amalware>

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 51 · Earlier 5 (10%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 44
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 33 · Earlier 5 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 27 · Not beatable 18
- Edge devices, fairer count: Beatable 4 · Earlier 0 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 15 warm-up, 8 old CVEs

**Last 90 days**  
- All: Counted 51 · Earlier 5 (10%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 44
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 33 · Earlier 5 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 27 · Not beatable 18
- Edge devices, fairer count: Beatable 4 · Earlier 0 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 28 warm-up, 8 old CVEs

**Biggest leads (90 days)**

- CVE-2026-23871 Meta Platforms +19d ← The Hacker News Security <https://thehackernews.com/2026/11/whatsapp-patches-3-security-flaws.html>
- CVE-2026-58072 Veeam +11d ← The Hacker News Security <https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html>
- CVE-2026-136858 JetBrains +6d ← Bleeping Computer <https://www.bleepingcomputer.com/news/security/critical-jetbrains-teamcity-flaw-exploited-to-hijack-build-agents/>
- CVE-2026-138442 ServiceNow +4d ← The Hacker News Security <https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html>
- CVE-2026-145705 Microsoft +2d ← The Hacker News Security <https://thehackernews.com/2026/12/etherscan-says-attackers-exploited.html>

- EU exploited list, last 30 days: named 0 of 0 KEV additions before CISA, 0 of them not in our own Earlier count
- EU exploited list, last 90 days: named 0 of 0 KEV additions before CISA, 0 of them not in our own Earlier count
- Counted from 2026-12-23, when we first read the list. These are the list's claims, not our wins.

_Fairer count: leaves out CVEs published on or after their KEV date, which no CVE feed could have beaten. The first lines count them._

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

_Exploited-vulnerabilities list: ENISA and the EU CSIRTs network, via CIRCL Vulnerability-Lookup_ <https://vulnerability.circl.lu/kev-catalogs>
