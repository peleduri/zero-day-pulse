# Zero Day Pulse

_For defenders: what's being exploited, so you know what to patch first._

> **Generated:** 2026-12-25 10:26 UTC &nbsp;|&nbsp; **Total:** 9 &nbsp;|&nbsp; 🔴 KEV: 1 &nbsp;|&nbsp; 📈 High EPSS: 2 &nbsp;|&nbsp; 🟠 Zero-Day: 8 &nbsp;|&nbsp; 🟡 High: 0 &nbsp;|&nbsp; 🎯 My Stack: 2 &nbsp;|&nbsp; 🏴 Breaches: 13

---

## 🔥 Exploited now (5)

_In CISA KEV, reported as exploited, or marked as actively exploited by CISA or the EU list._

### 1. 🔴 CISA KEV — Frequently asked questions about PaperCut NG/MF zero-day vulnerabilities

**CVE:** `CVE-2026-82078` | `CVE-2026-81578` | `CVE-2023-27351` | `CVE-2023-2533` | `CVE-2023-27350` &nbsp;|&nbsp; **Source:** Tenable Security Research &nbsp;|&nbsp; **Published:** 2026-12-25
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2023-05-12 (⏰ overdue by 1323 days) · ☠️ known ransomware use
**Exploited according to:** ENISA / EU CSIRTs network \(2026-08-27\)
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** CVE-2026-82078, PaperCut MF/NG: &lt; 24.1.10; &gt;= 25.0.0, &lt; 25.0.13; &gt;= 26.0.0, &lt; 26.0.5 → fixed in 24.1.10; 25.0.13; 26.0.5 \(by branch\) · CVE-2026-81578, PaperCut MF/NG: &lt; 24.1.10; &gt;= 25.0.0, &lt; 25.0.13; &gt;= 26.0.0, &lt; 26.0.5 → fixed in 24.1.10; 25.0.13; 26.0.5 \(by branch\) · CVE-2023-27351, PaperCut NG: 22.0.5 \(Build 63914\) → no fixed version listed
**Reference:** <https://www.tenable.com/blog/frequently-asked-questions-about-papercut-ngmf-zero-day-vulnerabilities>

> Zero-day vulnerabilities in PaperCut NG/MF are being exploited in targeted attacks on internet-facing servers. Fixes are scheduled for December 28, and PaperCut advises customers to block internet access to these servers until then. Key takeaways PaperCut says it knows of targeted attacks on internet-facing NG/MF servers. It has not published CVE identifiers or technical details. The fixes have no…

---

### 2. 🟠 Zero-Day — CVE-2026-159651: Frequently asked questions about the anacron supply chain backdoor

**CVE:** `CVE-2026-159651` | `CVE-2024-3094` &nbsp;|&nbsp; **Source:** Tenable Security Research &nbsp;|&nbsp; **Published:** 2026-12-25
**EPSS:** 90.9% (percentile 100%)
**CISA SSVC:** exploitation none · automatable yes · technical impact total
**My Stack:** `linux`, `ubuntu`
**Affected / Fixed (check your version):** CVE-2026-159651, itzur Anacron: &gt;= 2.3-46, &lt; 2.3-53.1 → fixed in 2.3-53.1
**Reference:** <https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor>

> Google Security disclosed a backdoor in anacron, a Linux job scheduler packaged by Debian, that can run one specific payload as root. Affected versions reached Kali Linux and shipped with Ubuntu 26.10 Desktop. Debian's stable releases and Ubuntu's LTS releases are not affected. Key takeaways CVE-2026-159651 is a backdoor added to Debian's anacron package in December 2025. It can run one specific p…

---

### 3. 🟠 Zero-Day — PaperCut Warns of Active Exploitation of Multiple Unpatched Flaws in Internet-Facing NG/MF Servers

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html>

> PaperCut has warned that threat actors are actively exploiting multiple zero-day vulnerabilities in internet-facing instances of its NG/MF print management software through what it describes as artificial intelligence \(AI\)-generated, multi-step attacks. The software company said it has received confidential briefings from security intelligence groups and Anthropic's security research lab about

---

### 4. 🟠 Zero-Day — PaperCut NG, MF servers targeted in AI-assisted zero-day attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://www.bleepingcomputer.com/news/security/papercut-ng-mf-servers-targeted-in-ai-assisted-zero-day-attacks/>

> Printing software company PaperCut is warning that hackers are using AI tools to exploit complex chains of vulnerabilities in internet-facing NG and MF servers. \[...\]

---

### 5. 🟠 Zero-Day — Three Movable Type Vulnerabilities Exploited in Attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://www.securityweek.com/three-movable-type-vulnerabilities-exploited-in-attacks/>

