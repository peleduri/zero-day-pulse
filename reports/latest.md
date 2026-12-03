# Zero Day Pulse

> **Generated:** 2026-12-03 14:00 UTC &nbsp;|&nbsp; **Total:** 19 &nbsp;|&nbsp; 🔴 KEV: 1 &nbsp;|&nbsp; 📈 High EPSS: 2 &nbsp;|&nbsp; 🟠 Zero-Day: 2 &nbsp;|&nbsp; 🟡 High: 16 &nbsp;|&nbsp; 🎯 My Stack: 5 &nbsp;|&nbsp; ✨ Enriched: 0

---

## 🏁 Beat KEV

**Last 30 days**  
- All: collecting data since 2026-11-18 — Counted 0 · Earlier 0 · Same day/late 0 · Missed 0
- Edge devices: collecting data since 2026-11-18 — Counted 0 · Earlier 0 · Same day/late 0 · Missed 0
- Excluded: 28 warm-up, 0 old CVEs

**Last 90 days**  
- All: collecting data since 2026-11-18 — Counted 0 · Earlier 0 · Same day/late 0 · Missed 0
- Edge devices: collecting data since 2026-11-18 — Counted 0 · Earlier 0 · Same day/late 0 · Missed 0
- Excluded: 28 warm-up, 0 old CVEs

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

## ⚡ Changed since last run (9)

- 🎯 New My Stack hit: CVE-2012-1823 [nginx] — A costly disconnect between marketed vulnerability disclosures and practical reality <https://www.tenable.com/blog/marketed-vulnerability-disclosure-vs-reality>
- 🎯 New My Stack hit: CVE-2019-11043 [nginx] — A costly disconnect between marketed vulnerability disclosures and practical reality <https://www.tenable.com/blog/marketed-vulnerability-disclosure-vs-reality>
- 🎯 New My Stack hit: CVE-2024-36129 [windows] — OpenTelemetry Collector gRPC zstd decoder permits pre-authentication memory exhaustion <https://github.com/advisories/GHSA-vf52-ppm4-c35w>
- 🎯 New My Stack hit: CVE-2024-4577 [nginx] — A costly disconnect between marketed vulnerability disclosures and practical reality <https://www.tenable.com/blog/marketed-vulnerability-disclosure-vs-reality>
- 🎯 New My Stack hit: CVE-2026-114625 [nginx] — A costly disconnect between marketed vulnerability disclosures and practical reality <https://www.tenable.com/blog/marketed-vulnerability-disclosure-vs-reality>
- 🎯 New My Stack hit: CVE-2026-141546 [docker, linux, python] — KiCad MCP Pro: Variant export tools write outside KICAD_MCP_WORKSPACE_ROOT via unvalidated variant and output_name arguments <https://github.com/advisories/GHSA-wfmg-598x-58c5>
- 🎯 New My Stack hit: CVE-2026-14535 [python] — Fickling MLAllowlist analysis can miss non-allowlisted imports <https://github.com/advisories/GHSA-cffv-grgg-g429>
- 🎯 New My Stack hit: CVE-2026-64858 [kubernetes] — vulnerability-operator IDOR exposes vulnerability reports via unauthenticated Report Handler <https://github.com/advisories/GHSA-6v6c-4cxg-cc93>
- 🎯 New My Stack hit: CVE-2026-97229 [nginx] — A costly disconnect between marketed vulnerability disclosures and practical reality <https://www.tenable.com/blog/marketed-vulnerability-disclosure-vs-reality>

---

## 🎯 My Stack Highlights

- 🔴 CISA KEV — A costly disconnect between marketed vulnerability disclosures and practical reality — `CVE-2026-111497`, `CVE-2026-123007`, `CVE-2026-132825`, `CVE-2012-1823`, `CVE-2019-11043`, `CVE-2024-4577`, `CVE-2026-109618`, `CVE-2026-109619`, `CVE-2026-97229`, `CVE-2026-114625` — EPSS 100% — `nginx`
- 🟡 High Severity — OpenTelemetry Collector gRPC zstd decoder permits pre-authentication memory exhaustion — `CVE-2024-36129` — EPSS 1% — `windows`
- 🟡 High Severity — vulnerability-operator IDOR exposes vulnerability reports via unauthenticated Report Handler — `CVE-2026-64858` — EPSS 1% — `kubernetes`
- 🟡 High Severity — Fickling MLAllowlist analysis can miss non-allowlisted imports — `CVE-2026-14535` — EPSS <1% — `python`
- 🟠 Zero-Day — KiCad MCP Pro: Variant export tools write outside KICAD_MCP_WORKSPACE_ROOT via unvalidated variant and output_name arguments — `CVE-2026-141546` — EPSS n/a — `docker`, `linux`, `python`

