# Zero Day Pulse

> **Generated:** 2026-12-12 12:44 UTC &nbsp;|&nbsp; **Total:** 25 &nbsp;|&nbsp; 🔴 KEV: 4 &nbsp;|&nbsp; 📈 High EPSS: 2 &nbsp;|&nbsp; 🟠 Zero-Day: 3 &nbsp;|&nbsp; 🟡 High: 18 &nbsp;|&nbsp; 🎯 My Stack: 7 &nbsp;|&nbsp; ✨ Enriched: 0

---

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 16 · Earlier 0 (0%) · Median lead — · Max lead — · Same day/late 1 · Missed 15
- Edge devices: collecting data since 2026-11-18 — Counted 5 · Earlier 0 · Same day/late 0 · Missed 5
- Excluded: 28 warm-up, 0 old CVEs

**Last 90 days**  
- All: Counted 16 · Earlier 0 (0%) · Median lead — · Max lead — · Same day/late 1 · Missed 15
- Edge devices: collecting data since 2026-11-18 — Counted 5 · Earlier 0 · Same day/late 0 · Missed 5
- Excluded: 28 warm-up, 0 old CVEs

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

## ⚡ Changed since last run (3)

- 🎯 New My Stack hit: CVE-2026-130175 [docker] — Snipe-IT: FMCS tenant isolation bypass for company-less users — regression of GHSA-jqgw-vpjc-86fc via Company::isCurrentUserHasAccess() <https://github.com/advisories/GHSA-8hq6-r8cw-gqwh>
- 🎯 New My Stack hit: CVE-2026-135352 [windows] — Microsoft Security Advisory CVE-2026-135352 - Microsoft QUIC Remote Code Execution Vulnerability <https://github.com/advisories/GHSA-xgmw-vgg5-rr4v>
- 🎯 New My Stack hit: CVE-2026-139922 [windows] — Microsoft Security Advisory CVE-2026-139922 - Microsoft QUIC Remote Code Execution Vulnerability <https://github.com/advisories/GHSA-g8h8-gjm6-rcx9>

---

## 🎯 My Stack Highlights

- 🟡 High Severity — Microsoft Security Advisory CVE-2026-135352 - Microsoft QUIC Remote Code Execution Vulnerability — `CVE-2026-135352` — EPSS 2% — `windows`
- 🟡 High Severity — Microsoft Security Advisory CVE-2026-139922 - Microsoft QUIC Remote Code Execution Vulnerability — `CVE-2026-139922` — EPSS 1% — `windows`
- 🟡 High Severity — fastCRW: SSRF via JS-Rendering (CDP) Tiers Bypasses URL Safety Filter in crw Allows Attacker to Read Internal Network Responses via Open Redirect — `CVE-2026-87007` — EPSS 1% — `docker`, `chrome`
- 🟡 High Severity — Snipe-IT: FMCS tenant isolation bypass for company-less users — regression of GHSA-jqgw-vpjc-86fc via Company::isCurrentUserHasAccess() — `CVE-2026-130175` — EPSS 1% — `docker`
- 🟡 High Severity — sdns: Ghost-domain attack with prefetch after parent delegation withdrawal — `CVE-2026-85997` — EPSS 1% — `docker`, `linux`
- 🟡 High Severity — sdns: CD-bit query poisons shared cache - Bogus records served to validating (CD=0) clients — `CVE-2026-85998` — EPSS <1% — `docker`
- 🟠 Zero-Day — Unpatched critical orjson Python library flaws allow code execution — _No CVE_ — EPSS n/a — `python`

---

## 1. 🔴 CISA KEV — NemesIIS: Critical Unauthenticated Vulnerabilities in Microsoft IIS, ASP.NET Actively Exploited (Updated Dec 11)

**CVE:** `CVE-2026-142748` | `CVE-2026-145705` | `CVE-2026-105519` &nbsp;|&nbsp; **Source:** Unit 42 (Palo Alto) &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2026-12-12 · ☠️ known ransomware use
**Reference:** <https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/>