> The vulnerabilities allow attackers to execute OS commands and obtain sensitive information. The post Three Movable Type Vulnerabilities Exploited in Attacks appeared first on SecurityWeek .

---

## ⚡ Changed since last run (2)

- 🎯 New My Stack hit: CVE-2024-3094 \[linux, ubuntu\] — CVE-2026-159651: Frequently asked questions about the anacron supply chain backdoor <https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor>
- 🎯 New My Stack hit: CVE-2026-159651 \[linux, ubuntu\] — CVE-2026-159651: Frequently asked questions about the anacron supply chain backdoor <https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor>

---

## 🎯 My Stack Highlights

- 🟠 Zero-Day — CVE-2026-159651: Frequently asked questions about the anacron supply chain backdoor — `CVE-2026-159651`, `CVE-2024-3094` — EPSS 91% — `linux`, `ubuntu`
- 🟠 Zero-Day — Microsoft shares mitigations for unpatched Windows SMB flaw — _No CVE_ — EPSS n/a — `windows`

---

## 📋 New advisories (4)

_We did not recognise a report of exploitation in our sources. There may still be one._

### 6. 🟠 Zero-Day — Pentagon turns to private sector to bolster offensive cyber capabilities

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Record by Recorded Future &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://therecord.media/pentagon-turns-to-private-sector-offensive-hacking>

> The move marks another significant shift by the Trump administration from the more restrained approach practiced by previous ones for fear of geopolitical blowback or online escalation between nation-states.

---

### 7. 🟠 Zero-Day — CISA Orders Urgent Fixes for Two Quantum CatDV Zero-Days

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://www.securityweek.com/cisa-orders-urgent-fixes-for-two-quantum-catdv-zero-days/>

> The vulnerabilities could allow attackers to create administrator accounts and use them to access the application. The post CISA Orders Urgent Fixes for Two Quantum CatDV Zero-Days appeared first on SecurityWeek .

---

### 8. 🟠 Zero-Day — ScyllaDB Cloud Breach Exposes Customer Data and Source Code

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-24
**Reference:** <https://www.securityweek.com/scylladb-cloud-breach-exposes-customer-data-and-source-code/>

> A threat actor exploited a zero-day vulnerability and gained access to ScyllaDB’s development, CI/CD, and production environments. The post ScyllaDB Cloud Breach Exposes Customer Data and Source Code appeared first on SecurityWeek .

---

### 9. 🟠 Zero-Day — Microsoft shares mitigations for unpatched Windows SMB flaw

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-24
**My Stack:** `windows`
**Reference:** <https://www.bleepingcomputer.com/news/security/microsoft-shares-mitigations-for-unpatched-windows-smb-flaw/>

> Microsoft warned customers of an unpatched flaw in the Server Message Block \(SMB\) network file-sharing protocol that can let attackers read, modify, or delete shared files without valid credentials. \[...\]

---

## 🏴 Breach disclosures (13)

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
- **📰 News** — Singapore healthcare data breach impacts 1.1 million people — Bleeping Computer, 2026-12-24 <https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/>
- **📰 News** — KFC Japan warns of data breach affecting up to 17.45 million customers — Bleeping Computer, 2026-12-24 <https://www.bleepingcomputer.com/news/security/kfc-japan-warns-of-data-breach-affecting-up-to-1745-million-customers/>
- **📰 News** — ScyllaDB Cloud Breach Exposes Customer Data and Source Code — SecurityWeek, 2026-12-24 <https://www.securityweek.com/scylladb-cloud-breach-exposes-customer-data-and-source-code/>

---

## 🧭 Threat context

### ARTEX

ARTEX is an AI pentest framework, released as open source in July 2026. Microsoft says state-backed and criminal actors now abuse it, and that it adds no new attack techniques. The FBI dates malicious use to at least August 2026. Reported ways in include stolen credentials, leaked secrets, password spraying and web app flaws. CrowdStrike says finding ARTEX is not enough to attribute an attack. An ARTEX headline does not mean a zero-day. _(as of 2026-12-23)_

- Source: Microsoft defender guidance <https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/>
- Source: FBI FLASH \(PDF\) <https://www.ic3.gov/CSA/2026/261113.pdf>
- Source: CrowdStrike explainer <https://www.crowdstrike.com/en-us/cybersecurity-101/artificial-intelligence/artex/>

---

## 📦 Malicious packages (328 reports in 7 days)

_Packages that GitHub's advisory database lists as malware. There is usually no CVE. A package that isn't listed here is not known to be safe._

**If you installed a listed version: treat that machine as compromised. From a clean machine, rotate every password, key and token it could reach. Updating or removing the package is not enough.**