---

## 1. 🔴 CISA KEV — A costly disconnect between marketed vulnerability disclosures and practical reality

**CVE:** `CVE-2026-111497` | `CVE-2026-123007` | `CVE-2026-132825` | `CVE-2012-1823` | `CVE-2019-11043` | `CVE-2024-4577` | `CVE-2026-109618` | `CVE-2026-109619` | `CVE-2026-97229` | `CVE-2026-114625` &nbsp;|&nbsp; **Source:** Tenable Security Research &nbsp;|&nbsp; **Published:** 2026-12-03
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2022-04-15
**My Stack:** `nginx`
**Reference:** <https://www.tenable.com/blog/marketed-vulnerability-disclosure-vs-reality>

> AI-driven discovery is accelerating vulnerability disclosures, but the level of attention a disclosure garners does not indicate how likely it is that a threat actor may exploit it. That likelihood, not the headline, should drive response and remediation decisions. Key takeaways Headline attention isn’t a measure of exploitability. The recent 2Shell disclosures (PHP, Brotli, nginx, Ruby) were mark…

---

## 2. 🟠 Zero-Day — Zero-Click attacks in Microsoft 365 Copilot enabled data theft

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-03
**Reference:** <https://www.bleepingcomputer.com/news/security/zero-click-attacks-in-microsoft-365-copilot-enabled-data-theft/>

> Three zero-click attacks, collectively called ReLeak, bypass prompt injection protections in Microsoft 365 Copilot and could let an attacker extract confidential information from internal emails without any interaction from the target. [...]

---

## 3. 🟠 Zero-Day — KiCad MCP Pro: Variant export tools write outside KICAD_MCP_WORKSPACE_ROOT via unvalidated variant and output_name arguments

**CVE:** `CVE-2026-141546` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-03
**My Stack:** `docker`, `linux`, `python`
**Reference:** <https://github.com/advisories/GHSA-wfmg-598x-58c5>

> ## Summary

The three variant export tools build their output path by joining an unvalidated tool argument onto the output directory, so the write lands wherever that argument points. `KICAD_MCP_WORKSPACE_ROOT` does not contain it.

Both `variant` and `output_name` work. `variant` has a suffix appended (`_bom.csv`, `_gerber`), while `output_name` has none, so with `output_name` the caller controls…

---

## 4. 🟡 High Severity — Cisco Finesse Server-Side Request Forgery Vulnerability

**CVE:** `CVE-2026-20362` &nbsp;|&nbsp; **Source:** Cisco Security Advisories (PSIRT) &nbsp;|&nbsp; **Published:** 2026-12-03
**EPSS:** 0.6% (percentile 51%)
**Reference:** <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-finesse-ssrf-mmSuyugS?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Cisco%20Finesse%20Server-Side%20Request%20Forgery%20Vulnerability%26vs_k=1>

> A vulnerability in the web-based management interface of Cisco Finesse could allow an unauthenticated, remote attacker to conduct server-side request forgery (SSRF) attacks through an affected device. This vulnerability is due to improper input validation for specific HTTP requests. An attacker could exploit this vulnerability by sending a crafted HTTP request to an affected device. A successful e…

---

## 5. 🟡 High Severity — Critical vBulletin Flaw Gets Public Exploit for Unauthenticated Remote Code Execution

**CVE:** `CVE-2026-137330` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-03
**Reference:** <https://thehackernews.com/2026/12/critical-vbulletin-flaw-gets-public.html>

> A proof-of-concept exploit is now public for a critical flaw in vBulletin that allows anyone without an account to run operating system commands on a self-hosted forum server.

The flaw, tracked as CVE-2026-137330 and named vBulletin2Shell, was fixed in a November 19 update, and security researcher Duarte Santos published his full analysis on Tuesday. No confirmed attacks using the flaw have

---

## 6. 🟡 High Severity — Pion DTLS: Client authentication bypass when client and server connections share a session store

**CVE:** `CVE-2026-135390` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-03
**EPSS:** 0.6% (percentile 49%)
**Reference:** <https://github.com/advisories/GHSA-cqhp-ggp7-58qj>

> ### Summary

Pion DTLS does not distinguish sessions created by a client from sessions created by a server. When an application shares a SessionStore between its outbound connections and its listener, a malicious server previously contacted by the application can reuse the outbound session to bypass the listener&#x27;s authentication requirements. This doesn&#x27;t affect webrtc users.

Discovered…

---

## 7. 🟡 High Severity — Pion DTLS: Client authentication bypass through premature DTLS 1.2 session caching

