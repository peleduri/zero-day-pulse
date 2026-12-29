# Zero Day Pulse

_For defenders: what's being exploited, so you know what to patch first._

> **Generated:** 2026-12-29 07:01 UTC &nbsp;|&nbsp; **Total:** 14 &nbsp;|&nbsp; 🔴 KEV: 5 &nbsp;|&nbsp; 📈 High EPSS: 0 &nbsp;|&nbsp; 🟠 Zero-Day: 7 &nbsp;|&nbsp; 🟡 High: 2 &nbsp;|&nbsp; 🎯 My Stack: 2 &nbsp;|&nbsp; 🏴 Breaches: 19

---

## 🔥 Exploited now (9)

_In CISA KEV, reported as exploited, or marked as actively exploited by CISA or the EU list._

### 1. 🔴 CISA KEV — CVE-2026-152654 — SonicWall SMA1000 Appliances Authentication Bypass Using an Alternate Path or Channel Vulnerability

**CVE:** `CVE-2026-152654` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-28
**EPSS:** 2.0% (percentile 82%)
**KEV:** in catalog, due 2026-12-31 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** SonicWall SMA1000: 12.4.3-03670 \(platform-hotfix\) and older versions → no fixed version listed
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-152654>

> Vendor: SonicWall \| Product: SMA1000 Appliances. SonicWall SMA1000 Appliances contain an authentication bypass using an alternate path or channel in the management console REST API vulnerability. A remote unauthenticated attacker with access to the management interface can read appliance configuration and modify security-relevant settings; when SSH is reachable, exploitation may enable takeover of…

---

### 2. 🔴 CISA KEV — 28th December– Threat Intelligence Report

**CVE:** `CVE-2026-125351` | `CVE-2026-145459` | `CVE-2026-121278` | `CVE-2026-149407` &nbsp;|&nbsp; **Source:** Check Point Research &nbsp;|&nbsp; **Published:** 2026-12-28
**EPSS:** 1.8% (percentile 80%)
**KEV:** in catalog, due 2026-12-25 (⏰ overdue by 4 days) · 🔎 CISA asks to check for compromise
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-22\)
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** CVE-2026-125351, IBM Verify Identity Access: &gt;= 11.0, &lt;= 11.0.3.2 Interim Fix 001 → no fixed version listed · CVE-2026-125351, IBM Security Verify Access: &gt;= 10.0, &lt;= 10.0.9.4 Interim Fix 001 → no fixed version listed · CVE-2026-145459, Apple iOS and iPadOS: &lt; 27.3.1 → fixed in 27.3.1 · 2 more in the advisory
**Reference:** <https://research.checkpoint.com/2026/28th-december-threat-intelligence-report-2/>

> For the latest discoveries in cyber research for the week of 28th December, please download our Threat Intelligence Bulletin. TOP ATTACKS AND BREACHES Cryptocurrency exchange Coinbase confirmed that attackers exploited a platform bug to steal corporate funds. The theft was estimated at $85.6 million across 40 wallets. Coinbase did not confirm that figure but said \[…\] The post 28th December– Threat…

---

### 3. 🔴 CISA KEV — CVE-2026-155261 — Rocket Software Rocket Terminal Emulator Missing Authentication for Critical Function Vulnerability

**CVE:** `CVE-2026-155261` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-28
**EPSS:** 0.6% (percentile 49%)
**KEV:** in catalog, due 2026-12-31 (2 days left)
**CISA SSVC:** exploitation none · automatable yes · technical impact partial
**Affected / Fixed (check your version):** Rocket Software Rocket Terminal Emulator Web Edition \(RTE Web\): &gt;= 10.0.0 → no fixed version listed
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-155261>

> Vendor: Rocket Software \| Product: Rocket Terminal Emulator. Rocket Software Rocket Terminal Emulator Web Edition \(RTE Web\) contains a missing authentication for critical function vulnerability that could allow a remote, unauthenticated attacker to use the vulnerable application as a proxy to establish TCP connections via WebSocket to any address accessible by the application, including otherwise…

---

### 4. 🔴 CISA KEV — TYPO3 CMS: Information Disclosure in Form Framework

