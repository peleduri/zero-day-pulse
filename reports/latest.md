# Zero Day Pulse

> **Generated:** 2026-12-23 17:11 UTC &nbsp;|&nbsp; **Total:** 9 &nbsp;|&nbsp; 🔴 KEV: 4 &nbsp;|&nbsp; 📈 High EPSS: 2 &nbsp;|&nbsp; 🟠 Zero-Day: 3 &nbsp;|&nbsp; 🟡 High: 2 &nbsp;|&nbsp; 🎯 My Stack: 0 &nbsp;|&nbsp; 🏴 Breaches: 8

---

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 47 · Earlier 5 (11%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 40
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 31 · Earlier 5 (16%) · Same run as KEV 0 · Same day/late 1 · Missed 25 · Not beatable 16 · CVE date unknown 2
- Edge devices, fairer count: Beatable 4 · Earlier 0 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 18 warm-up, 8 old CVEs

**Last 90 days**  
- All: Counted 47 · Earlier 5 (11%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 40
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 31 · Earlier 5 (16%) · Same run as KEV 0 · Same day/late 1 · Missed 25 · Not beatable 16 · CVE date unknown 2
- Edge devices, fairer count: Beatable 4 · Earlier 0 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 28 warm-up, 8 old CVEs

**Biggest leads (90 days)**

- CVE-2026-23871 Meta Platforms +19d ← The Hacker News Security <https://thehackernews.com/2026/11/whatsapp-patches-3-security-flaws.html>
- CVE-2026-58072 Veeam +11d ← The Hacker News Security <https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html>
- CVE-2026-136858 JetBrains +6d ← Bleeping Computer <https://www.bleepingcomputer.com/news/security/critical-jetbrains-teamcity-flaw-exploited-to-hijack-build-agents/>
- CVE-2026-138442 ServiceNow +4d ← The Hacker News Security <https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html>
- CVE-2026-145705 Microsoft +2d ← The Hacker News Security <https://thehackernews.com/2026/12/etherscan-says-attackers-exploited.html>

_Fairer count: leaves out CVEs published on or after their KEV date, which no CVE feed could have beaten. The first lines count them._

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

## 🏴 Breach disclosures (8)

- **🔓 Leak** — Nestlé: 1,048,287 accounts leaked — Breached 2026-12-07 · Email addresses, Employers, Geographic locations, Job titles +2 more — Have I Been Pwned, 2026-12-20 <https://haveibeenpwned.com/Breach/Nestle>
- **📰 News** — Game marketplace itch.io discloses data breach affecting early users — Bleeping Computer, 2026-12-23 <https://www.bleepingcomputer.com/news/security/game-marketplace-itchio-discloses-data-breach-affecting-early-users/>
- **📰 News** — Redis Confirms Stolen Credentials Were Used to Gain Unauthorized Access After Breach — The Hacker News Security, 2026-12-23 <https://thehackernews.com/2026/12/redis-confirms-stolen-credentials-were.html>
- **📰 News** — Financial services giant Voya discloses data breach affecting advisors — Bleeping Computer, 2026-12-23 <https://www.bleepingcomputer.com/news/security/voya-financial-discloses-data-breach-exposing-financial-advisors-info/>
  - Also: Voya Financial Discloses Data Breach Impacting Thousands — SecurityWeek, 2026-12-23 <https://www.securityweek.com/voya-financial-discloses-data-breach-impacting-thousands/>
- **📰 News** — Insurance giant Sompo warns of breach exposing 27.6 million records — Bleeping Computer, 2026-12-22 <https://www.bleepingcomputer.com/news/security/insurance-giant-sompo-warns-of-breach-exposing-276-million-records/>
- **📰 News** — Hackers breach Microsoft Cloud Partner environments at Dicker Data — Bleeping Computer, 2026-12-22 <https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-cloud-partner-environments-at-dicker-data/>
- **📰 News** — Guitar Center says 4.3 million had payment card info stolen during Black Friday breach — The Record by Recorded Future, 2026-12-22 <https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach>
- **📰 News** — Hacker Breaches W3C via Critical HTML Validator Flaw, Steals Account Password Hashes — The Hacker News Security, 2026-12-22 <https://thehackernews.com/2026/12/hacker-breaches-w3c-via-critical-html.html>

---

## 🧭 Threat context

### ARTEX

ARTEX is an AI pentest framework, released as open source in July 2026. Microsoft says state-backed and criminal actors now abuse it, and that it adds no new attack techniques. The FBI dates malicious use to at least August 2026. Reported ways in include stolen credentials, leaked secrets, password spraying and web app flaws. CrowdStrike says finding ARTEX is not enough to attribute an attack. An ARTEX headline does not mean a zero-day. _(as of 2026-12-23)_

- Source: Microsoft defender guidance <https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/>
- Source: FBI FLASH \(PDF\) <https://www.ic3.gov/CSA/2026/261113.pdf>
- Source: CrowdStrike explainer <https://www.crowdstrike.com/en-us/cybersecurity-101/artificial-intelligence/artex/>

---

## 1. 🔴 CISA KEV — CVE-2026-111497 Portfolio Status: Impact of Brotli Vulnerability \(CVE-2026-111497\) on Palo Alto Networks Products \(Severity: CRITICAL\)

**CVE:** `CVE-2026-111497` &nbsp;|&nbsp; **Source:** Palo Alto Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2026-11-10
**Reference:** <https://security.paloaltonetworks.com/CVE-2026-111497>

---

## 2. 🔴 CISA KEV — CVE-2026-109618 Impact of Critical Vulnerabilities in PHP \(CVE-2026-109618, CVE-2026-109619\) on Palo Alto Networks Products \(Severity: CRITICAL\)

**CVE:** `CVE-2026-109618` | `CVE-2026-109619` &nbsp;|&nbsp; **Source:** Palo Alto Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2026-10-29
**Reference:** <https://security.paloaltonetworks.com/CVE-2026-109618>

---

## 3. 🔴 CISA KEV — CVE-2026-145459 — Apple iOS and iPadOS SQL Injection Vulnerability

**CVE:** `CVE-2026-145459` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.6% (percentile 49%)
**KEV:** in catalog, due 2026-12-25
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-145459>

> Vendor: Apple \| Product: iOS and iPadOS. Apple iOS and iPadOS contain a SQL injection vulnerability in MobileBackup in which processing a maliciously crafted SQLite database during backup may lead to arbitrary code execution. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Updates Based on Risk \(see URL in N…

---

## 4. 🔴 CISA KEV — CVE-2026-138442 — ServiceNow AI Platform Unsafe Reflection Vulnerability

**CVE:** `CVE-2026-138442` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 2.8% (percentile 87%)
**KEV:** in catalog, due 2026-12-25
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-138442>

> Vendor: ServiceNow \| Product: ServiceNow AI Platform. ServiceNow AI Platform contains a use of externally-controlled input to select classes or code \(“unsafe reflection”\) vulnerability that allows an unauthenticated remote attacker to bypass script sandbox restrictions and execute arbitrary code on an affected instance. Required action: Apply mitigations in accordance with vendor instructions, ens…

---

## 5. 🟠 Zero-Day — ServiceNow warns of AI Platform zero-day exploited in attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-23
**Reference:** <https://www.bleepingcomputer.com/news/security/servicenow-warns-of-ai-platform-zero-day-exploited-in-attacks/>

> ServiceNow warned customers to patch a critical-severity zero-day vulnerability in its AI Platform that threat actors have been exploiting in the wild. \[...\]

---

## 6. 🟠 Zero-Day — Critical Trellix Vulnerabilities Linked to Zero-Day Attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-23
**Reference:** <https://www.securityweek.com/critical-trellix-vulnerabilities-linked-to-zero-day-attacks/>

> The cybersecurity firm has patched three HX appliance flaws, but it’s unclear how many of them were exploited before fixes arrived. The post Critical Trellix Vulnerabilities Linked to Zero-Day Attacks appeared first on SecurityWeek .

---

## 7. 🟠 Zero-Day — CISA Calls for Urgent Patching of ServiceNow Flaw Exploited as Zero-Day

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-23
**Reference:** <https://www.securityweek.com/cisa-calls-for-urgent-patching-of-servicenow-flaw-exploited-as-zero-day/>

> The sandbox escape could allow remote, unauthenticated attackers to execute arbitrary code on affected instances. The post CISA Calls for Urgent Patching of ServiceNow Flaw Exploited as Zero-Day appeared first on SecurityWeek .

---

## 8. 🟡 High Severity — Critical MongoDB Ops Manager Flaw Lets Unauthenticated Attackers Reset Admin Passwords

**CVE:** `CVE-2026-155101` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 0.5% (percentile 44%)
**Reference:** <https://thehackernews.com/2026/12/critical-mongodb-ops-manager-flaw-lets.html>

> A critical flaw in MongoDB Ops Manager lets an attacker without a login set the password of another local user account, including the Global Owner, the management console's most privileged account. MongoDB disclosed the flaw, tracked as CVE-2026-155101, yesterday and says it affects installations that let new users register themselves, a setting the company calls the default. Ops Manager is

---

## 9. 🟡 High Severity — CVE-2026-113805, CVE-2026-113806, CVE-2026-113807: Cloud Inventory / ScanWorkX / Multiple CVEs

**CVE:** `CVE-2026-113805` | `CVE-2026-113806` | `CVE-2026-113807` &nbsp;|&nbsp; **Source:** Rapid7 Blog &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.8% (percentile 57%)
**Reference:** <https://www.rapid7.com/blog/post/ve-cve-2026-113805-cve-2026-113806-cve-2026-113807-cloud-inventory-scanworkx>

> Overview While performing continuous red-teaming exercises through Vector Command , Rapid7 Intelligence discovered three vulnerabilities in the ScanWorkX software: an unauthenticated deserialization leading to RCE, an unauthenticated arbitrary file write, and an unauthenticated directory read. Product description ScanWorkX is a barcode-driven warehouse solution to help facilitate production pickin…

---
