# Zero Day Pulse

> **Generated:** 2026-12-08 05:51 UTC &nbsp;|&nbsp; **Total:** 19 &nbsp;|&nbsp; 🔴 KEV: 2 &nbsp;|&nbsp; 📈 High EPSS: 1 &nbsp;|&nbsp; 🟠 Zero-Day: 7 &nbsp;|&nbsp; 🟡 High: 10 &nbsp;|&nbsp; 🎯 My Stack: 5 &nbsp;|&nbsp; ✨ Enriched: 0

---

## 🏁 Beat KEV

**Last 30 days**  
- All: collecting data since 2026-11-18 — Counted 5 · Earlier 0 · Same day/late 1 · Missed 4
- Edge devices: collecting data since 2026-11-18 — Counted 0 · Earlier 0 · Same day/late 0 · Missed 0
- Excluded: 28 warm-up, 0 old CVEs

**Last 90 days**  
- All: collecting data since 2026-11-18 — Counted 5 · Earlier 0 · Same day/late 1 · Missed 4
- Edge devices: collecting data since 2026-11-18 — Counted 0 · Earlier 0 · Same day/late 0 · Missed 0
- Excluded: 28 warm-up, 0 old CVEs

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

## ⚡ Changed since last run (3)

- 🔴 CVE-2026-145693 entered KEV (due 2026-12-10) — New Microsoft Exchange Zero-Day CVE-2026-145693 Under Active Attack with No Patch Available <https://thehackernews.com/2026/12/new-microsoft-exchange-zero-day-cve.html>
- 🎯 New My Stack hit: CVE-2026-62970 [python] — Nextcloud MCP Server: Unauthenticated cross-user scope tampering &amp; disclosure on the user-management API (`/users/{id}/scopes` &amp; `/access`) <https://github.com/advisories/GHSA-x88r-fhx7-52h6>
- 🎯 New My Stack hit: CVE-2026-77284 [python, windows] — Morgan: Path traversal via attacker-controlled filenames and URLs from a package index <https://github.com/advisories/GHSA-c57w-9q2x-54pc>

---

## 🎯 My Stack Highlights

- 🔴 CISA KEV — New Microsoft Exchange Zero-Day CVE-2026-145693 Under Active Attack with No Patch Available — `CVE-2026-145693` — EPSS n/a — `outlook`, `exchange server`, `microsoft exchange`
- 🟡 High Severity — Don&#x27;t wait for the patch: how to find your risk before vendor coverage arrives — `CVE-2026-114938`, `CVE-2026-123007` — EPSS 73% — `linux`
- 🟠 Zero-Day — Microsoft warns of Exchange Server zero-day exploited in attacks — _No CVE_ — EPSS n/a — `outlook`, `exchange server`
- 🟡 High Severity — Morgan: Path traversal via attacker-controlled filenames and URLs from a package index — `CVE-2026-77284` — EPSS n/a — `python`, `windows`
- 🟡 High Severity — Nextcloud MCP Server: Unauthenticated cross-user scope tampering &amp; disclosure on the user-management API (`/users/{id}/scopes` &amp; `/access`) — `CVE-2026-62970` — EPSS n/a — `python`

---

## 1. 🔴 CISA KEV — CISA warns of Microsoft Azure vulnerability exploited in attacks

**CVE:** `CVE-2026-139934` &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-07
**EPSS:** 2.8% (percentile 87%)
**KEV:** in catalog, due 2026-12-07
**Reference:** <https://www.bleepingcomputer.com/news/security/cisa-warns-of-microsoft-azure-vulnerability-exploited-in-attacks/>

> The US Cybersecurity and Infrastructure Security Agency (CISA) ordered government agencies to mitigate a Microsoft Azure API Management (APIM) flaw (tracked as CVE-2026-139934) that has been exploited to steal API credentials. [...]

---

## 2. 🔴 CISA KEV — New Microsoft Exchange Zero-Day CVE-2026-145693 Under Active Attack with No Patch Available

**CVE:** `CVE-2026-145693` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-07
**KEV:** in catalog, due 2026-12-10
**My Stack:** `outlook`, `exchange server`, `microsoft exchange`
**Reference:** <https://thehackernews.com/2026/12/new-microsoft-exchange-zero-day-cve.html>

> Attackers are exploiting a previously unknown vulnerability in Outlook Web Access, the webmail interface of on-premises Microsoft Exchange Server, Microsoft said on Sunday.

A specially crafted email can run malicious JavaScript in the reader&#x27;s webmail session when it is opened and certain other interaction conditions are met.

The flaw, tracked as CVE-2026-145693 (CVSS score: 9.3), affects

---

## 3. 🟠 Zero-Day — Versity Gateway: CopyObject/UploadPartCopy object-key path traversal

**CVE:** `CVE-2026-64853` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://github.com/advisories/GHSA-4j3m-92w4-89g3>

> ## Summary