**CVE:** `CVE-2026-125160` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-28
**EPSS:** 0.9% (percentile 62%)
**KEV:** in catalog, due 2026-12-14 (⏰ overdue by 15 days)
**CISA SSVC:** exploitation active · automatable no · technical impact partial
**My Stack:** `nginx`
**Affected / Fixed (check your version):** composer typo3/cms-form: &gt;= 14.0.0, &lt; 14.3.12 → fixed in 14.3.12 · composer typo3/cms-form: &gt;= 13.0.0, &lt; 13.4.40 → fixed in 13.4.40 · composer typo3/cms-form: &gt;= 12.0.0, &lt; 12.4.52 → fixed in 12.4.52 · 2 more in the advisory
**Reference:** <https://github.com/advisories/GHSA-98gj-8653-gqjx>

> Problem Files uploaded through FileUpload or ImageUpload elements are stored in an unguessable sub-folder that remains the same for the whole form session. If storing an uploaded file failed, for example because of a file name exceeding the file system's length limit, the raw error message was shown to the frontend user disclosing the storage path including the unguessable folder name and the serv…

---

### 5. 🔴 CISA KEV — CVE-2026-139968 — Six Apart Movable Type Code Injection Vulnerability

**CVE:** `CVE-2026-139968` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-28
**EPSS:** 2.2% (percentile 84%)
**KEV:** in catalog, due 2026-12-31 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** Six Apart Ltd. Movable Type: all versions except the fixed ones → fixed in 9.3.3; 9.0.13; 8.8.9 \(by branch\) · Six Apart Ltd. Movable Type Advanced: all versions except the fixed ones → fixed in 9.3.3; 9.0.13; 8.8.9 \(by branch\)
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-139968>

> Vendor: Six Apart \| Product: Movable Type. Six Apart Movable Type contains a code injection vulnerability that may allow a remote unauthenticated attacker to execute arbitrary Perl code. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Updates Based on Risk \(see URL in Notes\) guidance and CISA’s “Forensics Tr…

---

### 6. 🟠 Zero-Day — Halo Confirms Hackers Are Exploiting Halo2Shell on Unpatched Self-Hosted HaloPSA Servers

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://thehackernews.com/2026/12/halo-confirms-hackers-are-exploiting.html>

> Halo has disclosed that it's seeing limited exploitation associated with a newly disclosed critical security flaw in the HaloPSA Professional Services Automation \(PSA\) platform. "Exploitation of the zero-day vulnerability published yesterday has now been observed in some unpatched self-hosted instances," the company said in an update. "Hosted instances are all patched and show no evidence of

---

### 7. 🟠 Zero-Day — HaloPSA urges self-hosted users to go offline amid zero-day attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-28
**Reference:** <https://www.bleepingcomputer.com/news/security/halopsa-urges-self-hosted-users-to-go-offline-amid-zero-day-attacks/>

> Hackers are exploiting a critical vulnerability in unpatched, self-hosted HaloPSA platforms used by IT service providers, after the exploit code became publicly available. \[...\]

---

### 8. 🟠 Zero-Day — mailcow Warns of Attacks Targeting SOGo Flaw That Can Expose Every Mailbox on a Server

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html>

> Attackers are exploiting a flaw in SOGo, the webmail and calendar service that the open-source mail server suite mailcow turns on by default, the project warned yesterday after receiving reports of attacks. The bug lets anyone read files inside the SOGo container without signing in, and it says the information in those files can give access to every mailbox on the server. The only release with

---

### 9. 🟠 Zero-Day — PaperCut NG/MF Zero-Days Exploited in AI-Assisted Attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-28
**Reference:** <https://www.securityweek.com/papercut-ng-mf-zero-days-exploited-in-ai-assisted-attacks/>

> PaperCut recommends disconnecting servers from the internet until patches are released on December 28. The post PaperCut NG/MF Zero-Days Exploited in AI-Assisted Attacks appeared first on SecurityWeek .

---

## 🎯 My Stack Highlights

- 🔴 CISA KEV — TYPO3 CMS: Information Disclosure in Form Framework — `CVE-2026-125160` — EPSS 1% — `nginx`
- 🟡 High Severity — Validator has remote code execution in the checker service through request-supplied schemas — `CVE-2026-161211` — EPSS n/a — `docker`

---

## 📋 New advisories (5)

_We did not recognise a report of exploitation in our sources. There may still be one._

