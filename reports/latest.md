# Zero Day Pulse

_For defenders: what's being exploited, so you know what to patch first._

> **Generated:** 2026-12-23 18:39 UTC &nbsp;|&nbsp; **Total:** 36 &nbsp;|&nbsp; 🔴 KEV: 8 &nbsp;|&nbsp; 📈 High EPSS: 2 &nbsp;|&nbsp; 🟠 Zero-Day: 3 &nbsp;|&nbsp; 🟡 High: 25 &nbsp;|&nbsp; 🎯 My Stack: 4 &nbsp;|&nbsp; 🏴 Breaches: 9

---

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 51 · Earlier 5 (10%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 44
- Edge devices: collecting data since 2026-11-18 — Counted 8 · Earlier 0 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 33 · Earlier 5 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 27 · Not beatable 18
- Edge devices, fairer count: Beatable 4 · Earlier 0 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 18 warm-up, 8 old CVEs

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

## 🏴 Breach disclosures (9)

- **🔓 Leak** — Stanley Black &amp; Decker: 4,571,203 accounts leaked — Breached 2026-12-17 · Email addresses, Names, Phone numbers, Physical addresses +2 more — Have I Been Pwned, 2026-12-23 <https://haveibeenpwned.com/Breach/StanleyBlackAndDecker>
- **🔓 Leak** — Nestlé: 1,048,287 accounts leaked — Breached 2026-12-07 · Email addresses, Employers, Geographic locations, Job titles +2 more — Have I Been Pwned, 2026-12-20 <https://haveibeenpwned.com/Breach/Nestle>
- **📰 News** — W3C resets all account passwords after hackers breach its systems — Bleeping Computer, 2026-12-23 <https://www.bleepingcomputer.com/news/security/w3c-resets-all-account-passwords-after-hackers-breach-its-systems/>
- **📰 News** — Game marketplace itch.io discloses data breach affecting early users — Bleeping Computer, 2026-12-23 <https://www.bleepingcomputer.com/news/security/game-marketplace-itchio-discloses-data-breach-affecting-early-users/>
- **📰 News** — Redis Confirms Stolen Credentials Were Used to Gain Unauthorized Access After Breach — The Hacker News Security, 2026-12-23 <https://thehackernews.com/2026/12/redis-confirms-stolen-credentials-were.html>
- **📰 News** — Financial services giant Voya discloses data breach affecting advisors — Bleeping Computer, 2026-12-23 <https://www.bleepingcomputer.com/news/security/voya-financial-discloses-data-breach-exposing-financial-advisors-info/>
  - Also: Voya Financial Discloses Data Breach Impacting Thousands — SecurityWeek, 2026-12-23 <https://www.securityweek.com/voya-financial-discloses-data-breach-impacting-thousands/>
- **📰 News** — Insurance giant Sompo warns of breach exposing 27.6 million records — Bleeping Computer, 2026-12-22 <https://www.bleepingcomputer.com/news/security/insurance-giant-sompo-warns-of-breach-exposing-276-million-records/>
- **📰 News** — Hackers breach Microsoft Cloud Partner environments at Dicker Data — Bleeping Computer, 2026-12-22 <https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-cloud-partner-environments-at-dicker-data/>
- **📰 News** — Guitar Center says 4.3 million had payment card info stolen during Black Friday breach — The Record by Recorded Future, 2026-12-22 <https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach>

---

## 🧭 Threat context

### ARTEX

ARTEX is an AI pentest framework, released as open source in July 2026. Microsoft says state-backed and criminal actors now abuse it, and that it adds no new attack techniques. The FBI dates malicious use to at least August 2026. Reported ways in include stolen credentials, leaked secrets, password spraying and web app flaws. CrowdStrike says finding ARTEX is not enough to attribute an attack. An ARTEX headline does not mean a zero-day. _(as of 2026-12-23)_

- Source: Microsoft defender guidance <https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/>
- Source: FBI FLASH \(PDF\) <https://www.ic3.gov/CSA/2026/261113.pdf>
- Source: CrowdStrike explainer <https://www.crowdstrike.com/en-us/cybersecurity-101/artificial-intelligence/artex/>

---

## 🎯 My Stack Highlights

- 🟡 High Severity — postcss-selector-parser: Quadratic complexity in selector parsing allows CPU exhaustion — `CVE-2026-144684` — EPSS 1% — `node.js`
- 🟡 High Severity — Hono: AWS Lambda adapters put the \`Host\` header into the request URL without a check, leading to path confusion behind an Application Load Balancer — `CVE-2026-154431` — EPSS 1% — `aws`
- 🟡 High Severity — chrome-devtools-axi: DNS rebinding against the unauthenticated local bridge yields full control of the user's Chrome session via arbitrary CDP commands — `CVE-2026-102343` — EPSS <1% — `chrome`
- 🟡 High Severity — InfraTrust warns of exploited network device flaws, AI-powered attacks — _No CVE_ — EPSS n/a — `fortinet`

---

## 🔥 Exploited now (12)

_In CISA KEV, reported as exploited, or marked as actively exploited by CISA or the EU list._

### 1. 🔴 CISA KEV — CVE-2026-111497 Portfolio Status: Impact of Brotli Vulnerability \(CVE-2026-111497\) on Palo Alto Networks Products \(Severity: CRITICAL\)

**CVE:** `CVE-2026-111497` &nbsp;|&nbsp; **Source:** Palo Alto Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2026-11-10 (⏰ overdue by 43 days)
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-16\)
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** Google Brotli: &gt;= 1.0.3, &lt; 1.0.10; &gt;= 1.1.0, &lt; 1.1.1; &gt;= 1.2.0, &lt; 1.2.1 → fixed in 1.0.10; 1.1.1; 1.2.1 \(by branch\)
**Reference:** <https://security.paloaltonetworks.com/CVE-2026-111497>

---

### 2. 🔴 CISA KEV — CVE-2026-109618 Impact of Critical Vulnerabilities in PHP \(CVE-2026-109618, CVE-2026-109619\) on Palo Alto Networks Products \(Severity: CRITICAL\)

**CVE:** `CVE-2026-109618` | `CVE-2026-109619` &nbsp;|&nbsp; **Source:** Palo Alto Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2026-10-29 (⏰ overdue by 55 days) · 🔎 CISA asks to check for compromise
**Exploited according to:** ENISA / EU CSIRTs network \(2026-11-23\)
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** CVE-2026-109618, PHP Group PHP: &gt;= 8.2.\*, &lt; 8.2.35; &gt;= 8.3.\*, &lt; 8.3.36; &gt;= 8.4.\*, &lt; 8.4.27; &gt;= 8.5.\*, &lt; 8.5.12 → fixed in 8.2.35; 8.3.36; 8.4.27; 8.5.12 \(by branch\) · CVE-2026-109619, PHP Group PHP: &gt;= 8.2.\*, &lt; 8.2.35; &gt;= 8.3.\*, &lt; 8.3.36; &gt;= 8.4.\*, &lt; 8.4.27; &gt;= 8.5.\*, &lt; 8.5.12 → fixed in 8.2.35; 8.3.36; 8.4.27; 8.5.12 \(by branch\)
**Reference:** <https://security.paloaltonetworks.com/CVE-2026-109618>

---

### 3. 🔴 CISA KEV — CVE-2026-156441 — Quantum CatDV Server Missing Authentication for Critical Function Vulnerability

**CVE:** `CVE-2026-156441` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 0.8% (percentile 59%)
**KEV:** in catalog, due 2026-12-26 (3 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation none · automatable yes · technical impact total
**Affected / Fixed (check your version):** Quantum CatDV: &lt; 10.8.1 → fixed in 10.8.1
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-156441>

> Vendor: Quantum \| Product: CatDV. Quantum CatDV Server contains a missing authentication for critical function vulnerability that allows a remote unauthenticated attacker to create a user account, including an administrator account, and use the account to obtain authenticated access to the application. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance w…

---

### 4. 🔴 CISA KEV — CVE-2026-125615 — Six Apart Movable Type OS Command Injection Vulnerability

**CVE:** `CVE-2026-125615` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 26.4% (percentile 98%)
**KEV:** in catalog, due 2026-12-26 (3 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation none · automatable yes · technical impact total
**Affected / Fixed (check your version):** Six Apart Ltd. Movable Type: all versions except the fixed ones → fixed in 9.3.2; 9.0.12; 8.8.8 \(by branch\) · Six Apart Ltd. Movable Type Advanced: all versions except the fixed ones → fixed in 9.3.2; 9.0.12; 8.8.8 \(by branch\) · Alfasado Inc. PowerCMS: &gt;= 7.00, &lt;= 7.2; &gt;= 6.00, &lt;= 6.84; &gt;= 5.00, &lt;= 5.44 → no fixed version listed
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-125615>

> Vendor: Six Apart \| Product: Movable Type. Six Apart Movable Type contains an OS command injection vulnerability in mt-wizard.cgi that allows an unauthenticated remote attacker to execute arbitrary operating system commands by sending a specially crafted request. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Securi…

---

### 5. 🔴 CISA KEV — CVE-2026-145459 — Apple iOS and iPadOS SQL Injection Vulnerability

**CVE:** `CVE-2026-145459` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.6% (percentile 49%)
**KEV:** in catalog, due 2026-12-25 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** Apple iOS and iPadOS: &lt; 27.3.1 → fixed in 27.3.1
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-145459>

> Vendor: Apple \| Product: iOS and iPadOS. Apple iOS and iPadOS contain a SQL injection vulnerability in MobileBackup in which processing a maliciously crafted SQLite database during backup may lead to arbitrary code execution. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Updates Based on Risk \(see URL in N…

---

### 6. 🔴 CISA KEV — CVE-2026-156442 — Quantum CatDV Server Improper Neutralization of Special Elements used in an SQL Command Vulnerability

**CVE:** `CVE-2026-156442` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 0.5% (percentile 41%)
**KEV:** in catalog, due 2026-12-26 (3 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation none · automatable no · technical impact total
**Affected / Fixed (check your version):** Quantum CatDV: &lt; 10.8.1 → fixed in 10.8.1
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-156442>

> Vendor: Quantum \| Product: CatDV. Quantum CatDV Server contains an improper neutralization of special elements used in an SQL command vulnerability that allows a highly privileged authenticated user to impact application confidentiality and integrity over the network. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing S…

---

### 7. 🔴 CISA KEV — CVE-2026-144980 — Six Apart Movable Type Observable Discrepancy Vulnerability

**CVE:** `CVE-2026-144980` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 0.8% (percentile 57%)
**KEV:** in catalog, due 2026-12-26 (3 days left)
**CISA SSVC:** exploitation none · automatable yes · technical impact partial
**Affected / Fixed (check your version):** Six Apart Ltd. Movable Type: all versions except the fixed ones → fixed in 9.3.3; 9.0.13; 8.8.9 \(by branch\) · Six Apart Ltd. Movable Type Advanced: all versions except the fixed ones → fixed in 9.3.3; 9.0.13; 8.8.9 \(by branch\)
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-144980>

> Vendor: Six Apart \| Product: Movable Type. Six Apart Movable Type contains an observable discrepancy vulnerability in its Data API that allows a remote, unauthenticated attacker to obtain sensitive information through list endpoints. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Updates Based on Risk \(see…

---

### 8. 🔴 CISA KEV — CVE-2026-138442 — ServiceNow AI Platform Unsafe Reflection Vulnerability

**CVE:** `CVE-2026-138442` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 2.8% (percentile 87%)
**KEV:** in catalog, due 2026-12-25 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** ServiceNow AI Platform: &lt; Yokohama Patch 13 Hot Fix 5a; &lt; Zurich Patch 10 Hot Fix 4b; &lt; Zurich Patch 12; &lt; Zurich Patch 12a; &lt; Zurich Patch 13; &lt; Australia Patch 5; … → fixed in Yokohama Patch 13 Hot Fix 5a; Zurich Patch 10 Hot Fix 4b; Zurich Patch 12; Zurich Patch 12a; Zurich Patch 13; Australia Patch 5; … \(by branch\)
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-138442>

> Vendor: ServiceNow \| Product: ServiceNow AI Platform. ServiceNow AI Platform contains a use of externally-controlled input to select classes or code \(“unsafe reflection”\) vulnerability that allows an unauthenticated remote attacker to bypass script sandbox restrictions and execute arbitrary code on an affected instance. Required action: Apply mitigations in accordance with vendor instructions, ens…

---

### 9. 🟠 Zero-Day — ServiceNow warns of AI Platform zero-day exploited in attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-23
**Possibly CVE-2026-138442, in KEV since 2026-12-22** (matched by vendor and product name, not confirmed)
**Reference:** <https://www.bleepingcomputer.com/news/security/servicenow-warns-of-ai-platform-zero-day-exploited-in-attacks/>

> ServiceNow warned customers to patch a critical-severity zero-day vulnerability in its AI Platform that threat actors have been exploiting in the wild. \[...\]

---

### 10. 🟠 Zero-Day — Critical Trellix Vulnerabilities Linked to Zero-Day Attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-23
**Reference:** <https://www.securityweek.com/critical-trellix-vulnerabilities-linked-to-zero-day-attacks/>

> The cybersecurity firm has patched three HX appliance flaws, but it’s unclear how many of them were exploited before fixes arrived. The post Critical Trellix Vulnerabilities Linked to Zero-Day Attacks appeared first on SecurityWeek .

---

### 11. 🟠 Zero-Day — CISA Calls for Urgent Patching of ServiceNow Flaw Exploited as Zero-Day

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-23
**Possibly CVE-2026-138442, in KEV since 2026-12-22** (matched by vendor and product name, not confirmed)
**Reference:** <https://www.securityweek.com/cisa-calls-for-urgent-patching-of-servicenow-flaw-exploited-as-zero-day/>

> The sandbox escape could allow remote, unauthenticated attackers to execute arbitrary code on affected instances. The post CISA Calls for Urgent Patching of ServiceNow Flaw Exploited as Zero-Day appeared first on SecurityWeek .

---

### 12. 🟡 High Severity — InfraTrust warns of exploited network device flaws, AI-powered attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-23
**My Stack:** `fortinet`
**Reference:** <https://www.bleepingcomputer.com/news/security/infratrust-warns-of-exploited-network-device-flaws-ai-powered-attacks/>

> Eclypsium's December InfraTrust report warns of attacks targeting network appliances from Fortinet, F5, Cisco, and Palo Alto Networks, as threat actors increasingly use AI agents to exploit vulnerabilities. \[...\]

---

## 📋 New advisories (24)

_We did not recognise a report of exploitation in our sources. There may still be one._

### 13. 🟡 High Severity — Critical MongoDB Ops Manager Flaw Lets Unauthenticated Attackers Reset Admin Passwords

**CVE:** `CVE-2026-155101` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-23
**EPSS:** 0.5% (percentile 44%)
**CISA SSVC:** exploitation none · automatable yes · technical impact total
**Affected / Fixed (check your version):** MongoDB Ops Manager: &gt;= 9.0.0, &lt;= 9.0.3; &gt;= 8.0.0, &lt;= 8.0.29 → no fixed version listed
**Reference:** <https://thehackernews.com/2026/12/critical-mongodb-ops-manager-flaw-lets.html>

> A critical flaw in MongoDB Ops Manager lets an attacker without a login set the password of another local user account, including the Global Owner, the management console's most privileged account. MongoDB disclosed the flaw, tracked as CVE-2026-155101, yesterday and says it affects installations that let new users register themselves, a setting the company calls the default. Ops Manager is

---

### 14. 🟡 High Severity — OpenClaw : message.action could trust spoofed requester provenance

**CVE:** `CVE-2026-100579` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.2% (percentile 14%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** npm openclaw: &lt; 2026.7.1 → fixed in 2026.7.1
**Reference:** <https://github.com/advisories/GHSA-4wvr-f35r-f8w4>

> Summary \`message.action\` could trust spoofed requester provenance. In affected versions, a write-scoped caller in an identity-bearing Gateway deployment could supply another sender's identifier to channel authorization checks. This advisory is scoped to Gateway authentication modes that honor caller identity and narrower operator scopes. Shared-secret token and password callers are full trusted op…

---

### 15. 🟡 High Severity — OpenClaw: Trusted-host DNS checks could admit unspecified addresses

**CVE:** `CVE-2026-100574` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.2% (percentile 14%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** npm openclaw: &lt; 2026.8.1 → fixed in 2026.8.1
**Reference:** <https://github.com/advisories/GHSA-72p2-79fg-pvph>

> Summary Trusted-host DNS checks could admit unspecified addresses. In affected versions, a trusted hostname that resolved to \`0.0.0.0\` or \`::\` could connect to a loopback service despite OpenClaw's SSRF destination checks. This advisory is scoped to fetches that use the trusted-host DNS recheck. It does not change OpenClaw's trusted-operator model: authenticated Gateway operators, installed plugin…

---

### 16. 🟡 High Severity — OpenAM: Stored/pre-auth SSRF bypass via IPv6 transition addresses \(NAT64/6to4/Teredo\)

**CVE:** `CVE-2026-102689` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.4% (percentile 36%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** maven org.openidentityplatform.openam:openam-shared: = 16.1.2 → fixed in 16.1.3 · maven org.openidentityplatform.openam:openam-oauth2: = 16.1.2 → fixed in 16.1.3
**Reference:** <https://github.com/advisories/GHSA-xq25-2x9w-94w9>

> Summary OpenAM 16.1.2 added a URL validator that is meant to stop server-side request forgery \(SSRF\) through URLs that OpenAM fetches on a client's behalf: the \`sector\_identifier\_uri\` supplied during OpenID Connect dynamic client registration \(CVE-2026-63467\) and the callback URL registered through the entitlement listener REST endpoint \(CVE-2026-63484\). The address check in that validator is inco…

---

### 17. 🟡 High Severity — OpenAM: unauthenticated federation-management operations via Liberty ID-FF endpoints

**CVE:** `CVE-2026-104878` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.3% (percentile 18%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** maven org.openidentityplatform.openam:openam-federation-library: &lt;= 16.1.2 → fixed in 16.1.3
**Reference:** <https://github.com/advisories/GHSA-qcqm-7432-wg7r>

> Summary OpenAM's legacy Liberty ID-FF \(Liberty Alliance 1.x\) federation endpoints — the SOAP receiver and the HTTP-Redirect binding servlets — accept federation-management requests without authenticating the caller. With the default configuration these requests are not required to be signed, so nothing verifies that a request really comes from the circle-of-trust partner it claims to come from, an…

---

### 18. 🟡 High Severity — Snowflake drivers: Workload identity attestation generated before login host validation

**CVE:** `CVE-2026-86600` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.3% (percentile 25%)
**CISA SSVC:** exploitation none · automatable no · technical impact total
**Affected / Fixed (check your version):** npm snowflake-sdk: &gt;= 2.1.1, &lt; 3.3.0 → fixed in 3.3.0 · pip snowflake-connector-python: &gt;= 3.14.1, &lt; 4.7.3 → fixed in 4.7.3 · maven net.snowflake:snowflake-jdbc: &gt;= 3.24.0, &lt; 4.3.4 → fixed in 4.3.4 · 5 more in the advisory
**Reference:** <https://github.com/advisories/GHSA-q57w-g8rw-8595>

> In affected Snowflake drivers, WORKLOAD\_IDENTITY authentication requests a cloud workload-identity token and attaches it to the login request without verifying that the configured host is a Snowflake endpoint. An attacker who can modify the connection configuration can cause the driver to mint a fresh attestation and send it to a host they control. The captured token can be replayed to Snowflake f…

---

### 19. 🟡 High Severity — NetBird: Arbitrary Root File Read via Unauthenticated NetBird Daemon Socket

**CVE:** `CVE-2026-149154` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.3% (percentile 22%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** go github.com/netbirdio/netbird: &gt;= 0.75.0, &lt; 0.76.1 → fixed in 0.76.1
**Reference:** <https://github.com/advisories/GHSA-28q5-j9qm-gx35>

> Summary Any unprivileged local user can make the NetBird daemon read arbitrary files as root. The daemon socket at \`/var/run/netbird.sock\` accepts unauthenticated local requests. By setting an arbitrary path through \`RegisterUILog\` and then requesting a debug bundle, an attacker can cause the root-privileged daemon to include that file in the bundle and upload it to an attacker-controlled loopback…

---

### 20. 🟡 High Severity — chrome-devtools-axi: DNS rebinding against the unauthenticated local bridge yields full control of the user's Chrome session via arbitrary CDP commands

**CVE:** `CVE-2026-102343` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.5% (percentile 44%)
**CISA SSVC:** exploitation poc · automatable no · technical impact total
**My Stack:** `chrome`
**Affected / Fixed (check your version):** npm chrome-devtools-axi: &lt;= 0.1.26 → fixed in 0.1.27
**Reference:** <https://github.com/advisories/GHSA-x439-jhfh-v9x2>

> Summary \`chrome-devtools-axi\` runs a long-lived local "bridge" HTTP server \(default \`http:​//127.0.0.1:9224\`\) that proxies requests straight into \`chrome-devtools-mcp\`, which drives a real Chrome instance over the Chrome DevTools Protocol \(CDP\). The server's request handler dispatches purely on HTTP method and path: it performs \*\*no \`Host\` header validation, no \`Origin\` validation, and no authentic…

---

### 21. 🟡 High Severity — fastCRW: Admin and metrics routes are not covered by API key authentication, and CORS defaults to permissive

**CVE:** `CVE-2026-102288` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.6% (percentile 50%)
**CISA SSVC:** exploitation none · automatable yes · technical impact partial
**Affected / Fixed (check your version):** rust crw-server: &lt; 0.26.1 → fixed in 0.26.1
**Reference:** <https://github.com/advisories/GHSA-qq8c-fch4-cxq7>

> Impact In \`crw-server\` before 0.26.1 the API key authentication layer was applied only to the API router. Three operational routes were mounted on the base router and therefore sat outside that boundary: - \`POST /admin/breakers/reset\` - \`GET /metrics\` - \`GET /metrics/renderer-breakers\` On a deployment that had API keys configured, these three routes were still reachable with no credential. The who…

---

### 22. 🟡 High Severity — AbstractIntegratedModule: Pickle loads Security Vulnerability in the P2P Layer

**CVE:** `CVE-2026-97386` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 1.0% (percentile 64%)
**CISA SSVC:** exploitation none · automatable yes · technical impact total
**Affected / Fixed (check your version):** pip AbstractIntegratedModule: &gt;= 0.1.0, &lt; 0.8.2 → no fixed version listed
**Reference:** <https://github.com/advisories/GHSA-cj6c-8r52-wgg4>

> \- Vulnerabilities and Impacts AbstractIntegratedModule has a Vulnerability in its P2P Layer using Socket based comms, The Vulnerability includes: - Vulnerability — pickle.loads\(\) before signature verification \(line 6797\) CONFIRMED. The exact sequence is: message = pickle.loads\(data\) # line 6797 — deserializes first if not self.\_verify\_signature\(...\): # line 6802 — verifies AFTER This is a real pre…

---

### 23. 🟡 High Severity — AbstractIntegratedModule: Any IPs Allowed in specific edge Case Security Vulnerability in the P2P Layer

**CVE:** `CVE-2026-97385` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.9% (percentile 62%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** pip AbstractIntegratedModule: &gt;= 0.1.0, &lt; 0.8.2 → fixed in 0.8.2
**Reference:** <https://github.com/advisories/GHSA-38q3-4r84-crr8>

> \- Vulnerabilities and Impacts AbstractIntegratedModule has a Vulnerability in its P2P Layer using Socket based comms, The Vulnerability includes: ✅ Vulnerability — allowed\_ips empty = allow all \(line 5714\) CONFIRMED. The logic: if self.allowed\_ips and ip not in self.allowed\_ips: return False When allowed\_ips is an empty set \(default, line 5652\), the condition short-circuits to False → return True…

---

### 24. 🟡 High Severity — mcp-shell-server: Allowlisted \`git\` permits arbitrary command execution via unfiltered \`git -c\` config keys \(core.fsmonitor, diff.external\)

**CVE:** `CVE-2026-85735` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 1.2% (percentile 70%)
**CISA SSVC:** exploitation poc · automatable no · technical impact total
**Affected / Fixed (check your version):** pip mcp-shell-server: &lt;= 1.1.1 → fixed in 1.1.2
**Reference:** <https://github.com/advisories/GHSA-56qh-7rgp-wfgr>

> Summary mcp-shell-server runs shell commands for MCP clients and relies on a command allowlist plus per command argument hardening to stay safe. The project explicitly promises that even when git is on the allowlist, it cannot be used to run arbitrary commands. Its SECURITY.md states that default argument hardening rejects "git external aliases such as git -c alias.pwn=\!sh -c "touch marker" pwn ev…

---

### 25. 🟡 High Severity — OpenAM: Pre-authentication LDAP injection \(certificate authentication\)

**CVE:** `CVE-2026-63488` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.5% (percentile 45%)
**CISA SSVC:** exploitation none · automatable yes · technical impact partial
**Affected / Fixed (check your version):** maven org.openidentityplatform.openam:openam-core: &lt;= 16.1.1 → fixed in 16.1.2
**Reference:** <https://github.com/advisories/GHSA-q49f-qmq2-hgc9>

> Summary The certificate authentication module builds LDAP search filters from certificate Subject DN attribute values \(e.g. CN, UID\) by direct string concatenation, without RFC 4515 escaping \(\`AMCertStore.setSearchFilter\`\). An attacker who can present a client certificate with LDAP filter metacharacters \(\`\*\`, \`\(\`, \`\)\`, \`\\\`\) in its Subject DN can inject into the filter. This occurs \*\*pre-authentica…

---

### 26. 🟡 High Severity — OpenAM has pre-authentication SSRF \(CRL Distribution Point fetch\)

**CVE:** `CVE-2026-63485` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.4% (percentile 32%)
**CISA SSVC:** exploitation none · automatable yes · technical impact partial
**Affected / Fixed (check your version):** maven org.openidentityplatform.openam:openam-certs: &lt;= 16.1.1 → fixed in 16.1.2
**Reference:** <https://github.com/advisories/GHSA-4cw7-9wf6-5536>

> Summary When CRL checking is enabled in the certificate authentication module, OpenAM fetches the CRL Distribution Point URL taken from a presented client certificate \*\*before\*\* completing PKIX trust-chain validation. An unauthenticated attacker can present a self-signed certificate carrying a crafted \`crlDistributionPoints\` extension and make the server issue an HTTP request to an arbitrary URL —…

---

### 27. 🟡 High Severity — OpenAM has stored SSRF via entitlement listener registration

**CVE:** `CVE-2026-63484` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.4% (percentile 39%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** maven org.openidentityplatform.openam:openam-rest: &lt; 16.1.2 → fixed in 16.1.2
**Reference:** <https://github.com/advisories/GHSA-g499-5qm8-4grm>

> Summary The entitlement listener REST endpoint \(\`POST /openam/ws/1/entitlement/listener\`\) registers a client-supplied \`url\` as a policy-change notification callback without validating its scheme, host or address. When any entitlement policy is created, modified or deleted, OpenAM issues an HTTP POST \(with policy metadata in the body\) to every registered URL — a \*\*persistent, stored server-side req…

---

### 28. 🟡 High Severity — OpenAM has remote code execution via XACML policy import

**CVE:** `CVE-2026-63468` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**Affected / Fixed (check your version):** maven org.openidentityplatform.openam:openam-entitlements: &lt;= 16.1.1 → fixed in 16.1.2
**Reference:** <https://github.com/advisories/GHSA-f4gj-9m66-8rcx>

> Summary The XACML policy import endpoint \(\`/xacml/policies\`\) instantiates arbitrary classes from attacker-controlled XACML XML. \`XACMLPrivilegeUtils.createDefaultObject\(\)\` calls \`Class.forName\(className\).newInstance\(\)\`, where \`className\` is taken from the \`DataType\` attribute of \`&lt;AttributeValue&gt;\` elements in the imported policy, with no allowlist. The \`instanceof\` type check runs only \*after\* ins…

---

### 29. 🟡 High Severity — OpenAM has SSRF in OIDC dynamic client registration

**CVE:** `CVE-2026-63467` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.5% (percentile 43%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** maven org.openidentityplatform.openam:openam-oauth2: &lt;= 16.1.1 → fixed in 16.1.2
**Reference:** <https://github.com/advisories/GHSA-7c7p-4mff-c9vg>

> Summary The OpenID Connect dynamic client registration endpoint \(\`POST /oauth2/connect/register\`\) fetches the client-supplied \`sector\_identifier\_uri\` without validating the URL's scheme, host, or address. This lets an attacker make the server issue an HTTP GET to an arbitrary URL — a \*\*server-side request forgery \(SSRF\)\*\*. When open dynamic client registration is enabled, it is exploitable \*\*witho…

---

### 30. 🟡 High Severity — OpenAM has unauthenticated stored SSRF \(JAXRPC notification registration\)

**CVE:** `CVE-2026-63463` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.6% (percentile 49%)
**CISA SSVC:** exploitation none · automatable yes · technical impact partial
**Affected / Fixed (check your version):** maven org.openidentityplatform.openam:openam-core: &lt;= 16.1.1 → fixed in 16.1.2
**Reference:** <https://github.com/advisories/GHSA-w858-46wv-v45w>

> Summary An unauthenticated attacker can register an arbitrary callback URL via the legacy JAXRPC endpoint \(\`/jaxrpc/\*\`, methods \`registerNotificationURL\` / \`registerNotificationURL\_idrepo\`\). OpenAM then sends a server-side HTTP POST to every registered URL on each service-configuration change, resulting in a \*\*persistent, stored server-side request forgery \(SSRF\)\*\*. No authentication is required t…

---

### 31. 🟡 High Severity — suricata-update: rule archive path traversal allows arbitrary file write

**CVE:** `CVE-2026-63347` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 1.5% (percentile 76%)
**CISA SSVC:** exploitation none · automatable no · technical impact total
**Affected / Fixed (check your version):** pip suricata-update: &lt; 1.3.8 → fixed in 1.3.8
**Reference:** <https://github.com/advisories/GHSA-6v4p-4w5x-9fp2>

> Impact suricata-update's embedded-file handling for downloaded rule archives did not confine destination paths for files referenced by rule keywords such as \`lua\`, \`filemd5\`, \`filesha1\`, and \`filesha256\`. A malicious tar or zip rule archive can reference members containing \`../\` so that suricata-update writes attacker-controlled files outside the configured rules directory. Patches Upgrade to suri…

---

### 32. 🟡 High Severity — KeyGuard Express has cross-tenant authorization bypass in org-scoped admin tokens

**CVE:** `CVE-2026-81874` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.7% (percentile 55%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** npm keyguard-express: &lt; 0.4.0 → fixed in 0.4.0
**Reference:** <https://github.com/advisories/GHSA-f3h5-h6ch-chp2>

> keyguard-express supports two admin token roles: owner \(full access\) and org\_admin \(intended to be scoped to a single organization\). The middleware requireOrgAccess only verified that a calling token had an organization assigned to it — it did not verify that the organization matched the specific resource being acted on. As a result, the following endpoints performed no ownership check against the…

---

### 33. 🟡 High Severity — DevGuard: Broken Object-Level Authorization on GET endpoints leaks dependency-vulnerability details and release SBOMs/VEX across tenants \(including private assets\)

**CVE:** `CVE-2026-63479` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.8% (percentile 58%)
**CISA SSVC:** exploitation poc · automatable no · technical impact partial
**Affected / Fixed (check your version):** go github.com/l3montree-dev/devguard: &lt;= 1.7.3 → fixed in 1.8.0
**Reference:** <https://github.com/advisories/GHSA-rc2h-3q45-5h55>

> Summary DevGuard's multi-tenant backend exposes several \*\*read\*\* \(\`GET\`\) endpoints that look up resources—dependency vulnerabilities and releases—by a raw UUID taken from the URL path, without verifying that the UUID belongs to the organization/project/asset identified in the same URL, or to the authenticated user. Route-level RBAC only authorizes the \*carrier\* path \(org/project/asset slugs\); it d…

---

### 34. 🟡 High Severity — Hono: AWS Lambda adapters put the \`Host\` header into the request URL without a check, leading to path confusion behind an Application Load Balancer

**CVE:** `CVE-2026-154431` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 0.7% (percentile 56%)
**CISA SSVC:** exploitation none · automatable yes · technical impact partial
**My Stack:** `aws`
**Affected / Fixed (check your version):** npm @​hono/aws-lambda: &lt;= 1.0.2 → fixed in 1.0.3 · npm @​hono/lambda-edge: &lt;= 1.0.2 → fixed in 1.0.3 · npm hono: &lt; 4.13.26 → fixed in 4.13.26
**Reference:** <https://github.com/advisories/GHSA-fchq-xxfc-3c5m>

> Summary The AWS Lambda adapter joined the \`Host\` header and the path as text to build the request URL, and did not check the \`Host\` value. A value such as \`x/admin#\` changed the path that Hono routes on. Details When the event has no \`requestContext.domainName\`, the adapter takes the host from the \`Host\` header. Events from an Application Load Balancer are like this. With \`Host: x/admin#\`, a reque…

---

### 35. 🟡 High Severity — pnpm v12 global-virtual-store escape: dependency manifest version path traversal writes files outside the store

**CVE:** `CVE-2026-145650` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 1.4% (percentile 74%)
**CISA SSVC:** exploitation poc · automatable yes · technical impact total
**Affected / Fixed (check your version):** npm pnpm: &gt;= 12.0.0, &lt; 12.10.0 → fixed in 12.10.0
**Reference:** <https://github.com/advisories/GHSA-jg5c-8mvg-5wph>

> Summary On the Rust pnpm v12 install path, a dependency's \`package.json\` \`version\` string is copied verbatim into the global-virtual-store slot directory and never checked for path traversal. When a project runs with \`enable-global-virtual-store=true\`, a fresh or resolving install \(\`pnpm install\` with no or a stale lockfile, \`pnpm add\`, \`pnpm update\`\) of an attacker-published tarball or git depend…

---

### 36. 🟡 High Severity — postcss-selector-parser: Quadratic complexity in selector parsing allows CPU exhaustion

**CVE:** `CVE-2026-144684` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-22
**EPSS:** 1.1% (percentile 68%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**My Stack:** `node.js`
**Affected / Fixed (check your version):** npm postcss-selector-parser: &gt;= 4.0.0-rc.0, &lt; 6.1.6 → fixed in 6.1.6 · npm postcss-selector-parser: &gt;= 7.0.0, &lt; 7.1.8 → fixed in 7.1.8
**Reference:** <https://github.com/advisories/GHSA-67xj-gfww-g738>

> Summary Four code paths made selector parsing quadratic, so a crafted selector of tens of kilobytes can occupy a CPU core for seconds \(a 48 KB selector takes about 21 s\). Only services that parse untrusted selectors synchronously are exposed. Build-time use on trusted CSS is not affected. Details Each of these paths does work proportional to accumulated state for every element of the selector. Lin…

---

_Exploited-vulnerabilities list: ENISA and the EU CSIRTs network, via CIRCL Vulnerability-Lookup_ <https://vulnerability.circl.lu/kev-catalogs>
