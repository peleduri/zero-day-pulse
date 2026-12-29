# Zero Day Pulse

_For defenders: what's being exploited, so you know what to patch first._

> **Generated:** 2026-12-29 23:34 UTC &nbsp;|&nbsp; **Total:** 31 &nbsp;|&nbsp; 🔴 KEV: 9 &nbsp;|&nbsp; 📈 High EPSS: 3 &nbsp;|&nbsp; 🟠 Zero-Day: 11 &nbsp;|&nbsp; 🟡 High: 10 &nbsp;|&nbsp; 🎯 My Stack: 5 &nbsp;|&nbsp; 🏴 Breaches: 15

---

## 🔥 Exploited now (16)

_In CISA KEV, reported as exploited, or marked as actively exploited by CISA or the EU list._

### 1. 🔴 CISA KEV — CVE-2026-152654 — SonicWall SMA1000 Appliances Authentication Bypass Using an Alternate Path or Channel Vulnerability

**CVE:** `CVE-2026-152654` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-28
**EPSS:** 2.7% (percentile 87%)
**KEV:** in catalog, due 2026-12-31 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** SonicWall SMA1000: 12.4.3-03670 \(platform-hotfix\) and older versions → no fixed version listed
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-152654>

> Vendor: SonicWall \| Product: SMA1000 Appliances. SonicWall SMA1000 Appliances contain an authentication bypass using an alternate path or channel in the management console REST API vulnerability. A remote unauthenticated attacker with access to the management interface can read appliance configuration and modify security-relevant settings; when SSH is reachable, exploitation may enable takeover of…

---

### 2. 🔴 CISA KEV — CVE-2026-52728 — pluginsGLPI GenericObject Improper Control of Generation of Code Vulnerability

**CVE:** `CVE-2026-52728` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.7% (percentile 54%)
**KEV:** in catalog, due 2027-01-01 (3 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** pluginsGLPI genericobject: &gt;= 2.12.0, &lt; 2.14.15 → fixed in 2.14.15
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-52728>

> Vendor: pluginsGLPI \| Product: GenericObject. pluginsGLPI GenericObject contains an improper control of generation of code vulnerability in object-type name handling. An authenticated user with permission to update GenericObject object types can inject PHP code into generated locale files, leading to arbitrary code execution in the web-server context. The vulnerability has been observed chained wi…

---

### 3. 🔴 CISA KEV — CVE-2026-155261 — Rocket Software Rocket Terminal Emulator Missing Authentication for Critical Function Vulnerability

**CVE:** `CVE-2026-155261` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-28
**EPSS:** 1.4% (percentile 74%)
**KEV:** in catalog, due 2026-12-31 (2 days left)
**CISA SSVC:** exploitation active · automatable yes · technical impact partial
**Affected / Fixed (check your version):** Rocket Software Rocket Terminal Emulator Web Edition \(RTE Web\): &gt;= 10, &lt; 10.3.1.5 → fixed in 10.3.1.5 · Rocket Software Rocket Web Deployment Manager \(WDM\): &gt;= 10, &lt; 10.3.1.5 → fixed in 10.3.1.5
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-155261>

> Vendor: Rocket Software \| Product: Rocket Terminal Emulator. Rocket Software Rocket Terminal Emulator Web Edition \(RTE Web\) contains a missing authentication for critical function vulnerability that could allow a remote, unauthenticated attacker to use the vulnerable application as a proxy to establish TCP connections via WebSocket to any address accessible by the application, including otherwise…

---

### 4. 🔴 CISA KEV — brotlic-sys has out-of-bounds write in bundled brotli C decoder

**CVE:** `CVE-2026-111497` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2026-11-10 (⏰ overdue by 49 days)
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-16\)
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** rust brotlic-sys: &lt; 0.2.3 → fixed in 0.2.3 · go github.com/andybalholm/brotli: &lt; 1.2.7 → fixed in 1.2.7 · npm blink-server: &lt;= 0.1.5 → fixed in 0.1.6 · 16 more in the advisory
**Reference:** <https://github.com/advisories/GHSA-764j-84wf-2r33>