### 10. 🟠 Zero-Day — Citrix Says Hacker Stole Customer Data in Endpoint Management Cloud Breach, Urges Credential Rotation

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html>

> An attacker broke into Citrix Endpoint Management \(CEM\), a cloud service that companies use to manage employee devices, and copied customer data last Thursday, Citrix said on Monday. The theft affected some customers, but the advice is for all of them: rotate every credential configured through the service, even at organizations the company has not contacted. The service stores secrets that

---

### 11. 🟠 Zero-Day — ⚡ Recap: iPhone 0-Day, Halo2Shell, Uncensored AI Models, W3C Breach, Coinbase Hack and More

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-28
**Reference:** <https://thehackernews.com/2026/12/recap-iphone-0-day-halo2shell.html>

> Cover up the first half of a few stories this week and try to guess how the attackers got in. Someone's been digging through the board's emails for bank details. Would you have guessed a bug in the tool that checks the code on web pages? Or that a break-in that reached customers' databases started with a tool developers use to keep an eye on software builds? It works the other way around, too.

---

### 12. 🟠 Zero-Day — Abuse With RMMs: The Needle in a Haystack

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Unit 42 \(Palo Alto\) &nbsp;|&nbsp; **Published:** 2026-12-28
**Reference:** <https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/>

> Discover how attackers exploit legitimate RMM tools like ScreenConnect and AnyDesk to deploy malware, and how defenders can hunt malicious RMM abuse. The post Abuse With RMMs: The Needle in a Haystack appeared first on Unit 42 .

---

### 13. 🟡 High Severity — Validator has remote code execution in the checker service through request-supplied schemas

**CVE:** `CVE-2026-161211` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-28
**CISA SSVC:** exploitation none · automatable yes · technical impact total
**My Stack:** `docker`
**Affected / Fixed (check your version):** maven nu.validator:validator: &lt;= 26.12.12 → no fixed version listed · npm vnu-jar: &lt; 26.12.22 → fixed in 26.12.22
**Reference:** <https://github.com/advisories/GHSA-h42g-x9f9-rgvr>

