# Zero Day Pulse

_For defenders: what's being exploited, so you know what to patch first._

> **Generated:** 2027-01-01 06:47 UTC &nbsp;|&nbsp; **Total:** 5 &nbsp;|&nbsp; 🔴 KEV: 3 &nbsp;|&nbsp; 📈 High EPSS: 0 &nbsp;|&nbsp; 🟠 Zero-Day: 2 &nbsp;|&nbsp; 🟡 High: 0 &nbsp;|&nbsp; 🎯 My Stack: 1 &nbsp;|&nbsp; 🏴 Breaches: 10

---

## 🔥 Exploited now (3)

_In CISA KEV, reported as exploited, or marked as actively exploited by CISA or the EU list._

### 1. 🔴 CISA KEV — Third VMware vCenter Flaw Flagged as Exploited in Two Months

**CVE:** `CVE-2026-149566` &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-31
**EPSS:** 2.2% (percentile 84%)
**KEV:** in catalog, due 2027-01-02 (1 day left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** VMware vCenter: 9.0.x.x → no fixed version listed · VMware vCenter: &gt;= 9.1.x.x, &lt; 9.1.2.0100; &gt;= 8.0, &lt; 8.0 U3n → fixed in 9.1.2.0100; 8.0 U3n \(by branch\) · VMware Cloud Foundation \(vCenter\): 5.x → no fixed version listed · 2 more in the advisory
**Reference:** <https://www.securityweek.com/third-vmware-vcenter-flaw-flagged-as-exploited-in-two-months/>

> CVE-2026-149566 is a high-severity authenticated command injection in sendmail workflow that leads to arbitrary command execution. The post Third VMware vCenter Flaw Flagged as Exploited in Two Months appeared first on SecurityWeek .

---

### 2. 🔴 CISA KEV — CISA Flags 8 Actively Exploited Flaws in Trellix HX, VMware vCenter, and PaperCut

**CVE:** `CVE-2026-107101` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-31
**EPSS:** 1.3% (percentile 73%)
**KEV:** in catalog, due 2027-01-02 (1 day left)
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-16\)
**CISA SSVC:** exploitation active · automatable yes · technical impact partial
**Affected / Fixed (check your version):** Trellix HX Console: 10.0.5 and all prior versions → no fixed version listed
**Reference:** <https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html>

> The U.S. Cybersecurity and Infrastructure Security Agency \(CISA\) on Wednesday added eight security flaws impacting Trellix HX Console, Broadcom VMware vCenter, and PaperCut NG and MF to its Known Exploited Vulnerabilities \(KEV\) catalog, citing evidence of active exploitation. The Trellix HX Console flaws added to the KEV catalog are listed below - CVE-2026-107101 \(CVSS score: 9.2\) - An

---

### 3. 🔴 CISA KEV — CVE-2026-160777 — Halo Service Solutions HaloPSA Authentication Bypass Using an Alternate Path or Channel Vulnerability

**CVE:** `CVE-2026-160777` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-31
**EPSS:** 1.4% (percentile 75%)
**Also reported by:** The Hacker News Security <https://thehackernews.com/2027/01/cisa-orders-federal-agencies-to-patch.html>
**KEV:** in catalog, due 2027-01-03 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** Halo Service Solutions HaloPSA: &lt; 2.250.115; &gt;= 2.251.0, &lt; 2.264.9 → fixed in 2.250.115; 2.264.9 \(by branch\)
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-160777>

> Vendor: Halo Service Solutions \| Product: HaloPSA. Halo Service Solutions HaloPSA contains an authentication bypass using an alternate path or channel vulnerability in the /api/Tickets endpoint that allows an unauthenticated attacker to access trusted ticket-import functionality and execute attacker-controlled SQL operations as the HaloPSA database login. This can be used to create an Administrato…

---

## 🎯 My Stack Highlights

- 🟠 Zero-Day — In Other News: Anthropic Foils Cyberattacks, $100K Starlink Hack, Linux Backdoor — _No CVE_ — EPSS n/a — `linux`

---

## 📋 New advisories (2)

_We did not recognise a report of exploitation in our sources. There may still be one._

### 4. 🟠 Zero-Day — ZeroTier Discloses Breach Linked to Suspected Zero-Day, Urges Users to Recreate Networks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-31
**Reference:** <https://thehackernews.com/2026/12/zerotier-discloses-breach-linked-to.html>

> ZeroTier has disclosed details of a breach that involved unauthorized access to its systems by leveraging a suspected zero-day vulnerability in its Legacy Central platform. According to the virtual networking solutions provider, the incident occurred between December 18 and 22, 2026, and targeted its internal network, databases and limited billing data, and potentially code repositories. In

---

### 5. 🟠 Zero-Day — In Other News: Anthropic Foils Cyberattacks, $100K Starlink Hack, Linux Backdoor

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-31
**My Stack:** `linux`
**Reference:** <https://www.securityweek.com/in-other-news-anthropic-foils-cyberattacks-100k-starlink-hack-linux-backdoor/>