> Analysis of Microsoft IIS flaws CVE-2026-142748 (NemesIIS), CVE-2026-145705 (IIS2Bleed) and CVE-2026-105519. Read the analysis and patching guidance. The post NemesIIS: Critical Unauthenticated Vulnerabilities in Microsoft IIS, ASP.NET Actively Exploited (Updated Dec 11) appeared first on Unit 42 .

---

## 2. 🔴 CISA KEV — Hackers Exploit Critical Vite Flaw to Deploy Havoc via Shellcode Hidden in Battery Chemistry Data

**CVE:** `CVE-2026-140097` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 2.3% (percentile 84%)
**KEV:** in catalog, due 2026-12-14
**Reference:** <https://thehackernews.com/2026/12/hackers-exploit-critical-vite-flaw-to.html>

> Threat actors have been observed exploiting a critical security flaw in Vite, a frontend build tool and development server, to deliver a Rust-based shellcode loader designed to deploy the Havoc command-and-control (C2) framework on compromised hosts.

The vulnerability in question is CVE-2026-140097 (CVSS score: 9.1), an improper escaping vulnerability in Vite that could be exploited to achieve

---

## 3. 🔴 CISA KEV — CVE-2026-0342 PAN-OS: Improper Signature Validation Vulnerability (Severity: HIGH)

**CVE:** `CVE-2026-0342` &nbsp;|&nbsp; **Source:** Palo Alto Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 1.6% (percentile 77%)
**KEV:** in catalog, due 2026-12-24
**Reference:** <https://security.paloaltonetworks.com/CVE-2026-0342>

---

## 4. 🔴 CISA KEV — Preventing Active NemesIIS (CVE-2026-142748) Exploitation with the Wiz Runtime Sensor

**CVE:** `CVE-2026-142748` &nbsp;|&nbsp; **Source:** Wiz Research &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2026-12-12 · ☠️ known ransomware use
**Reference:** <https://www.wiz.io/blog/blocking-active-nemesiis-exploitation-with-the-wiz-sensor>

> Stop active NemesIIS exploitation attempts in real time and keep your IIS workloads online while your team patches and reboots.

---

## 5. 🟠 Zero-Day — CircleCI MCP Server: Path Traversal / Arbitrary File Write

**CVE:** `CVE-2026-95857` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.8% (percentile 57%)
**Reference:** <https://github.com/advisories/GHSA-4pxc-9x5p-39fc>

> ### Impact
The get_build_failure_logs and download_usage_api_data tools accept an outputDir parameter that is passed directly to fs.mkdirSync() and fs.writeFileSync() without path validation, allowing arbitrary directory creation and file writes anywhere the MCP server process has filesystem access. The find_underused_resource_classes tool has the same gap on the read side via csvFilePath.

Additi…

---

## 6. 🟠 Zero-Day — Unpatched critical orjson Python library flaws allow code execution

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-11
**My Stack:** `python`
**Reference:** <https://www.bleepingcomputer.com/news/security/unpatched-critical-orjson-python-library-flaws-allow-code-execution/>

> Multiple critical vulnerabilities in orjson, a popular Python library for processing JSON data, remain unpatched, and attackers could exploit them to escalate privileges, access sensitive information, and execute arbitrary code. [...]

---

## 7. 🟠 Zero-Day — Convex-dev/auth: Account takeover via verification-code brute force

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-12
**Reference:** <https://github.com/advisories/GHSA-hmvv-g278-4x95>

> ### Summary

**We strongly recommend updating to `@convex-dev/auth@0.0.98` or later.**

`@convex-dev/auth` from 0.0.25 up to 0.0.96 contains an authentication weakness in email and phone verification codes. In affected configurations, an unauthenticated attacker can sign in as another user of the application by performing a brute-force attack.

Applications that use email or phone verification cod…

---

## 8. 🟡 High Severity — CVE-2026-0343 PAN-OS: Authenticated Remote Code Execution (RCE) (Severity: MEDIUM)

