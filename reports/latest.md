# Zero Day Pulse

_For defenders: what's being exploited, so you know what to patch first._

> **Generated:** 2027-01-01 23:34 UTC &nbsp;|&nbsp; **Total:** 2 &nbsp;|&nbsp; 🔴 KEV: 1 &nbsp;|&nbsp; 📈 High EPSS: 0 &nbsp;|&nbsp; 🟠 Zero-Day: 1 &nbsp;|&nbsp; 🟡 High: 0 &nbsp;|&nbsp; 🎯 My Stack: 0 &nbsp;|&nbsp; 🏴 Breaches: 7

---

## 🔥 Exploited now (1)

_In CISA KEV, reported as exploited, or marked as actively exploited by CISA or the EU list._

### 1. 🔴 CISA KEV — CVE-2026-160777 — Halo Service Solutions HaloPSA Authentication Bypass Using an Alternate Path or Channel Vulnerability

**CVE:** `CVE-2026-160777` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-31
**EPSS:** 8.5% (percentile 95%)
**Also reported by:** The Hacker News Security <https://thehackernews.com/2027/01/cisa-orders-federal-agencies-to-patch.html>
**KEV:** in catalog, due 2027-01-03 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** Halo Service Solutions HaloPSA: &lt; 2.250.115; &gt;= 2.251.0, &lt; 2.264.9 → fixed in 2.250.115; 2.264.9 \(by branch\)
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-160777>

> Vendor: Halo Service Solutions \| Product: HaloPSA. Halo Service Solutions HaloPSA contains an authentication bypass using an alternate path or channel vulnerability in the /api/Tickets endpoint that allows an unauthenticated attacker to access trusted ticket-import functionality and execute attacker-controlled SQL operations as the HaloPSA database login. This can be used to create an Administrato…

---

## 📋 New advisories (1)

_We did not recognise a report of exploitation in our sources. There may still be one._

### 2. 🟠 Zero-Day — Foxit Confirms Admin Console Breach, Urges Microsoft Entra Users to Revoke App Secrets

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2027-01-01
**Reference:** <https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html>

> Foxit has disclosed that it has been the target of a coordinated cyber attack targeting its systems, including Foxit Admin Console, following reports of mass malicious sign-ins to FoxIT PDF SSO applications. "Attackers exploited a cross-tenant authorization vulnerability in Foxit Admin Console and accessed certain customer integration settings and credentials," the company said in an advisory.

---

## 🏴 Breach disclosures (7)

- **🔓 Leak** — Vail Resorts: 8,945,406 accounts leaked — Breached 2026-12-01 · Dates of birth, Email addresses, Family members' names, Genders +8 more — Have I Been Pwned, 2026-12-30 <https://haveibeenpwned.com/Breach/Vail>
- **📋 State notice** — Vagaro: 71,910 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-10-23 — Washington State Attorney General's Office, 2026-12-21 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Consumer Portfolio Services, Inc.: 71,185 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-11-12 — Washington State Attorney General's Office, 2026-12-18 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Guitar Center, Inc.: 117,924 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-11-27 — Washington State Attorney General's Office, 2026-12-15 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Avant, LLC: 596,917 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-04-08 to 2026-10-26 — Washington State Attorney General's Office, 2026-12-07 <https://www.atg.wa.gov/data-breach-notifications>
- **📰 News** — Foxit Confirms Admin Console Breach, Urges Microsoft Entra Users to Revoke App Secrets — The Hacker News Security, 2027-01-01 <https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html>
- **📰 News** — Zapier Breach Exposes Customer Records and May Have Compromised API Keys and Access Tokens — The Hacker News Security, 2027-01-01 <https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html>

---

## 🧭 Threat context

### ARTEX

ARTEX is an AI pentest framework, released as open source in July 2026. Microsoft says state-backed and criminal actors now abuse it, and that it adds no new attack techniques. The FBI dates malicious use to at least August 2026. Reported ways in include stolen credentials, leaked secrets, password spraying and web app flaws. CrowdStrike says finding ARTEX is not enough to attribute an attack. An ARTEX headline does not mean a zero-day. _(as of 2026-12-23)_

- Source: Microsoft defender guidance <https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/>
- Source: FBI FLASH \(PDF\) <https://www.ic3.gov/CSA/2026/261113.pdf>
- Source: CrowdStrike explainer <https://www.crowdstrike.com/en-us/cybersecurity-101/artificial-intelligence/artex/>

---

## 📦 Malicious packages

_GitHub's list of malicious packages could not be read in this run. That does not mean there are none._

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 66 · Earlier 7 (11%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 57
- Edge devices: collecting data since 2026-11-18 — Counted 9 · Earlier 1 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 47 · Earlier 7 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 39 · Not beatable 19
- Edge devices, fairer count: Beatable 5 · Earlier 1 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 0 warm-up, 9 old CVEs

**Last 90 days**  
- All: Counted 66 · Earlier 7 (11%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 57
- Edge devices: collecting data since 2026-11-18 — Counted 9 · Earlier 1 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 47 · Earlier 7 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 39 · Not beatable 19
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