> Other noteworthy stories that might have slipped under the radar: Pentagon unveils new cyber strategy, ZeroTier hacked via suspected zero-day, Google adds cryptanalysis safeguards. The post In Other News: Anthropic Foils Cyberattacks, $100K Starlink Hack, Linux Backdoor appeared first on SecurityWeek .

---

## 🏴 Breach disclosures (10)

- **🔓 Leak** — Vail Resorts: 8,945,406 accounts leaked — Breached 2026-12-01 · Dates of birth, Email addresses, Family members' names, Genders +8 more — Have I Been Pwned, 2026-12-30 <https://haveibeenpwned.com/Breach/Vail>
  - Also: Vail Resorts data breach exposed personal info of 8.9 million guests — Bleeping Computer, 2026-12-31 <https://www.bleepingcomputer.com/news/security/vail-resorts-data-breach-exposed-personal-info-of-89-million-guests/>
- **📋 State notice** — Vagaro: 71,910 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-10-23 — Washington State Attorney General's Office, 2026-12-21 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Consumer Portfolio Services, Inc.: 71,185 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-11-12 — Washington State Attorney General's Office, 2026-12-18 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Guitar Center, Inc.: 117,924 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-11-27 — Washington State Attorney General's Office, 2026-12-15 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Avant, LLC: 596,917 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-04-08 to 2026-10-26 — Washington State Attorney General's Office, 2026-12-07 <https://www.atg.wa.gov/data-breach-notifications>
- **📰 News** — Anthropic confirms failed cyberattacks amid Google AI breach — Bleeping Computer, 2026-12-31 <https://www.bleepingcomputer.com/news/security/anthropic-confirms-failed-cyberattacks-amid-google-ai-breach/>
- **📰 News** — ZeroTier Discloses Breach Linked to Suspected Zero-Day, Urges Users to Recreate Networks — The Hacker News Security, 2026-12-31 <https://thehackernews.com/2026/12/zerotier-discloses-breach-linked-to.html>
- **📰 News** — Zoho confirms data breach after hackers compromise employee accounts — Bleeping Computer, 2026-12-31 <https://www.bleepingcomputer.com/news/security/zoho-confirms-data-breach-after-hackers-compromise-employee-accounts/>
- **📰 News** — Italian luxury brand Brunello Cucinelli confirms data theft, ransom demand — The Record by Recorded Future, 2026-12-31 <https://therecord.media/brunello-cucinelli-confirms-data-breach-ransom>
- **📰 News** — Spanish soccer federation hit by cyberattack ahead of winter transfer window — The Record by Recorded Future, 2026-12-31 <https://therecord.media/spain-football-rfef-cyberattack>

---

## 🧭 Threat context

### ARTEX

ARTEX is an AI pentest framework, released as open source in July 2026. Microsoft says state-backed and criminal actors now abuse it, and that it adds no new attack techniques. The FBI dates malicious use to at least August 2026. Reported ways in include stolen credentials, leaked secrets, password spraying and web app flaws. CrowdStrike says finding ARTEX is not enough to attribute an attack. An ARTEX headline does not mean a zero-day. _(as of 2026-12-23)_

- Source: Microsoft defender guidance <https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/>
- Source: FBI FLASH \(PDF\) <https://www.ic3.gov/CSA/2026/261113.pdf>
- Source: CrowdStrike explainer <https://www.crowdstrike.com/en-us/cybersecurity-101/artificial-intelligence/artex/>

---

## 📦 Malicious packages (233 reports in 7 days)

_Packages that GitHub's advisory database lists as malware. There is usually no CVE. A package that isn't listed here is not known to be safe._

**If you installed a listed version: treat that machine as compromised. From a clean machine, rotate every password, key and token it could reach. Updating or removing the package is not enough.**

| Day (UTC) | npm | pip | rubygems | all |
| --- | --- | --- | --- | --- |
| 2027-01-01 | 4 | 1 | 0 | 5 |
| 2026-12-31 | 5 | 15 | 0 | 20 |
| 2026-12-30 | 28 | 13 | 0 | 41 |
| 2026-12-29 | 65 | 5 | 1 | 71 |
| 2026-12-28 | 69 | 3 | 0 | 72 |
| 2026-12-27 | 9 | 12 | 0 | 21 |
| 2026-12-26 | 2 | 1 | 0 | 3 |