> Impact When the checker runs as a web service — \`nu.validator.servlet.Main\`, \`vnu.war\`, or the Docker image — an unauthenticated request can run arbitrary commands on the server, as the user the checker runs as. It can also read any file that user can read. The service’s \`schema\` and \`preset\` request parameters took arbitrary schema URLs, \`data:\` URLs included, and the checker fetched and compiled…

---

### 14. 🟡 High Severity — MantisBT: Private Bugnote Files Disclosure via Issue Cloning or Bulk Copying

**CVE:** `CVE-2026-161167` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-28
**Affected / Fixed (check your version):** composer mantisbt/mantisbt: &lt;= 2.28.4 → fixed in 2.29.0
**Reference:** <https://github.com/advisories/GHSA-jpf2-wjmq-x6cf>

> Summary A low-privileged user can clone a public issue, copying attachments linked to private notes on the parent issue that they do not have access to. These copied attachments lose their association with the private note and become public. Hidden parent notes are also copied into the child issue, creating additional metadata leakage through child-issue history, even though the copied private not…

---

## 🏴 Breach disclosures (19)

- **🔓 Leak** — Stanley Black &amp; Decker: 4,571,203 accounts leaked — Breached 2026-12-17 · Email addresses, Names, Phone numbers, Physical addresses +2 more — Have I Been Pwned, 2026-12-23 <https://haveibeenpwned.com/Breach/StanleyBlackAndDecker>
- **📋 State notice** — Vagaro: 71,910 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-10-23 — Washington State Attorney General's Office, 2026-12-21 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Consumer Portfolio Services, Inc.: 71,185 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-11-12 — Washington State Attorney General's Office, 2026-12-18 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Guitar Center, Inc.: 117,924 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-11-27 — Washington State Attorney General's Office, 2026-12-15 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Avant, LLC: 596,917 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-04-08 to 2026-10-26 — Washington State Attorney General's Office, 2026-12-07 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Proliance Surgeons, Inc.: 1,689,801 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-07-30 to 2026-09-02 — Washington State Attorney General's Office, 2026-12-01 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Osaic Wealth, Inc.: 55,131 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-11-01 to 2026-11-09 — Washington State Attorney General's Office, 2026-11-30 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Giftly Inc.: 2,139 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-08-08 to 2026-08-09 — Washington State Attorney General's Office, 2026-11-30 <https://www.atg.wa.gov/data-breach-notifications>
- **📰 News** — Lantern VPN Breach Exposed Android and Linux Signing Keys, Direct APK Downloads Still Use One — The Hacker News Security, 2026-12-29 <https://thehackernews.com/2026/12/lantern-vpn-breach-exposed-android-and.html>
- **📰 News** — Citrix Says Hacker Stole Customer Data in Endpoint Management Cloud Breach, Urges Credential Rotation — The Hacker News Security, 2026-12-29 <https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html>
- **📰 News** — Hackers Breached Ansible Galaxy and Planted Code Targeting Users’ GitHub OAuth Tokens — The Hacker News Security, 2026-12-29 <https://thehackernews.com/2026/12/hackers-breached-ansible-galaxy-and.html>
- **📰 News** — Blackboard confirms security breach behind global LMS outage — Bleeping Computer, 2026-12-28 <https://www.bleepingcomputer.com/news/security/blackboard-confirms-security-breach-behind-global-lms-outage/>
- **📰 News** — Cyberattack disrupts access to hundreds of scientific journals — The Record by Recorded Future, 2026-12-28 <https://therecord.media/cyberattack-disrupts-access-to-science-journals>
- **📰 News** — Coinbase confirms security incident after $84 million stolen on Christmas Day — The Record by Recorded Future, 2026-12-28 <https://therecord.media/coinbase-crypto-theft-cyberattack>
- **📰 News** — Mistral AI discloses breach, asks users to rotate credentials — Bleeping Computer, 2026-12-28 <https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/>
- **📰 News** — French law firm whose clients include Telegram’s Durov confirms cyberattack — The Record by Recorded Future, 2026-12-28 <https://therecord.media/france-cyberattack-ransomware-anubis>
- **📰 News** — Academic publishing giant Springer Nature hit by cyberattack — Bleeping Computer, 2026-12-28 <https://www.bleepingcomputer.com/news/security/academic-publishing-giant-springer-nature-hit-by-cyberattack/>
- **📰 News** — Mistral AI Discloses Security Breach Affecting Vibe Users — SecurityWeek, 2026-12-28 <https://www.securityweek.com/mistral-ai-discloses-security-breach-affecting-vibe-users/>
- **📰 News** — UK Telecommunications Company Vodafone Says Digital Business Hit by a Cyberattack — SecurityWeek, 2026-12-28 <https://www.securityweek.com/uk-telecommunications-company-vodafone-says-digital-business-hit-by-a-cyberattack/>

---

## 🧭 Threat context

### ARTEX

ARTEX is an AI pentest framework, released as open source in July 2026. Microsoft says state-backed and criminal actors now abuse it, and that it adds no new attack techniques. The FBI dates malicious use to at least August 2026. Reported ways in include stolen credentials, leaked secrets, password spraying and web app flaws. CrowdStrike says finding ARTEX is not enough to attribute an attack. An ARTEX headline does not mean a zero-day. _(as of 2026-12-23)_

- Source: Microsoft defender guidance <https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/>
- Source: FBI FLASH \(PDF\) <https://www.ic3.gov/CSA/2026/261113.pdf>
- Source: CrowdStrike explainer <https://www.crowdstrike.com/en-us/cybersecurity-101/artificial-intelligence/artex/>

---

## 📦 Malicious packages (180 reports in 7 days)

_Packages that GitHub's advisory database lists as malware. There is usually no CVE. A package that isn't listed here is not known to be safe._

**If you installed a listed version: treat that machine as compromised. From a clean machine, rotate every password, key and token it could reach. Updating or removing the package is not enough.**

| Day (UTC) | npm | pip | rubygems | all |
| --- | --- | --- | --- | --- |
| 2026-12-29 | 3 | 0 | 0 | 3 |
| 2026-12-28 | 69 | 3 | 0 | 72 |
| 2026-12-27 | 9 | 12 | 0 | 21 |
| 2026-12-26 | 2 | 1 | 0 | 3 |
| 2026-12-25 | 4 | 12 | 0 | 16 |
| 2026-12-24 | 16 | 12 | 3 | 31 |
| 2026-12-23 | 27 | 7 | 0 | 34 |

- npm `pixel-shell-assets-c5ee22` — \= 1.0.0 · 2026-12-29 · <https://github.com/advisories/GHSA-j246-q6mf-3m2m>
- npm `@vinzzstarid/baileys` — all versions · 2026-12-29 · <https://github.com/advisories/GHSA-vh8q-43cr-rq68>
- npm `mzazibaileys` — all versions · 2026-12-29 · <https://github.com/advisories/GHSA-jxg7-r9gv-v33w>
- npm `awan-baileys` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-8xq7-v57h-45x8>
- pip `ebay-order-management-python-sdk` — \= 0.0.1; = 0.0.2 · 2026-12-28 · <https://github.com/advisories/GHSA-75j8-c65p-5pv2>
- npm `fast-http-proxy` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-c3gg-r7hp-8r7x>
- npm `assets-sync` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-rwvq-23wg-8q8j>
- npm `@whatsva/baileys-interactive-message` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-r6h2-8jqq-6w24>
- npm `waapico_multidevice` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-cjw4-8x6v-rh38>
- npm `whatsvamd` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-4w6r-jfmq-59wv>
- npm `sandbox_mywava` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-gjp4-8c5q-9qcr>
- npm `types_test` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-8qq4-3wq8-fmhc>
- npm `mywava` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-63p2-2c5f-m4f5>
- npm `whatshay` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-hv48-m2p6-67w3>
- npm `waapico` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-76f4-c792-9wg7>
- npm `whatsva` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-g2xg-2h9w-hq98>
- npm `mywa_server` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-r9h4-wjw8-phv5>
- npm `whatsvi` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-fp7j-mr23-vqcm>
- npm `passport-platform` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-62hv-qq32-633r>
- npm `sonic-trading-lab` — all versions · 2026-12-28 · <https://github.com/advisories/GHSA-f6vv-254j-7r22>

_160 more reports are counted but not listed here._  
_Source: GitHub Advisory Database, CC BY 4.0_ <https://github.com/advisories?query=type%3Amalware>

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 54 · Earlier 6 (11%) · Median lead 8d · Max lead 19d · Same day/late 2 · Missed 46
- Edge devices: collecting data since 2026-11-18 — Counted 9 · Earlier 1 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 36 · Earlier 6 (17%) · Same run as KEV 0 · Same day/late 1 · Missed 29 · Not beatable 18
- Edge devices, fairer count: Beatable 5 · Earlier 1 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 2 warm-up, 8 old CVEs

**Last 90 days**  
- All: Counted 54 · Earlier 6 (11%) · Median lead 8d · Max lead 19d · Same day/late 2 · Missed 46
- Edge devices: collecting data since 2026-11-18 — Counted 9 · Earlier 1 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 36 · Earlier 6 (17%) · Same run as KEV 0 · Same day/late 1 · Missed 29 · Not beatable 18
- Edge devices, fairer count: Beatable 5 · Earlier 1 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 28 warm-up, 8 old CVEs

**Biggest leads (90 days)**

- CVE-2026-23871 Meta Platforms +19d ← The Hacker News Security <https://thehackernews.com/2026/11/whatsapp-patches-3-security-flaws.html>
- CVE-2026-58072 Veeam +11d ← The Hacker News Security <https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html>
- CVE-2026-152654 SonicWall +10d ← The Hacker News Security <https://thehackernews.com/2026/12/sonicwall-warns-of-suspected.html>
- CVE-2026-136858 JetBrains +6d ← Bleeping Computer <https://www.bleepingcomputer.com/news/security/critical-jetbrains-teamcity-flaw-exploited-to-hijack-build-agents/>
- CVE-2026-138442 ServiceNow +4d ← The Hacker News Security <https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html>

- EU exploited list, last 30 days: named 0 of 3 KEV additions before CISA, 0 of them not in our own Earlier count
- EU exploited list, last 90 days: named 0 of 3 KEV additions before CISA, 0 of them not in our own Earlier count
- Counted from 2026-12-23, when we first read the list. These are the list's claims, not our wins.

_Fairer count: leaves out CVEs published on or after their KEV date, which no CVE feed could have beaten. The first lines count them._

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

_Exploited-vulnerabilities list: ENISA and the EU CSIRTs network, via CIRCL Vulnerability-Lookup_ <https://vulnerability.circl.lu/kev-catalogs>