versitygw validates the `X-Amz-Copy-Source` header with one parser (`utils.ValidateCopySource`) but the POSIX/ScoutFS storage backend re-parses the very same header with a *different* parser (`backend.ParseCopySource`) before joining it onto the on-disk path. The two parsers disagree about where the object key ends versus where the `?versionId=` query suffix begins: the validator URL-d…

---

## 4. 🟠 Zero-Day — unzipper: Zip Slip Arbitrary File Write via Sibling-Prefix Path Validation Bypass

**CVE:** `CVE-2026-59972` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://github.com/advisories/GHSA-2756-j7rr-9464>

> A path traversal vulnerability exists in `unzipper` (latest version 0.12.3) that allows ZIP archive entries to be written outside the intended extraction directory.

Although CVE-2018-1002203 addressed classic `../../` traversal attacks, the current protection relies on a string-prefix check that does not enforce directory boundaries. An attacker can craft archive entries that escape into sibling …

---

## 5. 🟠 Zero-Day — ⚡ Recap: Exchange 0-Day, iPhone Exploit Kits, AI-Powered Attacks, Fake MCP Servers and More

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://thehackernews.com/2026/12/weekly-recap-exchange-0-day-iphone.html>

> How much can go wrong while you&#x27;re doing everything you&#x27;re supposed to? Reading your work email, installing a tool with good reviews, visiting a familiar website, or paying for a newspaper subscription. All fairly boring activities. All feature in this week&#x27;s security news.

What&#x27;s worth paying attention to is how little some of these attacks need from the victim. Even the soft…

---

## 6. 🟠 Zero-Day — The Detection Gap AI-driven Attackers Are Exploiting—And How to Close It

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://thehackernews.com/2026/12/the-detection-gap-ai-driven-attackers.html>

> Attackers using AI only have to change one thing to beat a single-stage detection.

An AI SOC is only as effective as the detections that feed it. When those detections focus on isolated indicators, attackers can change tactics mid-intrusion, move low and slow, or distribute activity across alerts that nobody has time to review. Detection needs to account for how these behaviors relate, across

---

## 7. 🟠 Zero-Day — Microsoft warns of Exchange Server zero-day exploited in attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-07
**My Stack:** `outlook`, `exchange server`
**Reference:** <https://www.bleepingcomputer.com/news/security/microsoft-warns-of-exchange-server-zero-day-exploited-in-attacks/>

> On Sunday, Microsoft shared mitigations for a critical-severity Exchange Server zero-day flaw exploited in cross-site scripting (XSS) attacks targeting Outlook Web Access (OWA) users. [...]

---

## 8. 🟠 Zero-Day — TeamViewer urges customers to patch max severity RCE chain

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://www.bleepingcomputer.com/news/security/teamviewer-urges-customers-to-patch-max-severity-rce-chain/>

> Remote access software company TeamViewer warned customers on Monday to immediately patch a chain of vulnerabilities that can let attackers execute code remotely on unpatched systems. [...]

---

## 9. 🟠 Zero-Day — Microsoft Warns of Exploited Exchange Zero-Day

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://www.securityweek.com/microsoft-warns-of-exploited-exchange-zero-day/>

> The flaw allows an unauthenticated attacker to read a recipient’s emails or send mail on their behalf. The post Microsoft Warns of Exploited Exchange Zero-Day appeared first on SecurityWeek .

---

## 10. 🟡 High Severity — whatsapp-api-js: Pre-auth Unbounded Webhook Body Buffering DoS

**CVE:** `CVE-2026-84991` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://github.com/advisories/GHSA-647v-fx48-f595>

> ### Summary
The `whatsapp-api-js` library&#x27;s built-in `node:http` and `vercel` webhook middlewares buffer the entire HTTP POST body into server memory before verifying the WhatsApp `x-hub-signature-256` signature. An unauthenticated remote attacker can POST an arbitrarily large body to the webhook endpoint, exhausting the server process&#x27;s memory and causing a denial of service. No valid W…

---

## 11. 🟡 High Severity — express-restify-mongoose: NoSQL injection via unfiltered $where/$function/$accumulator in user-supplied query parameter

**CVE:** `CVE-2026-85281` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://github.com/advisories/GHSA-5r4m-2pw8-7gvw>

> ## Summary

express-restify-mongoose accepts arbitrary MongoDB query operators from HTTP query parameters without sanitization. An unauthenticated remote attacker can inject `$where` (or `$function`/`$accumulator` in aggregate contexts) to execute server-side JavaScript on the MongoDB instance, enabling denial of service via `sleep()`, boolean-based data exfiltration of any field value, and authen…

---

## 12. 🟡 High Severity — Morgan: Path traversal via attacker-controlled filenames and URLs from a package index

**CVE:** `CVE-2026-77284` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-07
**My Stack:** `python`, `windows`
**Reference:** <https://github.com/advisories/GHSA-c57w-9q2x-54pc>