**CVE:** `CVE-2026-0343` &nbsp;|&nbsp; **Source:** Palo Alto Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.6% (percentile 50%)
**Reference:** <https://security.paloaltonetworks.com/CVE-2026-0343>

---

## 9. 🟡 High Severity — Snipe-IT: FMCS tenant isolation bypass for company-less users — regression of GHSA-jqgw-vpjc-86fc via Company::isCurrentUserHasAccess()

**CVE:** `CVE-2026-130175` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-12
**EPSS:** 0.9% (percentile 61%)
**My Stack:** `docker`
**Reference:** <https://github.com/advisories/GHSA-8hq6-r8cw-gqwh>

> ### Summary
An authorization regression introduced in v8.7.0 allows any active user with **no company
membership** (empty `company_user` pivot) to pass the canonical FMCS instance-authorization
gate `Company::isCurrentUserHasAccess()` for targets belonging to **any other company**,
while identically-permissioned company-scoped users are correctly denied. This functionally
resurrects GHSA-jqgw-vpjc…

---

## 10. 🟡 High Severity — Microsoft Security Advisory CVE-2026-139922 - Microsoft QUIC Remote Code Execution Vulnerability

**CVE:** `CVE-2026-139922` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-12
**EPSS:** 1.4% (percentile 74%)
**My Stack:** `windows`
**Reference:** <https://github.com/advisories/GHSA-g8h8-gjm6-rcx9>

> ## Executive summary

Microsoft is releasing this security advisory to provide information about a vulnerability in .NET. This advisory provides guidance on updating affected applications and components.

A vulnerability in MsQuic receive-path reference handling during path updates affects .NET QUIC support on Windows.

## Announcement

Announcement for this issue can be found at https://github.co…

---

## 11. 🟡 High Severity — d9: Directus GraphQL Field Duplication Denial of Service

**CVE:** `CVE-2024-39895` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.7% (percentile 54%)
**Reference:** <https://github.com/advisories/GHSA-xgcf-vwwf-555c>