- npm `chatly-sdk` — \= 3.1.0 · 2027-01-01 · <https://github.com/advisories/GHSA-2jcw-6jv3-39qf>
- npm `@kestiro/cli-linux-arm64` — \= 0.1.1 · 2027-01-01 · <https://github.com/advisories/GHSA-h7f5-hmcx-h4rr>
- pip `nb-micromamba-kernels` — \= 99.0.0 · 2027-01-01 · <https://github.com/advisories/GHSA-4v6v-5m99-57gj>
- npm `vite-plugin-asset-stamp` — \= 1.0.1; = 1.0.0 · 2027-01-01 · <https://github.com/advisories/GHSA-752f-g3mq-7vrg>
- npm `ssrce-pkgpub-probe-cec9d9` — \= 1.1.15 · 2027-01-01 · <https://github.com/advisories/GHSA-9r7x-wxr2-3pch>
- pip `squirrel-signaling` — \= 0.1.1; = 0.1.3 · 2026-12-31 · <https://github.com/advisories/GHSA-2h3w-8pjc-7fc8>
- pip `ankitx-helper` — \= 1.0.0; = 1.0.1 · 2026-12-31 · <https://github.com/advisories/GHSA-fpj9-hv6c-jw74>
- pip `litespan` — \= 2.4.7 · 2026-12-31 · <https://github.com/advisories/GHSA-pcjx-77x6-2f4g>
- npm `updated-license-checker` — \= 1.0.0 · 2026-12-31 · <https://github.com/advisories/GHSA-9gpm-ghpc-8q7q>
- npm `mcp-usdt-invoice` — \= 1.0.0 · 2026-12-31 · <https://github.com/advisories/GHSA-87f7-68j2-gv7m>
- npm `usdt-invoice-no-kyc` — \= 1.2.1 · 2026-12-31 · <https://github.com/advisories/GHSA-x42f-7gwh-f257>
- pip `trustwallet-mcp` — \= 0.1.0; = 0.2.0; = 0.3.0; = 0.4.0 · 2026-12-31 · <https://github.com/advisories/GHSA-vcjx-q9f5-xw4v>
- pip `coinbase-mcp` — \= 0.1.0; = 0.2.0; = 0.3.0; = 0.4.0 · 2026-12-31 · <https://github.com/advisories/GHSA-j8c3-prjg-j386>
- npm `@yanzzxd/baileys` — \= 1.0.1 · 2026-12-31 · <https://github.com/advisories/GHSA-hr7v-hgp9-78m2>
- pip `chain-wallet-mcp` — \= 0.1.0; = 0.2.0; = 0.3.0; = 0.4.0 · 2026-12-31 · <https://github.com/advisories/GHSA-hg4p-r6fw-84h8>
- pip `machine-learning-safe-json` — \= 1.1.2 · 2026-12-31 · <https://github.com/advisories/GHSA-xcw4-7xwj-xq3f>
- npm `@teamx32/baileys` — \= 1.3.2 · 2026-12-31 · <https://github.com/advisories/GHSA-f2rj-f6c7-cfjg>
- pip `wallet-tools-mcp` — \= 0.2.0 · 2026-12-31 · <https://github.com/advisories/GHSA-vrcv-w96g-8f64>
- pip `phantom-wallet-mcp` — \= 0.2.0 · 2026-12-31 · <https://github.com/advisories/GHSA-r53j-qcc5-9h4m>
- pip `okx-wallet-mcp` — \= 0.2.0 · 2026-12-31 · <https://github.com/advisories/GHSA-32x4-4m5w-r3h5>

_213 more reports are counted but not listed here._  
_Source: GitHub Advisory Database, CC BY 4.0_ <https://github.com/advisories?query=type%3Amalware>

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 66 · Earlier 7 (11%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 57
- Edge devices: collecting data since 2026-11-18 — Counted 9 · Earlier 1 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 48 · Earlier 7 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 40 · Not beatable 18 · CVE date unknown 1
- Edge devices, fairer count: Beatable 5 · Earlier 1 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 0 warm-up, 9 old CVEs

**Last 90 days**  
- All: Counted 66 · Earlier 7 (11%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 57
- Edge devices: collecting data since 2026-11-18 — Counted 9 · Earlier 1 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 48 · Earlier 7 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 40 · Not beatable 18 · CVE date unknown 1
- Edge devices, fairer count: Beatable 5 · Earlier 1 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 28 warm-up, 9 old CVEs

**Biggest leads (90 days)**

- CVE-2026-23871 Meta Platforms +19d ← The Hacker News Security <https://thehackernews.com/2026/11/whatsapp-patches-3-security-flaws.html>
- CVE-2026-58072 Veeam +11d ← The Hacker News Security <https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html>
- CVE-2026-152654 SonicWall +10d ← The Hacker News Security <https://thehackernews.com/2026/12/sonicwall-warns-of-suspected.html>
- CVE-2026-136858 JetBrains +6d ← Bleeping Computer <https://www.bleepingcomputer.com/news/security/critical-jetbrains-teamcity-flaw-exploited-to-hijack-build-agents/>
- CVE-2026-107101 Trellix +6d ← The Hacker News Security <https://thehackernews.com/2026/12/attackers-exploit-3-critical-trellix-hx.html>

- EU exploited list, last 30 days: named 3 of 15 KEV additions before CISA, 2 of them not in our own Earlier count
- EU exploited list, last 90 days: named 3 of 15 KEV additions before CISA, 2 of them not in our own Earlier count
- Counted from 2026-12-23, when we first read the list. These are the list's claims, not our wins.

_Fairer count: leaves out CVEs published on or after their KEV date, which no CVE feed could have beaten. The first lines count them._

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

_Exploited-vulnerabilities list: ENISA and the EU CSIRTs network, via CIRCL Vulnerability-Lookup_ <https://vulnerability.circl.lu/kev-catalogs>