> ### Impact
Morgan&#x27;s `mirror` command trusts the `filename` and `url` fields returned by a
package index without validation. A malicious or compromised index — or a
network attacker able to tamper with index responses — can supply a filename
containing path separators or `..`, or a non-HTTP download URL, causing Morgan
to write attacker-controlled content to arbitrary locations outside the ind…

---

## 13. 🟡 High Severity — Nextcloud MCP Server: Unauthenticated cross-user scope tampering &amp; disclosure on the user-management API (`/users/{id}/scopes` &amp; `/access`)

**CVE:** `CVE-2026-62970` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-07
**My Stack:** `python`
**Reference:** <https://github.com/advisories/GHSA-x88r-fhx7-52h6>

> ### Summary
The management endpoints `PATCH /api/v1/users/{user_id}/scopes` and `GET /api/v1/users/{user_id}/access` authenticate via `_extract_basic_auth`, which validates **only that the Basic-auth username equals the `{user_id}` path segment — the password is never checked**. An attacker who knows a victim&#x27;s username (not a secret) sends `Authorization: Basic base64(&quot;victim:ANYTHING&q…

---

## 14. 🟡 High Severity — Versity Gateway: Pre-auth LDAP filter injection via access-key-id allows blind extraction of user secret keys

**CVE:** `CVE-2026-64854` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://github.com/advisories/GHSA-h9jm-vfr6-ppcp>

> ### Summary

A pre-authentication LDAP filter injection in the LDAP IAM backend allows any unauthenticated network attacker to extract the S3 secret key of any LDAP-backed user (including admin-role users) via a blind boolean oracle, and subsequently authenticate to the gateway as that user with full privileges.

### Details

When versitygw is configured with the LDAP IAM backend (`--iam-ldap-*` f…

---

## 15. 🟡 High Severity — OpenDJ: OpenAM JMX MBean-argument deserialization without a serial filter

**CVE:** `CVE-2026-62373` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://github.com/advisories/GHSA-qj63-3vrg-vcfx>

> ## Summary

The CVE-2026-46495 fix scoped its JEP 290 deserialization filter to the JMX authentication credentials only (`jmx.remote.rmi.server.credentials.filter.pattern`). No connector-wide `jmx.remote.rmi.server.serial.filter.pattern` and no JVM-wide `jdk.serialFilter` are configured. As a result, once a client authenticates, the arguments of MBean operations (the `Object[] params` of `invoke()…

---

## 16. 🟡 High Severity — LLM Council: verify() transmits committed credential files (.env, .npmrc, .yarnrc) to third-party LLM providers

**CVE:** `CVE-2026-77304` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://github.com/advisories/GHSA-fpxw-qr53-pxfp>

> ### Impact

`llm-council-core`&#x27;s `verify()` assembles a prompt from file contents read out of a git snapshot and sends it to the configured third-party LLM provider(s) (OpenRouter, Anthropic, OpenAI, …). Two independent defects caused **committed credential files to be included in that prompt**, and therefore transmitted off-machine (CWE-200).

**1. `target_paths=None` bypassed all filtering …

---

## 17. 🟡 High Severity — EverOS: Path traversal in the knowledge document upload via unvalidated filename

**CVE:** `CVE-2026-115875` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://github.com/advisories/GHSA-grm3-hcqf-hm28>

> **Action: upgrade to `everos` 1.2.1.** Every release except `1.1.4` is affected — see the table below for the exact ranges.

### Impact

The knowledge document upload used the client-supplied filename to build the path where the original file is stored, without validating it. A filename containing `..` or an absolute path could therefore place the uploaded bytes outside the document directory — an…

---

## 18. 🟡 High Severity — Don&#x27;t wait for the patch: how to find your risk before vendor coverage arrives

**CVE:** `CVE-2026-114938` | `CVE-2026-123007` &nbsp;|&nbsp; **Source:** Tenable Security Research &nbsp;|&nbsp; **Published:** 2026-12-07
**EPSS:** 72.5% (percentile 99%)
**My Stack:** `linux`
**Reference:** <https://www.tenable.com/blog/dont-wait-for-the-patch-to-find-your-risk>

> Plugins confirm you’re vulnerable, and exposure data tells you where to start. Here’s a 24-hour playbook after vulnerability disclosure. Key takeaways Start with “where does this software run?” Software inventory, attack surface data, and cloud emerging threats views let you act the day of a vulnerability disclosure. Use what Tenable One already knows. Software inventory, attack surface management…

---

## 19. 🟡 High Severity — TeamViewer Warns of Critical CVSS 10.0 Flaw That Could Allow Remote Code Execution

**CVE:** `CVE-2026-125690` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-07
**Reference:** <https://thehackernews.com/2026/12/teamviewer-warns-of-critical-cvss-100.html>

> TeamViewer on Monday released security updates for all supported platforms, including a fix for a critical vulnerability chain that could allow an attacker to execute code over a network.

The vulnerability, tracked as CVE-2026-125690, carries a CVSS score of 10.0, indicating maximum severity.

&quot;Successful exploitation could allow an attacker to execute code on affected devices over a network…

---