**CVE:** `CVE-2026-135389` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-03
**EPSS:** 0.7% (percentile 56%)
**Reference:** <https://github.com/advisories/GHSA-hhpj-h56m-9f2p>

> ### Summary

Pion DTLS saves resumable sessions before the original handshake has completed client authentication. An unauthenticated attacker can create an unfinished session and then resume it to bypass required client-certificate authentication. This doesn&#x27;t affect webrtc users.

Discovered by Anthropic&#x27;s OSS Scanner `ANT-2026-8ECSI13S`

### Details

Affected servers must enable a Ses…

---

## 8. 🟡 High Severity — Eclipse Theia: SSRF and internal response disclosure via request-service RPC

**CVE:** `CVE-2026-10055` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-03
**EPSS:** 0.3% (percentile 24%)
**Reference:** <https://github.com/advisories/GHSA-2m57-xxmh-v696>

> ### Impact
A client that can reach the standard browser-facing `/services` messaging endpoint can invoke the `/services/request-service` RPC with an attacker-controlled URL. The Theia backend performs the HTTP request server-side via `BackendRequestFacade` (`packages/core/src/node/request/backend-request-facade.ts`) and returns the full response body, base64-encoded via `RequestContext.compress`, …

---

## 9. 🟡 High Severity — TastyIgniter: Forged Webhook Payload Leads to Order Fraud Without Payment

**CVE:** `CVE-2026-69180` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-03
**Reference:** <https://github.com/advisories/GHSA-v7c9-gjc9-fv7g>

> # Security Advisory: Forged Webhook Payload Leads to Order Fraud Without Payment

## Summary