> &gt; Port of upstream [GHSA-7hmh-pfrp-vcx4](https://github.com/advisories/GHSA-7hmh-pfrp-vcx4) (CVE-2024-39895). d9 inherits the vulnerable code from Directus 9. Fixed in d9 by #528, released in `@wbce-d9/api` 12.9.1, `@wbce-d9/directus9` 12.0.29.

### Summary
A denial of service (DoS) attack by field duplication in GraphQL is a type of attack where an attacker exploits the flexibility of GraphQL …

---

## 12. 🟡 High Severity — Microsoft Security Advisory CVE-2026-135352 - Microsoft QUIC Remote Code Execution Vulnerability

**CVE:** `CVE-2026-135352` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 2.5% (percentile 85%)
**My Stack:** `windows`
**Reference:** <https://github.com/advisories/GHSA-xgmw-vgg5-rr4v>

> ## Executive summary

Microsoft is releasing this security advisory to provide information about a vulnerability in .NET. This advisory provides guidance on updating affected applications and components.

A vulnerability in MsQuic receive-path reference handling during path updates affects .NET QUIC support on Windows.

## Announcement

Announcement for this issue can be found at https://github.co…

---

## 13. 🟡 High Severity — DevGuard: Cross-tenant webhook hijacking and deletion: missing organization-ownership check on webhook update/delete

**CVE:** `CVE-2026-77566` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.6% (percentile 52%)
**Reference:** <https://github.com/advisories/GHSA-gxhm-8569-26mq>

> ### Impact

The webhook update and delete operations resolve the target webhook integration solely by
its identifier and never verify that it belongs to the organization in the request path.
An authenticated user who is only an administrator of their **own** organization can
therefore modify or delete webhook integrations belonging to **any other organization**,
given knowledge of the target webho…

---

## 14. 🟡 High Severity — DevGuard: Remote Code Execution via config files (checkov)

**CVE:** `CVE-2026-77563` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.9% (percentile 62%)
**Reference:** <https://github.com/advisories/GHSA-pr5r-qq8m-ppjq>

> ### Summary

DevGuard allows repository administrators to supply scanner configuration files that are consumed by the DevGuard scanner (e.g. in the CI/CD pipeline) during security scans. Because of a filename mismatch between the configuration the UI manages and the file the scanner actually reads, an attacker who controls an administrator account can write a hidden, UI-invisible Checkov configura…

---

## 15. 🟡 High Severity — CircleCI MCP Server: Remote transport serves to unauthenticated non-browser clients when request auth is disabled (Host/Origin bypass)

**CVE:** `CVE-2026-95858` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.3% (percentile 29%)
**Reference:** <https://github.com/advisories/GHSA-xv5j-cwgj-22r4>

> ### Summary
@circleci/mcp-server-circleci&#x27;s remote (Streamable HTTP/SSE) transport supports a shared-token deployment mode (REQUIRE_REQUEST_TOKEN=false) where the org&#x27;s CircleCI Personal API Token lives on the server and callers don&#x27;t present a credential. This mode is only safe if the port is reachable only from a trusted network — but nothing enforced that. The transport defaults …

---

## 16. 🟡 High Severity — fastCRW: SSRF via JS-Rendering (CDP) Tiers Bypasses URL Safety Filter in crw Allows Attacker to Read Internal Network Responses via Open Redirect

**CVE:** `CVE-2026-87007` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 1.3% (percentile 72%)
**My Stack:** `docker`, `chrome`
**Reference:** <https://github.com/advisories/GHSA-5jp3-339h-vxqw>

> **Summary**

In `crw-server`, the SSRF allow/deny-list (`crw_core::url_safety`) is enforced only once, against the caller-supplied `url`, before the request is dispatched to a renderer; the CDP-driven JS-rendering tiers (LightPanda — the default JS renderer — and Chrome) then drive the target page via `Page.navigate` and follow every subsequent redirect, JS-triggered navigation, and in-page XHR/fe…

---

## 17. 🟡 High Severity — Gortex: Symlink Following in Indexer File-Walk Allows Out-of-Repo Content Disclosure via search_text

**CVE:** `CVE-2026-87003` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.3% (percentile 27%)
**Reference:** <https://github.com/advisories/GHSA-6vhf-4wcm-2r83>

> ## Summary
An improper link resolution flaw in gortex&#x27;s repository indexer allows a symlinked *file* entry pointing outside the indexed repository root to be silently walked, content-indexed, and later served verbatim — including to a fully out-of-root target — by the `search_text` MCP tool&#x27;s live re-read sink, which never applies the project&#x27;s own `guardSymlinkWithinRepo` confineme…

---

## 18. 🟡 High Severity — OpenLore: Path Traversal in OpenLore Spec-Generation Writer via Unsanitized LLM-Derived domain Field

**CVE:** `CVE-2026-87001` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.2% (percentile 14%)
**Reference:** <https://github.com/advisories/GHSA-5j8x-q7q6-58j5>

> **Summary**: An attacker who controls the content of a repository analyzed by `openlore generate` can cause the OpenSpec spec-generation pipeline to write attacker-influenced Markdown to an arbitrary filesystem path outside the target project, because the `domain` value returned by the Stage-3 LLM extraction call is used verbatim to build a spec&#x27;s output path with no traversal sanitization an…

---

## 19. 🟡 High Severity — async-upnp-client: SSRF via unvalidated service URLs and weak discovery-location validation

**CVE:** `CVE-2026-75515` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.4% (percentile 33%)
**Reference:** <https://github.com/advisories/GHSA-94v4-2fvf-ff8p>

> ### Impact

A malicious UPnP device on the local
network — or an attacker able to inject SSDP responses — can cause an
application using `async-upnp-client` to issue HTTP requests to arbitrary
internal or external hosts, including cloud-metadata endpoints
(`169.254.169.254`), loopback services, and other internal systems.

Two weaknesses contribute:

1. **Unvalidated service URLs (primary).** Afte…

---

## 20. 🟡 High Severity — btrfs-backup-ng: Raw-target encryption silently ignored — backups written in plaintext

**CVE:** `CVE-2026-86057` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.1% (percentile 2%)
**Reference:** <https://github.com/advisories/GHSA-vr25-6vrh-869j>

> ### Summary
A raw target (`raw://` / `raw+ssh://`) configured with `encrypt = &quot;gpg&quot;` or `encrypt = &quot;openssl_enc&quot;` was written **unencrypted**. The configuration loader dropped the `encrypt` / `gpg_recipient` / `gpg_keyring` / `openssl_cipher` settings, so the raw endpoint received no encryption method and produced plaintext stream files — with no error or warning.

### Impact
A…

---

## 21. 🟡 High Severity — middleware-if-unless: Route Cache Collision Enables Authentication Middleware Bypass

**CVE:** `CVE-2026-85710` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.7% (percentile 55%)
**Reference:** <https://github.com/advisories/GHSA-qh3v-q696-68m4>

> ### Summary

The `fastHashEndpoints()` function in `middleware-if-unless` v1.6.0 (`index.js:20–34`) computes router cache keys using only the endpoint array&#x27;s length, first element, and last element. Two arrays that share the same length, first, and last endpoints but differ in any middle element produce an identical cache key. When a consuming application calls `auth.unless()` twice under th…

---

## 22. 🟡 High Severity — sdns: CD-bit query poisons shared cache - Bogus records served to validating (CD=0) clients

**CVE:** `CVE-2026-85998` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.3% (percentile 27%)
**My Stack:** `docker`
**Reference:** <https://github.com/advisories/GHSA-g5mh-6738-qgh9>

> ### Summary

A validating sdns instance (dnssec = &quot;on&quot;) does not isolate the DNSSEC validation state of cached data across the CD (Checking Disabled) bit. A single query with CD=1 for a Bogus (validation-failing) name causes sdns to cache the unvalidated answer and then serve it as NOERROR to subsequent CD=0 queries — which, per DNSSEC, must receive SERVFAIL.

The effect is a DNSSEC down…

---

## 23. 🟡 High Severity — sdns: Ghost-domain attack with prefetch after parent delegation withdrawal

**CVE:** `CVE-2026-85997` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.8% (percentile 57%)
**My Stack:** `docker`, `linux`
**Reference:** <https://github.com/advisories/GHSA-mqfw-f48p-2vc8>

> ## Summary

There appears to be a ghost-domain behavior in SDNS when cache prefetch is enabled.

In a local Docker lab, after the parent zone had already withdrawn the delegation for `loop.ghostzone.` and was returning `NXDOMAIN` for descendants, SDNS still refreshed the former child-side `NS` RRset from the old child authoritative server and continued returning positive answers below the withdraw…

---

## 24. 🟡 High Severity — FrontMCP: Transparent JWT Issuer and Audience Validation Bypass in `@frontmcp/auth` and `@frontmcp/sdk`

**CVE:** `CVE-2026-67532` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.4% (percentile 38%)
**Reference:** <https://github.com/advisories/GHSA-hvvp-67p3-j379>

> ### Summary

`verifyTransparentToken()` in `@frontmcp/auth` v1.4.0 extracts the `iss` claim from the unverified JWT payload and appends it to the issuer allowlist passed to `jose`&#x27;s `jwtVerify`. This makes the issuer check a tautology — a token&#x27;s own claimed issuer is always accepted — allowing any token signed by a configured JWKS key to authenticate regardless of its actual issuer. Add…

---

## 25. 🟡 High Severity — deja-vu: Agent config backups can expose credentials and crafted session IDs can alter resume commands

**CVE:** `CVE-2026-85991` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.3% (percentile 30%)
**Reference:** <https://github.com/advisories/GHSA-x885-hr98-9crg>

> ## Summary

Two security weaknesses were found while reviewing deja-vu&#x27;s trust boundaries around agent-config installation and session resume. Both are present in the current v0.12.0 release and in `main` at `0134378914a99f989f14ed8089fa88cc075e4663` (2026-07-18).

1. `deja install` creates long-lived `.bak` copies of agent configuration files with mode `0644`, and creates new agent config fi…

---