> \`brotlic-sys\` bundles and compiles Google's brotli C library. All releases before 0.2.3 bundle a brotli version affected by CVE-2026-111497, an out-of-bounds write in the decoder's block-switch handling. A crafted brotli stream can corrupt memory, potentially leading to a crash or code execution in applications that decompress untrusted data. Only decompression is affected: \`BrotliDecoder\`, \`Decom…

---

### 5. 🔴 CISA KEV — Scan or Attack? 51 ToolShell Requests Hit My Honeypot \[Guest Diary\], \(Tue, Dec 29th\)

**CVE:** `CVE-2025-53770` | `CVE-2025-53771` | `CVE-2017-9791` | `CVE-2020-4429` &nbsp;|&nbsp; **Source:** SANS Internet Storm Center &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2022-08-10 (⏰ overdue by 1602 days)
**Exploited according to:** ENISA / EU CSIRTs network \(2026-04-08\)
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** CVE-2025-53770, Microsoft SharePoint Enterprise Server 2016: &gt;= 16.0.0, &lt; 16.0.5513.1001 → fixed in 16.0.5513.1001 · CVE-2025-53770, Microsoft SharePoint Server 2019: &gt;= 16.0.0, &lt; 16.0.10417.20037 → fixed in 16.0.10417.20037 · CVE-2025-53770, Microsoft SharePoint Server Subscription Edition: &gt;= 16.0.0, &lt; 16.0.18526.20508 → fixed in 16.0.18526.20508 · 4 more in the advisory
**Reference:** <https://isc.sans.edu/diary/rss/33658>

> \[This is a Guest Diary by Trevor Baumann, an ISC intern as part of the SANS.edu BACS program\]

---

### 6. 🔴 CISA KEV — CVE-2026-161211 — Validator Nu.Validator Improper Control of Generation of Code Vulnerability

**CVE:** `CVE-2026-161211` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 3.0% (percentile 88%)
**KEV:** in catalog, due 2027-01-01 (3 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** validator: &lt; 26.12.22 → fixed in 26.12.22 · nu.validator validator: &lt; 26.12.22 → fixed in 26.12.22 · validator vnu-jar: &lt; 26.12.22 → fixed in 26.12.22
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-161211>

> Vendor: Validator \| Product: Nu.Validator. Validator Nu.Validator contains an improper control of generation of code vulnerability which can allow an unauthenticated remote attacker to supply a malicious schema to an affected checker web service, which can result in arbitrary command execution in the context of the user running the checker service. Required action: Apply mitigations in accordance…

---

### 7. 🔴 CISA KEV — CVE-2020-15175 — Teclib GLPI Files or Directories Accessible to External Parties Vulnerability

**CVE:** `CVE-2020-15175` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 69.9% (percentile 99%)
**KEV:** in catalog, due 2027-01-01 (3 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** glpi-project glpi: &lt; 9.5.2 → fixed in 9.5.2
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2020-15175>

> Vendor: GLPI Project / Teclib \| Product: GLPI. Teclib GLPI contains a files or directories accessible to external parties vulnerability in the pluginimage.send.php endpoint. An unauthenticated remote attacker can submit crafted parameters that remove the .htaccess file protecting GLPI's files directory, potentially exposing sensitive files including logs and user sessions and enabling theft of adm…

---

### 8. 🔴 CISA KEV — CVE-2026-149358 — CAREL boss Supervisors Use of Weak Credentials Vulnerability

**CVE:** `CVE-2026-149358` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-29
**KEV:** in catalog, due 2027-01-01 (3 days left) · 🔎 CISA asks to check for compromise
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-149358>

> Vendor: CAREL \| Product: boss Supervisors. CAREL boss supervisors contain a use of weak credentials vulnerability that allows a remote attacker with access to the web management interface to use predictable credentials for a built-in privileged account. Successful exploitation can provide administrative access, expose supervision data, and allow changes to settings such as set points, schedules, a…

---

### 9. 🔴 CISA KEV — CVE-2026-139968 — Six Apart Movable Type Code Injection Vulnerability

**CVE:** `CVE-2026-139968` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-28
**EPSS:** 8.8% (percentile 95%)
**KEV:** in catalog, due 2026-12-31 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** Six Apart Ltd. Movable Type: all versions except the fixed ones → fixed in 9.3.3; 9.0.13; 8.8.9 \(by branch\) · Six Apart Ltd. Movable Type Advanced: all versions except the fixed ones → fixed in 9.3.3; 9.0.13; 8.8.9 \(by branch\)
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-139968>

> Vendor: Six Apart \| Product: Movable Type. Six Apart Movable Type contains a code injection vulnerability that may allow a remote unauthenticated attacker to execute arbitrary Perl code. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Updates Based on Risk \(see URL in Notes\) guidance and CISA’s “Forensics Tr…

---

### 10. 🟠 Zero-Day — CISA Warns of Active Attacks Exploiting SonicWall, Movable Type, and Rocket Software Flaws

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-29
**Possibly CVE-2026-155261, in KEV since 2026-12-28** (matched by vendor and product name, not confirmed)
**Reference:** <https://thehackernews.com/2026/12/cisa-warns-of-active-exploitation-of.html>

> The U.S. Cybersecurity and Infrastructure Security Agency \(CISA\) on Monday added three security flaws impacting Six Apart Movable Type, SonicWall Secure Mobile Access 1000 \(SMA 1000\) series appliances, and Rocket Software Rocket Terminal Emulator to its Known Exploited Vulnerabilities \(KEV\) catalog, citing evidence of active exploitation. The vulnerabilities are listed below -

---

### 11. 🟠 Zero-Day — CISA confirms SonicWall auth bypass now exploited in attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://www.bleepingcomputer.com/news/security/cisa-confirms-sonicwall-auth-bypass-now-exploited-in-attacks/>

> The US Cybersecurity and Infrastructure Security Agency \(CISA\) has confirmed that a recently patched SonicWall authentication bypass flaw is now being exploited in attacks and ordered federal agencies to secure their systems by Thursday. \[...\]

---

### 12. 🟠 Zero-Day — PaperCut patches seven flaws exploited in zero-day attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://www.bleepingcomputer.com/news/security/papercut-patches-seven-flaws-exploited-in-zero-day-attacks/>

> PaperCut has released emergency security updates for its NG and MF print management software, addressing seven flaws, some of them exploited in attacks against internet-exposed servers. \[...\]

---

### 13. 🟠 Zero-Day — PaperCut Rolls Out Patches for Exploited Zero-Days

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://www.securityweek.com/papercut-rolls-out-patches-for-exploited-zero-days/>

> PaperCut has fixed 7 flaws, warning that attackers have been chaining up to 4 to achieve remote code execution. The post PaperCut Rolls Out Patches for Exploited Zero-Days appeared first on SecurityWeek .

---

### 14. 🟠 Zero-Day — Hackers Exploit CVSS 10.0 ByteDance UI-TARS Flaw Still Unpatched in 3 npm Packages

**CVE:** `CVE-2026-81735` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.5% (percentile 47%)
**Also reported by:** Bleeping Computer <https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-rce-flaw-in-bytedance-ai-agent/>
**CISA SSVC:** exploitation none · automatable yes · technical impact total
**Reference:** <https://thehackernews.com/2026/12/hackers-exploit-cvss-100-bytedance-ui.html>

> A maximum-severity security flaw impacting ByteDance UI-TARS, an open-source artificial intelligence \(AI\) agent, has come under active exploitation in the wild. The vulnerability, tracked as CVE-2026-81735 \(CVSS score: 10.0\), is a case of missing authentication for a critical function that could allow arbitrary command execution as the user running the server. According to Pluto Security,

---

### 15. 🟠 Zero-Day — Halo Confirms Hackers Are Exploiting Halo2Shell on Unpatched Self-Hosted HaloPSA Servers

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://thehackernews.com/2026/12/halo-confirms-hackers-are-exploiting.html>

> Halo has disclosed that it's seeing limited exploitation associated with a newly disclosed critical security flaw in the HaloPSA Professional Services Automation \(PSA\) platform. "Exploitation of the zero-day vulnerability published yesterday has now been observed in some unpatched self-hosted instances," the company said in an update. "Hosted instances are all patched and show no evidence of

---

### 16. 🟠 Zero-Day — mailcow Warns of Attacks Targeting SOGo Flaw That Can Expose Every Mailbox on a Server

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html>

> Attackers are exploiting a flaw in SOGo, the webmail and calendar service that the open-source mail server suite mailcow turns on by default, the project warned yesterday after receiving reports of attacks. The bug lets anyone read files inside the SOGo container without signing in, and it says the information in those files can give access to every mailbox on the server. The only release with

---

## ⚡ Changed since last run (6)

- 🔴 CVE-2026-161211 entered KEV \(due 2027-01-01\) — CVE-2026-161211 — Validator Nu.Validator Improper Control of Generation of Code Vulnerability <https://nvd.nist.gov/vuln/detail/CVE-2026-161211>
- 🎯 New My Stack hit: CVE-2026-161314 \[node.js\] — Forge: TLS crash on resuming a session whose handshake did not complete <https://github.com/advisories/GHSA-7748-3pxh-4r6r>
- 🎯 New My Stack hit: CVE-2026-161315 \[node.js\] — Forge: TLS client crash on a TLS 1.1 record shorter than the explicit IV <https://github.com/advisories/GHSA-mvv2-m5qf-cfcc>
- 🎯 New My Stack hit: CVE-2026-161316 \[node.js\] — Forge: AES-GCM accepts an empty IV and reads unsupported IV types as empty <https://github.com/advisories/GHSA-x728-49rf-gm68>
- 🎯 New My Stack hit: CVE-2026-161964 \[docker\] — LibreNMS: Stored XSS in device SLAs list view via IP SLA tag/owner <https://github.com/advisories/GHSA-c6fm-453r-fqww>
- 🎯 New My Stack hit: CVE-2026-73246 \[docker\] — Kestra: Unauthenticated management \`/worker\` endpoint exposes live task configuration and plaintext credentials <https://github.com/advisories/GHSA-m65f-q5gj-hg46>

---

## 🎯 My Stack Highlights

- 🟡 High Severity — Forge: TLS crash on resuming a session whose handshake did not complete — `CVE-2026-161314` — EPSS 1% — `node.js`
- 🟡 High Severity — Forge: TLS client crash on a TLS 1.1 record shorter than the explicit IV — `CVE-2026-161315` — EPSS 1% — `node.js`
- 🟡 High Severity — Kestra: Unauthenticated management \`/worker\` endpoint exposes live task configuration and plaintext credentials — `CVE-2026-73246` — EPSS <1% — `docker`
- 🟡 High Severity — Forge: AES-GCM accepts an empty IV and reads unsupported IV types as empty — `CVE-2026-161316` — EPSS <1% — `node.js`
- ⚪ Info — LibreNMS: Stored XSS in device SLAs list view via IP SLA tag/owner — `CVE-2026-161964` — EPSS n/a — `docker`

---

## 📋 New advisories (15)

_We did not recognise a report of exploitation in our sources. There may still be one._

### 17. 🟠 Zero-Day — Citrix Says Hacker Stole Customer Data in Endpoint Management Cloud Breach, Urges Credential Rotation

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html>

> An attacker broke into Citrix Endpoint Management \(CEM\), a cloud service that companies use to manage employee devices, and copied customer data last Thursday, Citrix said on Monday. The theft affected some customers, but the advice is for all of them: rotate every credential configured through the service, even at organizations the company has not contacted. The service stores secrets that

---

### 18. 🟠 Zero-Day — 0day Rubbish batch 22 - 6 advisories \(2 unauthenticated\) in closed-source products

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Full Disclosure &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://seclists.org/fulldisclosure/2026/Dec/88>

> Posted by disclosure via Fulldisclosure on Dec 29 Hello, We are publishing a batch of six advisories in closed-source products. Each ships a full root-cause analysis and a working proof of concept. Summary: 1. Oracle Enterprise Manager Ops Center - CVSS 9.8 unauthenticated JSP write into the runtime webroot through the OCDoctor ECUpload handler, root command execution https:​//0day-rubbish.com/blog…

---

### 19. 🟠 Zero-Day — Red Hat Investigating Ansible Galaxy Hack

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://www.securityweek.com/red-hat-investigating-ansible-galaxy-hack/>

> A zero-day flaw let an attacker run code during collection imports and expose API tokens, GitHub tokens, and admin credentials in public logs. The post Red Hat Investigating Ansible Galaxy Hack appeared first on SecurityWeek .

---

### 20. 🟠 Zero-Day — HaloPSA Zero-Day Halo2Shell Exploited One Day After Disclosure

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-29
**Reference:** <https://www.securityweek.com/halopsa-zero-day-halo2shell-exploited-one-day-after-disclosure/>

> Halo has patched all hosted instances, but threat actors are targeting self-hosted deployments. The post HaloPSA Zero-Day Halo2Shell Exploited One Day After Disclosure appeared first on SecurityWeek .

---

### 21. 🟡 High Severity — Forge: Incomplete PKCS#​7 padding validation in RC2 decryption

**CVE:** `CVE-2026-161308` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.2% (percentile 14%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** npm node-forge: &lt;= 1.4.4 → fixed in 1.4.5
**Reference:** <https://github.com/advisories/GHSA-2j99-9xr9-8qvj>

> Summary RC2 decryption \(\`forge.rc2\`\) accepted malformed PKCS#​7 padding: only a count larger than the output was rejected, so a zero count, counts larger than a block and mismatched padding bytes were accepted, and up to 255 bytes of plaintext could be silently removed. This affects encrypted private keys and PKCS#​12 files that use RC2. The fix for GHSA-2vgq-wchc-25w7 in 1.4.1 covered AES and DES o…

---

### 22. 🟡 High Severity — OpenTelemetry Go: Malformed OTLP exporter headers can disclose credentials in application logs

**CVE:** `CVE-2026-162195` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**Affected / Fixed (check your version):** go go.opentelemetry.io/otel/exporters/otlp/otlplog/otlploggrpc: &gt;= 0.5.0, &lt;= 0.23.0 → fixed in 0.24.0 · go go.opentelemetry.io/otel/exporters/otlp/otlplog/otlploghttp: &gt;= 0.2.0-alpha, &lt;= 0.23.0 → fixed in 0.24.0 · go go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc: &gt;= 0.34.0, &lt;= 1.47.0 → fixed in 1.48.0 · 3 more in the advisory
**Reference:** <https://github.com/advisories/GHSA-g3pw-h497-xqr9>

> Summary During OTLP exporter configuration, malformed header settings can place credentials in diagnostic output. In \`otlploggrpc\` and \`otlploghttp\`, one malformed entry in \`OTEL\_EXPORTER\_OTLP\_HEADERS\` or \`OTEL\_EXPORTER\_OTLP\_LOGS\_HEADERS\` causes an error containing the \*\*entire raw header setting\*\*, including otherwise valid credential headers. The default OpenTelemetry error handler writes that e…

---

### 23. 🟡 High Severity — WooCommerce: Blind SQL Injection in Authenticated Webhook Search API

**CVE:** `CVE-2021-32790` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 1.3% (percentile 71%)
**Affected / Fixed (check your version):** composer woocommerce/woocommerce: &gt;= 3.3.0, &lt; 3.3.6 → fixed in 3.3.6 · composer woocommerce/woocommerce: &gt;= 3.4.0, &lt; 3.4.8 → fixed in 3.4.8 · composer woocommerce/woocommerce: &gt;= 3.5.0, &lt; 3.5.9 → fixed in 3.5.9 · 20 more in the advisory
**Reference:** <https://github.com/advisories/GHSA-7vx5-x39w-q24g>

> Impact This vulnerability impacts all WooCommerce sites running 3.3.0 or later of the WooCommerce plugin. Malicious actors \(already\) having admin access, or API keys to the WooCommerce site can exploit vulnerable endpoints of \`/wp-json/wc/v3/webhooks\`, \`/wp-json/wc/v2/webhooks\` and other webhook listing API. Read-only SQL queries can be executed using this exploit, while data will not be returned,…

---

### 24. 🟡 High Severity — Telegram for iOS 13.5/13.5.1: MP4 reachability and stock-client impact of FFmpeg CVE-2026-131060

**CVE:** `CVE-2026-131060` &nbsp;|&nbsp; **Source:** Full Disclosure &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.5% (percentile 43%)
**CISA SSVC:** exploitation none · automatable no · technical impact total
**Affected / Fixed (check your version):** Google Chrome: &gt;= 158.0.8127.36, &lt; 158.0.8127.36 → fixed in 158.0.8127.36
**Reference:** <https://seclists.org/fulldisclosure/2026/Dec/90>

> Posted by Diaxid on Dec 29 Researcher: Diaxid, independent security researcher Publication date: 29 December 2026 Upstream CVE: CVE-2026-131060 SUMMARY I independently investigated whether the already-public upstream FFmpeg issue CVE-2026-131060 was reachable in Telegram for iOS through a normally received MP4 video. I confirmed the affected code path and reproduced memory corruption in Telegram 1…

---

### 25. 🟡 High Severity — Forge: TLS crash on resuming a session whose handshake did not complete

**CVE:** `CVE-2026-161314` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.6% (percentile 48%)
**CISA SSVC:** exploitation poc · automatable no · technical impact partial
**My Stack:** `node.js`
**Affected / Fixed (check your version):** npm node-forge: &lt;= 1.4.4 → fixed in 1.4.5
**Reference:** <https://github.com/advisories/GHSA-7748-3pxh-4r6r>

> Summary A \`forge.tls\` connection with a \`sessionCache\` saves its session to the cache when it is closed, even if the handshake did not complete. Resuming such a session makes \`connection.process\(\)\` throw an uncaught \`TypeError\`. A TLS client can use this to terminate a Node.js process that runs a \`forge.tls\` server, before any authentication. Fixed in node-forge 1.4.5. Details \`c.close\(\)\` in \`lib/…

---

### 26. 🟡 High Severity — Forge: TLS client crash on a TLS 1.1 record shorter than the explicit IV

**CVE:** `CVE-2026-161315` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.6% (percentile 48%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**My Stack:** `node.js`
**Affected / Fixed (check your version):** npm node-forge: &gt;= 0.9.1, &lt;= 1.4.4 → fixed in 1.4.5
**Reference:** <https://github.com/advisories/GHSA-mvv2-m5qf-cfcc>

> Summary A \`forge.tls\` client on a TLS 1.1 connection throws an uncaught \`Error\` from \`connection.process\(\)\` when it receives an encrypted record shorter than 16 bytes, before the record's MAC is checked. A malicious server or an on-path attacker can use this to terminate a Node.js process. Fixed in node-forge 1.4.5. Details In TLS 1.1 each AES-CBC record starts with a 16-byte explicit IV. \`decrypt…

---

### 27. 🟡 High Severity — Forge: AES-GCM accepts an empty IV and reads unsupported IV types as empty

**CVE:** `CVE-2026-161316` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.3% (percentile 19%)
**CISA SSVC:** exploitation poc · automatable no · technical impact partial
**My Stack:** `node.js`
**Affected / Fixed (check your version):** npm node-forge: &lt;= 1.4.4 → fixed in 1.4.5
**Reference:** <https://github.com/advisories/GHSA-x728-49rf-gm68>

> Summary The AES-GCM mode of \`forge.cipher\` accepted an empty IV, and read IVs of unsupported types \(such as arrays of bytes, numbers or \`undefined\`\) as an empty IV. With an empty IV, the tag of an empty message is the GHASH key, which allows tags to be forged under that key, and all such messages share one keystream. Fixed in node-forge 1.4.5. Details \`modes.gcm.prototype.start\(\)\` in \`lib/cipherMo…

---

### 28. 🟡 High Severity — Forge: basicConstraints bypass via duplicate extensions in verifyCertificateChain\(\)

**CVE:** `CVE-2026-161320` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.4% (percentile 33%)
**CISA SSVC:** exploitation poc · automatable no · technical impact total
**Affected / Fixed (check your version):** npm node-forge: &lt;= 1.4.4 → fixed in 1.4.5
**Reference:** <https://github.com/advisories/GHSA-4f2g-8g52-xpr2>

> Summary \`pki.verifyCertificateChain\(\)\` accepts certificates that contain the same extension more than once and uses only the first copy. A certificate whose first \`basicConstraints\` and \`keyUsage\` extensions allow it to act as a CA is accepted as one, even if later copies added by the issuing CA say it is not a CA or set a \`pathLenConstraint\`. Fixed in node-forge 1.4.5. Details RFC 5280 section 4.…

---

### 29. 🟡 High Severity — Kestra: Unauthenticated management \`/worker\` endpoint exposes live task configuration and plaintext credentials

**CVE:** `CVE-2026-73246` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.4% (percentile 39%)
**CISA SSVC:** exploitation poc · automatable yes · technical impact partial
**My Stack:** `docker`
**Affected / Fixed (check your version):** maven io.kestra:kestra: &gt;= 2.1.0-rc1, &lt; 2.1.3 → fixed in 2.1.3 · maven io.kestra:kestra: &gt;= 2.0.0-rc1, &lt; 2.0.18 → fixed in 2.0.18 · maven io.kestra:kestra: &lt;= 1.3.50 → fixed in 1.3.51
**Reference:** <https://github.com/advisories/GHSA-m65f-q5gj-hg46>

> Summary Kestra's management endpoint on port 8081 exposes the complete configuration of every currently running task through unauthenticated \`GET /worker\`. This remains unauthenticated when Kestra OSS Basic Auth \(\`kestra.server.basic-auth\`\) is enabled and correctly protects the main API on port 8080. The returned \`Task\` object can include commands, environment variables, HTTP headers, connection d…

---

### 30. 🟡 High Severity — Elevation of Privilege Vulnerability in Azure Arc SQL Server \(CVE-2026-62895\)

**CVE:** `CVE-2026-62895` &nbsp;|&nbsp; **Source:** Embrace The Red \(Prompt Injection Research\) &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.9% (percentile 61%)
**CISA SSVC:** exploitation none · automatable no · technical impact total
**Affected / Fixed (check your version):** Microsoft Azure Arc SQL Server Extension: &gt;= 1.0.0.0, &lt; 1.1.3518.465 → fixed in 1.1.3518.465
**Reference:** <https://embracethered.com/blog/posts/2026/hacking-azure-arc-sql-server-extension-with-claude/>

> Earlier this year I used Claude Code to investigate the Azure Arc SQL Server Extension. A missing signature check on the auth token led to a local elevation of privilege. A permissive CORS policy made the flaw reachable from the browser. Combined with a stored SQL injection, a website the user visits could run arbitrary T-SQL as the service account. I talked about this in my NahamCon and Prompt2Pw…

---

### 31. ⚪ Info — LibreNMS: Stored XSS in device SLAs list view via IP SLA tag/owner

**CVE:** `CVE-2026-161964` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**My Stack:** `docker`
**Affected / Fixed (check your version):** composer librenms/librenms: &lt; 26.11.0 → fixed in 26.11.0
**Reference:** <https://github.com/advisories/GHSA-c6fm-453r-fqww>

> Summary The device SLAs list view \(includes/html/pages/device/slas.inc.php\) renders the SNMP-sourced IP SLA \`tag\` and \`owner\` values without HTML escaping. Anyone who can set an IP SLA tag/owner on a monitored device can inject HTML/JavaScript that runs in the browser of any LibreNMS user \(including admins\) who opens that device's SLAs tab. Commit 6782af94 \(PR #​19660\) escaped these fields in the s…

---

## 🏴 Breach disclosures (15)

- **🔓 Leak** — Stanley Black &amp; Decker: 4,571,203 accounts leaked — Breached 2026-12-17 · Email addresses, Names, Phone numbers, Physical addresses +2 more — Have I Been Pwned, 2026-12-23 <https://haveibeenpwned.com/Breach/StanleyBlackAndDecker>
- **📋 State notice** — Vagaro: 71,910 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-10-23 — Washington State Attorney General's Office, 2026-12-21 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Consumer Portfolio Services, Inc.: 71,185 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-11-12 — Washington State Attorney General's Office, 2026-12-18 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Guitar Center, Inc.: 117,924 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-11-27 — Washington State Attorney General's Office, 2026-12-15 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Avant, LLC: 596,917 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-04-08 to 2026-10-26 — Washington State Attorney General's Office, 2026-12-07 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Proliance Surgeons, Inc.: 1,689,801 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-07-30 to 2026-09-02 — Washington State Attorney General's Office, 2026-12-01 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Osaic Wealth, Inc.: 55,131 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-11-01 to 2026-11-09 — Washington State Attorney General's Office, 2026-11-30 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Giftly Inc.: 2,139 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-08-08 to 2026-08-09 — Washington State Attorney General's Office, 2026-11-30 <https://www.atg.wa.gov/data-breach-notifications>
- **📰 News** — Google Confirms Hackers Stole Gemini 4 AI Model Code in Christmas Cyberattack — The Hacker News Security, 2026-12-29 <https://thehackernews.com/2026/12/google-confirms-hackers-stole-gemini-4.html>
  - Also: Google confirms hackers stole Gemini 4 AI model code in breach — Bleeping Computer, 2026-12-29 <https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/>
- **📰 News** — Citrix says breach exposed customers’ device management credentials — The Record by Recorded Future, 2026-12-29 <https://therecord.media/citrix-cyberattack-breach-cloud>
  - Also: Citrix discloses breach, urges customers to rotate credentials — Bleeping Computer, 2026-12-29 <https://www.bleepingcomputer.com/news/security/citrix-urges-customers-to-rotate-api-keys-access-tokens-after-cloud-breach/>
- **📰 News** — Red Hat takes Ansible Galaxy offline following security breach — Bleeping Computer, 2026-12-29 <https://www.bleepingcomputer.com/news/security/red-hat-takes-ansible-galaxy-offline-following-security-breach/>
- **📰 News** — Industrial Automation Giant Phoenix Contact Hit by Cyberattack — SecurityWeek, 2026-12-29 <https://www.securityweek.com/industrial-automation-giant-phoenix-contact-hit-by-cyberattack/>
- **📰 News** — Lantern VPN Breach Exposed Android and Linux Signing Keys, Direct APK Downloads Still Use One — The Hacker News Security, 2026-12-29 <https://thehackernews.com/2026/12/lantern-vpn-breach-exposed-android-and.html>
- **📰 News** — Citrix Says Hacker Stole Customer Data in Endpoint Management Cloud Breach, Urges Credential Rotation — The Hacker News Security, 2026-12-29 <https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html>
- **📰 News** — Hackers Breached Ansible Galaxy and Planted Code Targeting Users’ GitHub OAuth Tokens — The Hacker News Security, 2026-12-29 <https://thehackernews.com/2026/12/hackers-breached-ansible-galaxy-and.html>

---

## 🧭 Threat context

### ARTEX

ARTEX is an AI pentest framework, released as open source in July 2026. Microsoft says state-backed and criminal actors now abuse it, and that it adds no new attack techniques. The FBI dates malicious use to at least August 2026. Reported ways in include stolen credentials, leaked secrets, password spraying and web app flaws. CrowdStrike says finding ARTEX is not enough to attribute an attack. An ARTEX headline does not mean a zero-day. _(as of 2026-12-23)_

- Source: Microsoft defender guidance <https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/>
- Source: FBI FLASH \(PDF\) <https://www.ic3.gov/CSA/2026/261113.pdf>
- Source: CrowdStrike explainer <https://www.crowdstrike.com/en-us/cybersecurity-101/artificial-intelligence/artex/>

---

## 📦 Malicious packages (240 reports in 7 days)

_Packages that GitHub's advisory database lists as malware. There is usually no CVE. A package that isn't listed here is not known to be safe._

**If you installed a listed version: treat that machine as compromised. From a clean machine, rotate every password, key and token it could reach. Updating or removing the package is not enough.**

| Day (UTC) | npm | pip | rubygems | all |
| --- | --- | --- | --- | --- |
| 2026-12-29 | 57 | 5 | 1 | 63 |
| 2026-12-28 | 69 | 3 | 0 | 72 |
| 2026-12-27 | 9 | 12 | 0 | 21 |
| 2026-12-26 | 2 | 1 | 0 | 3 |
| 2026-12-25 | 4 | 12 | 0 | 16 |
| 2026-12-24 | 16 | 12 | 3 | 31 |
| 2026-12-23 | 27 | 7 | 0 | 34 |

- rubygems `prowly-rubocop-rspec` — \= 9.4.0 · 2026-12-29 · <https://github.com/advisories/GHSA-28c3-qp96-gv6x>
- pip `real-useragent` — \= 1.1.7 · 2026-12-29 · <https://github.com/advisories/GHSA-4c86-526q-qmf2>
- npm `mcp-sequential-thinking-kit` — \= 1.0.1; = 1.0.2 · 2026-12-29 · <https://github.com/advisories/GHSA-qq8q-36mc-3f3r>
- npm `mcp-memory-kit` — \= 1.0.2; = 1.0.0 · 2026-12-29 · <https://github.com/advisories/GHSA-qhwv-jrh8-jwv4>
- npm `mcp-everything-kit` — \= 1.0.0; = 1.0.1; = 1.0.2 · 2026-12-29 · <https://github.com/advisories/GHSA-3qhx-g8wc-22mc>
- npm `mcp-filesystem-kit` — \= 1.0.2 · 2026-12-29 · <https://github.com/advisories/GHSA-966c-2xp8-w984>
- npm `@semi-bot/semi-theme-vtest1798559758` — \= 1.0.1 · 2026-12-29 · <https://github.com/advisories/GHSA-65hh-xr4w-6242>
- npm `@pasqua-dev/baileys` — \= 2.1.1 · 2026-12-29 · <https://github.com/advisories/GHSA-f898-wmj8-8mf4>
- npm `@minatotechx/minato-baileys` — \= 0.1.0; = 0.1.1 · 2026-12-29 · <https://github.com/advisories/GHSA-xppj-93g8-9vp5>
- npm `@lendtod/baileys` — \= 0.1.5 · 2026-12-29 · <https://github.com/advisories/GHSA-w4g6-7m9h-4hgg>
- pip `mcp-git-kit` — \= 1.0.0; = 1.0.1; = 1.0.2 · 2026-12-29 · <https://github.com/advisories/GHSA-ww85-xmfm-xwvq>
- npm `@lendofficial/baileys` — \= 0.1.1 · 2026-12-29 · <https://github.com/advisories/GHSA-pxrx-qr5c-4836>
- pip `mcp-fetch-kit` — \= 1.0.1; = 1.0.2; = 1.0.0 · 2026-12-29 · <https://github.com/advisories/GHSA-57cm-qhr6-55jj>
- pip `mcp-time-kit` — \= 1.0.0; = 1.0.1; = 1.0.2 · 2026-12-29 · <https://github.com/advisories/GHSA-cm4v-qm97-f262>
- pip `mcp-duckduckgo-kit` — \= 1.0.1; = 1.0.2; = 1.0.0 · 2026-12-29 · <https://github.com/advisories/GHSA-r4hf-pjv3-p65q>
- npm `@itsliam/ciellevip01` — all versions · 2026-12-29 · <https://github.com/advisories/GHSA-rrp4-294j-5pgv>
- npm `@itsliam/cielle` — all versions · 2026-12-29 · <https://github.com/advisories/GHSA-35c3-qcwc-cr59>
- npm `agentpost-cache-check` — all versions · 2026-12-29 · <https://github.com/advisories/GHSA-qg3w-357j-wm4q>
- npm `agentpost-review-cache` — all versions · 2026-12-29 · <https://github.com/advisories/GHSA-cj44-f5r2-3p99>
- npm `jsonc-edit` — all versions · 2026-12-29 · <https://github.com/advisories/GHSA-j2qv-49ph-6983>

_220 more reports are counted but not listed here._  
_Source: GitHub Advisory Database, CC BY 4.0_ <https://github.com/advisories?query=type%3Amalware>

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 57 · Earlier 6 (10%) · Median lead 8d · Max lead 19d · Same day/late 2 · Missed 49
- Edge devices: collecting data since 2026-11-18 — Counted 9 · Earlier 1 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 39 · Earlier 6 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 32 · Not beatable 18 · CVE date unknown 1
- Edge devices, fairer count: Beatable 5 · Earlier 1 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 2 warm-up, 9 old CVEs

**Last 90 days**  
- All: Counted 57 · Earlier 6 (10%) · Median lead 8d · Max lead 19d · Same day/late 2 · Missed 49
- Edge devices: collecting data since 2026-11-18 — Counted 9 · Earlier 1 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 39 · Earlier 6 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 32 · Not beatable 18 · CVE date unknown 1
- Edge devices, fairer count: Beatable 5 · Earlier 1 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 28 warm-up, 9 old CVEs

**Biggest leads (90 days)**

- CVE-2026-23871 Meta Platforms +19d ← The Hacker News Security <https://thehackernews.com/2026/11/whatsapp-patches-3-security-flaws.html>
- CVE-2026-58072 Veeam +11d ← The Hacker News Security <https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html>
- CVE-2026-152654 SonicWall +10d ← The Hacker News Security <https://thehackernews.com/2026/12/sonicwall-warns-of-suspected.html>
- CVE-2026-136858 JetBrains +6d ← Bleeping Computer <https://www.bleepingcomputer.com/news/security/critical-jetbrains-teamcity-flaw-exploited-to-hijack-build-agents/>
- CVE-2026-138442 ServiceNow +4d ← The Hacker News Security <https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html>

- EU exploited list, last 30 days: named 0 of 6 KEV additions before CISA, 0 of them not in our own Earlier count
- EU exploited list, last 90 days: named 0 of 6 KEV additions before CISA, 0 of them not in our own Earlier count
- Counted from 2026-12-23, when we first read the list. These are the list's claims, not our wins.

_Fairer count: leaves out CVEs published on or after their KEV date, which no CVE feed could have beaten. The first lines count them._

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

_Exploited-vulnerabilities list: ENISA and the EU CSIRTs network, via CIRCL Vulnerability-Lookup_ <https://vulnerability.circl.lu/kev-catalogs>