| Field | Details |
|---|---|
| **Package** | `tastyigniter/ti-ext-payregister` |
| **Affected File** | `src/Payments/Stripe.php` — `getWebhookPayload()` (lines 741–754) |
| **Affected Versions** | All current versions (tested on v4.2.1) |
| **CWE** | [CWE-345 — Insufficient Verification of Data Authentic…

---

## 10. 🟡 High Severity — Fickling MLAllowlist analysis can miss non-allowlisted imports

**CVE:** `CVE-2026-14535` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-03
**EPSS:** 0.3% (percentile 28%)
**My Stack:** `python`
**Reference:** <https://github.com/advisories/GHSA-cffv-grgg-g429>

> # Analysis

The issue was confirmed and resolved in https://github.com/trailofbits/fickling/commit/41ce7cb01edd97072994039574a2301ebb3f463d. Users are affected when running the `MLAllowlist` analysis pass _after_ another pass within the same analysis context, in which case it would fail to flag non-allowlisted imports. 

This fix makes `MLAllowlist` functional again, and opt-in as originally inten…

---

## 11. 🟡 High Severity — AG2 SandboxShellTool: files hidden with `ignore` are still readable through recursive `grep` / `diff` in readonly mode

**CVE:** `CVE-2026-141554` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-02
**Reference:** <https://github.com/advisories/GHSA-xhqj-2fcc-8vf7>

> ### Summary

`SandboxShellTool(ignore=[...])` refuses a command when a path written in the command matches an ignore pattern. It does not look at files a program finds by itself. `readonly=True` allows `grep` and `diff`, and with `-r` they open every file under a directory, so `grep -r KEY .` prints the contents of `.env`, `*.key` and `secrets/**` while `cat .env` is refused.

The docs cover part …

---

## 12. 🟡 High Severity — Rack: `Rack::Multipart::Parser` preserves CRLF from multipart part headers in parsed parameter names (incomplete fix for CVE-2026-26962)

**CVE:** `CVE-2026-142590` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-02
**Reference:** <https://github.com/advisories/GHSA-frgv-948x-h96g>

> ## Summary

The fix for CVE-2026-26962 was incomplete. `Rack::Multipart::Parser` can still place a raw carriage return or line feed from a multipart part header into a parameter name in the application&#x27;s params hash:

* In Rack 3.1.16+ and 3.2, the parser unfolds folded (obs-fold) `Content-Type` and `Content-Disposition` values but not `Content-ID`. When a part has no usable `Content-Disposit…

---

## 13. 🟡 High Severity — Waline: UserList stored XSS via unescaped commenter fields

**CVE:** `CVE-2026-64671` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-02
**EPSS:** 0.3% (percentile 21%)
**Reference:** <https://github.com/advisories/GHSA-7w94-hxwm-gg99>

> ### Summary

The `@waline/client` `UserList` widget builds its DOM by concatenating server-returned commenter fields directly into `root.innerHTML` with no HTML escaping.

The commenter `nick` and `link` are stored and returned verbatim by the server (only the comment body is sanitized), and the `link` field is never sent to the spam filter.

So an unauthenticated visitor who posts a comment with …

---

## 14. 🟡 High Severity — OpenTelemetry Collector gRPC zstd decoder permits pre-authentication memory exhaustion

**CVE:** `CVE-2024-36129` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-02
**EPSS:** 1.2% (percentile 70%)
**My Stack:** `windows`
**Reference:** <https://github.com/advisories/GHSA-vf52-ppm4-c35w>

> ## Summary

The OTLP/HTTP and OTLP/gRPC receive paths decode zstd-compressed requests without limiting the decoder&#x27;s history window. A sender declares that window in a single header byte, and the decoder allocates it before producing any output. A tiny (about 10-byte) request can therefore make the collector allocate about 0.5 GiB of memory. Repeated requests can exhaust memory and crash the …

---

## 15. 🟡 High Severity — JWTKit: Missing aud validation in Apple/Google/Microsoft identity tokens can enable cross-client authentication bypass

**CVE:** `CVE-2026-142551` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-02
**Reference:** <https://github.com/advisories/GHSA-gxx9-vxm7-hgrq>

> ### Summary

`AppleIdentityToken`, `GoogleIdentityToken`, and `MicrosoftIdentityToken` validate a signed ID token&#x27;s issuer and expiry, but do not validate that the `aud` claim is intended for the current application.

This allows cross-client ID token reuse when an application relies on JWTKit&#x27;s built-in vendor token verification as complete authentication. An attacker can obtain a legit…

---

## 16. 🟡 High Severity — vulnerability-operator IDOR exposes vulnerability reports via unauthenticated Report Handler

**CVE:** `CVE-2026-64858` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-02
**EPSS:** 1.1% (percentile 67%)
**My Stack:** `kubernetes`
**Reference:** <https://github.com/advisories/GHSA-6v6c-4cxg-cc93>

> ### Summary
An unauthenticated information-disclosure vulnerability exposes all vulnerability scan reports served by the operator. The /report/ HTTP endpoint mounts a raw http.FileServer over the reports directory (default /reports) with no authentication, authorization, or middleware. Any client that can reach the operator&#x27;s HTTP port (default 8080) can list and download every JSON vulnerabi…

---

## 17. 🟡 High Severity — Vulnerability in Oracle OpenJDK (Java4Shell) Affecting Cisco Products: November 2026

**CVE:** `CVE-2026-114938` &nbsp;|&nbsp; **Source:** Cisco Security Advisories (PSIRT) &nbsp;|&nbsp; **Published:** 2026-12-02
**EPSS:** 72.5% (percentile 99%)
**Reference:** <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerability%20in%20Oracle%20OpenJDK%20(Java4Shell)%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>

> On November 17, 2026, Oracle announced the availability of fixes for a vulnerability in OpenJDK that could lead to remote code execution identified by CVE-2026-114938. The vulnerability affects OpenJDK Java 17.0.6 and later on x86-64 platforms when processing Base64 encoded content. For more information, see the Oracle Critical Security Patch Update Advisory - November 2026 and the OpenJDK Vulnera…

---

## 18. 🟡 High Severity — Critical Security Issue Affecting TeamCity On-Premises (CVE-2026-136858): Update to 2026.1.7, 2026.2.3, or 2026.3 Now

**CVE:** `CVE-2026-136858` &nbsp;|&nbsp; **Source:** JetBrains Security Blog &nbsp;|&nbsp; **Published:** 2026-12-02
**Reference:** <https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/>

> Summary Details A critical security vulnerability has been identified in TeamCity On-Premises. If exploited, an unauthenticated attacker who can reach a TeamCity server over HTTP(S) could impersonate an existing authorized build agent, intercept builds and access their secrets, and tamper with build results and artifacts. The attacker does not need a TeamCity user account. All […]

---

## 19. 🟡 High Severity — HPE Patches Two 10.0-Rated Flaws That Could Allow Full Appliance Takeover and Data Access

**CVE:** `CVE-2026-137285` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-02
**EPSS:** 0.6% (percentile 50%)
**Reference:** <https://thehackernews.com/2026/12/hpe-patches-two-100-rated-flaws-that.html>

> Hewlett Packard Enterprise (HPE) has shipped security updates for two maximum-severity security flaws in Networking Central On-Premises (COP) that, if successfully exploited, could allow an attacker to seize control of affected devices and access sensitive information.

The vulnerabilities are listed below -


  CVE-2026-137285 (CVSS score: 10.0) - A hard-coded credentials vulnerability that

---