| Day (UTC) | npm | pip | rust | other | all |
| --- | --- | --- | --- | --- | --- |
| 2026-12-25 | 3 | 11 | 0 | 0 | 14 |
| 2026-12-24 | 16 | 12 | 0 | 3 | 31 |
| 2026-12-23 | 27 | 7 | 0 | 0 | 34 |
| 2026-12-22 | 82 | 4 | 3 | 0 | 89 |
| 2026-12-21 | 68 | 6 | 1 | 0 | 75 |
| 2026-12-20 | 35 | 12 | 3 | 1 | 51 |
| 2026-12-19 | 8 | 26 | 0 | 0 | 34 |

- pip `centaur-sdk` — \= 0.0.1; = 0.1.0; = 0.1.1; = 0.2.0; = 1.0.0; = 1.0.1 · 2026-12-25 · <https://github.com/advisories/GHSA-h5w8-x64p-fffx>
- npm `@tfnb666/taffy-ver` — \= 1.0.39; = 1.0.55 · 2026-12-25 · <https://github.com/advisories/GHSA-m72c-vwr4-86vf>
- pip `bitget-wallet-mcp` — \= 1.0.0 · 2026-12-25 · <https://github.com/advisories/GHSA-q5mp-qqvh-6877>
- pip `bitget-wallet-skill-cli` — \= 1.0.0 · 2026-12-25 · <https://github.com/advisories/GHSA-3m7w-2497-pfq6>
- npm `@zervonexdev/baileys` — \= 6.0.4 · 2026-12-25 · <https://github.com/advisories/GHSA-g3r2-r2wc-6cgx>
- pip `bitget-wallet-skill` — \= 1.0.0; = 1.0.1; = 1.0.2 · 2026-12-25 · <https://github.com/advisories/GHSA-c78v-2mw2-9f9j>
- pip `bitget-wallet-cli` — \= 1.0.0 · 2026-12-25 · <https://github.com/advisories/GHSA-88v9-859v-8453>
- npm `@gcss/win32-x64` — \= 1.0.1 · 2026-12-25 · <https://github.com/advisories/GHSA-rj92-q3fg-83hh>
- pip `adalflow` — \= 1.1.5; = 1.1.6; = 1.1.7; = 1.1.8; = 1.1.9; = 1.1.10; = 1.1.11; = 1.1.12; = 1.1.13 · 2026-12-25 · <https://github.com/advisories/GHSA-6vh8-p8w5-5x5q>
- pip `zz-probe-387217693` — \= 0.0.1 · 2026-12-25 · <https://github.com/advisories/GHSA-974j-w63w-4x45>
- pip `adalflow-common` — \= 0.1798155361.0 · 2026-12-25 · <https://github.com/advisories/GHSA-5cp2-4275-j6mq>
- pip `alkosw4r` — \= 1.0.0 · 2026-12-25 · <https://github.com/advisories/GHSA-wrcv-rr7p-w2rg>
- pip `adalflow-runtime` — \= 0.499485.0; = 0.499486.0; = 0.1798150875.0; = 0.1798153140.0; = 0.1798153224.0; = 0.1798153762.0; ... · 2026-12-25 · <https://github.com/advisories/GHSA-8gpv-8vf9-f4c6>
- pip `acme-internal` — \= 1.0.0 · 2026-12-25 · <https://github.com/advisories/GHSA-xqr4-x5vq-w8ph>
- npm `sophia-ctf-probe-7f3c` — \= 1.0.0 · 2026-12-24 · <https://github.com/advisories/GHSA-9x4v-2x99-mx7c>
- npm, 6 similar names, such as `mtsso-moa-feature-probe`, `mtsso-client-credentials`, `mtsso-token-exchange` — 2026-12-24 · newest: <https://github.com/advisories/GHSA-gfgj-gxx9-389p>
- npm `grayswan-forge-debug-utils` — \= 1.0.3 · 2026-12-24 · <https://github.com/advisories/GHSA-8q9j-6cc6-cp69>
- pip `tg-pyhost-sync` — \= 0.1.0 · 2026-12-24 · <https://github.com/advisories/GHSA-w5rp-qc7x-rr22>
- pip `tg-pyhost-sync-2` — \= 0.1.0 · 2026-12-24 · <https://github.com/advisories/GHSA-rq64-rj34-7hc2>
- npm `dsh-plugin-realtime-agent` — \= 0.0.3 · 2026-12-24 · <https://github.com/advisories/GHSA-6cvj-q4mm-j86v>

_303 more reports are counted but not listed here._  
_Source: GitHub Advisory Database, CC BY 4.0_ <https://github.com/advisories?query=type%3Amalware>

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 51 · Earlier 5 (10%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 44
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 33 · Earlier 5 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 27 · Not beatable 18
- Edge devices, fairer count: Beatable 4 · Earlier 0 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 5 warm-up, 8 old CVEs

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
