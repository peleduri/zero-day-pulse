# Zero Day Pulse

> **Generated:** 2026-12-11 22:34 UTC &nbsp;|&nbsp; **Total:** 37 &nbsp;|&nbsp; 🔴 KEV: 4 &nbsp;|&nbsp; 📈 High EPSS: 3 &nbsp;|&nbsp; 🟠 Zero-Day: 5 &nbsp;|&nbsp; 🟡 High: 28 &nbsp;|&nbsp; 🎯 My Stack: 12 &nbsp;|&nbsp; ✨ Enriched: 0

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

## ⚡ Changed since last run (6)

- 📈 CVE-2026-136858 EPSS 2% → 11% (crossed 10%)
- 📈 CVE-2026-145693 EPSS 3% → 24% (crossed 10%)
- 📈 CVE-2026-145717 EPSS 4% → 12% (crossed 10%)
- 🎯 New My Stack hit: CVE-2026-85997 [docker, linux] — sdns: Ghost-domain attack with prefetch after parent delegation withdrawal <https://github.com/advisories/GHSA-mqfw-f48p-2vc8>
- 🎯 New My Stack hit: CVE-2026-85998 [docker] — sdns: CD-bit query poisons shared cache - Bogus records served to validating (CD=0) clients <https://github.com/advisories/GHSA-g5mh-6738-qgh9>
- 🎯 New My Stack hit: CVE-2026-87007 [docker, chrome] — fastCRW: SSRF via JS-Rendering (CDP) Tiers Bypasses URL Safety Filter in crw Allows Attacker to Read Internal Network Responses via Open Redirect <https://github.com/advisories/GHSA-5jp3-339h-vxqw>

---

## 🎯 My Stack Highlights

- 🟡 High Severity — Holocron: Remote code execution via git ext:: transport in a crafted webhook clone URL (holocron-sync --webhook) — `CVE-2026-81512` — EPSS 2% — `docker`
- 🟡 High Severity — fastCRW: SSRF via JS-Rendering (CDP) Tiers Bypasses URL Safety Filter in crw Allows Attacker to Read Internal Network Responses via Open Redirect — `CVE-2026-87007` — EPSS 1% — `docker`, `chrome`
- 🟡 High Severity — Kargo: Missing Authorization Vulnerability in Generic Resource Creation API Endpoints — `CVE-2026-77623` — EPSS 1% — `kubernetes`
- 🟡 High Severity — Kargo: Privilege escalation via Generic Resource Creation API Endpoints — `CVE-2026-77624` — EPSS 1% — `kubernetes`
- 🟡 High Severity — tinyhttp: Path Traversal in `res.sendFile()` and `res.download()` when `root` option is not specified. — `CVE-2026-85722` — EPSS 1% — `node.js`
- 🟡 High Severity — sdns: Ghost-domain attack with prefetch after parent delegation withdrawal — `CVE-2026-85997` — EPSS 1% — `docker`, `linux`
- 🟡 High Severity — Microsoft Security Advisory CVE-2026-133290 - ASP.NET Core Elevation of Privilege Vulnerability — `CVE-2026-133290` — EPSS <1% — `linux`
- 🟡 High Severity — Braintrust: LiteLLM instrumentation may record provider credentials in Braintrust trace metadata — `CVE-2026-85276` — EPSS <1% — `aws`, `python`
- 🟡 High Severity — Braintrust: Claude Agent SDK instrumentation may record API keys in Braintrust trace metadata — `CVE-2026-85273` — EPSS <1% — `node.js`
- 🟡 High Severity — MongoDB Node.js Driver: OIDC ENVIRONMENT confusion bypasses ALLOWED_HOSTS and leaks human-callback bearer tokens — `CVE-2026-126835` — EPSS <1% — `node.js`, `jira`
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

## 2. 🔴 CISA KEV — CVE-2026-140097 — Vite Improper Encoding or Escaping of Output Vulnerability

**CVE:** `CVE-2026-140097` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 2.3% (percentile 84%)
**KEV:** in catalog, due 2026-12-14
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-140097>

> Vendor: Vite | Product: Vite. Vite contains an improper encoding or escaping of output vulnerability that allows an unauthenticated remote attacker to inject code through crafted module identifiers. Successful exploitation can result in arbitrary code execution. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Securit…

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

## 7. 🟠 Zero-Day — F5 warns of BIG-IP APM, AI security zero-days exploited in attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-11
**Reference:** <https://www.bleepingcomputer.com/news/security/f5-patches-big-ip-apm-ai-security-flaws-exploited-as-zero-days/>

> F5 Networks warned customers to patch vulnerabilities in BIG-IP APM, AI Guardrails, and AI Red Team that have been exploited in zero-day attacks. [...]

---

## 8. 🟠 Zero-Day — SharePoint 0-Day Exploited 2 Months Pre-Patch, NetScaler Hit With Firmware-Resistant Bootkit

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-11
**Reference:** <https://thehackernews.com/2026/12/sharepoint-0-day-exploited-2-months-pre.html>

> A security flaw impacting Microsoft SharePoint Server was exploited as a zero-day by a suspected China-nexus cyber espionage cluster dubbed Plume Castle (formerly UNC6851) two months before it was patched by Microsoft.

That&#x27;s according to new findings from Google Threat Intelligence Group (GTIG) and Mandiant, which attributed the group to multiple months-long intrusions targeting

---

## 9. 🟠 Zero-Day — The Best Gift You Can Give This Holiday Season: A Secure Network, (Thu, Dec 10th)

**CVE:** `CVE-2024-12847` | `CVE-2023-41345` | `CVE-2024-12912` | `CVE-2025-2492` &nbsp;|&nbsp; **Source:** SANS Internet Storm Center &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 60.6% (percentile 99%)
**Reference:** <https://isc.sans.edu/diary/rss/33604>

> Back in January 2025, I wrote a diary about a 12-year-old Netgear router vulnerability being actively exploited in the wild to install a Monero cryptocurrency miner [1]. The vulnerability was first disclosed in May 2013, but its CVE entry (CVE-2024-12847, CVSS 3.1 score 9.8) was formally assigned only on 10 January 2025. I wrapped up that diary by reminding everyone to take a moment to ensure thei…

---

## 10. 🟡 High Severity — CVE-2026-0343 PAN-OS: Authenticated Remote Code Execution (RCE) (Severity: MEDIUM)

**CVE:** `CVE-2026-0343` &nbsp;|&nbsp; **Source:** Palo Alto Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.6% (percentile 50%)
**Reference:** <https://security.paloaltonetworks.com/CVE-2026-0343>

---

## 11. 🟡 High Severity — DevGuard: Cross-tenant webhook hijacking and deletion: missing organization-ownership check on webhook update/delete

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

## 12. 🟡 High Severity — DevGuard: Remote Code Execution via config files (checkov)

**CVE:** `CVE-2026-77563` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.9% (percentile 62%)
**Reference:** <https://github.com/advisories/GHSA-pr5r-qq8m-ppjq>

> ### Summary

DevGuard allows repository administrators to supply scanner configuration files that are consumed by the DevGuard scanner (e.g. in the CI/CD pipeline) during security scans. Because of a filename mismatch between the configuration the UI manages and the file the scanner actually reads, an attacker who controls an administrator account can write a hidden, UI-invisible Checkov configura…

---

## 13. 🟡 High Severity — CircleCI MCP Server: Remote transport serves to unauthenticated non-browser clients when request auth is disabled (Host/Origin bypass)

**CVE:** `CVE-2026-95858` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.3% (percentile 29%)
**Reference:** <https://github.com/advisories/GHSA-xv5j-cwgj-22r4>

> ### Summary
@circleci/mcp-server-circleci&#x27;s remote (Streamable HTTP/SSE) transport supports a shared-token deployment mode (REQUIRE_REQUEST_TOKEN=false) where the org&#x27;s CircleCI Personal API Token lives on the server and callers don&#x27;t present a credential. This mode is only safe if the port is reachable only from a trusted network — but nothing enforced that. The transport defaults …

---

## 14. 🟡 High Severity — fastCRW: SSRF via JS-Rendering (CDP) Tiers Bypasses URL Safety Filter in crw Allows Attacker to Read Internal Network Responses via Open Redirect

**CVE:** `CVE-2026-87007` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 1.3% (percentile 72%)
**My Stack:** `docker`, `chrome`
**Reference:** <https://github.com/advisories/GHSA-5jp3-339h-vxqw>

> **Summary**

In `crw-server`, the SSRF allow/deny-list (`crw_core::url_safety`) is enforced only once, against the caller-supplied `url`, before the request is dispatched to a renderer; the CDP-driven JS-rendering tiers (LightPanda — the default JS renderer — and Chrome) then drive the target page via `Page.navigate` and follow every subsequent redirect, JS-triggered navigation, and in-page XHR/fe…

---

## 15. 🟡 High Severity — Gortex: Symlink Following in Indexer File-Walk Allows Out-of-Repo Content Disclosure via search_text

**CVE:** `CVE-2026-87003` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.3% (percentile 27%)
**Reference:** <https://github.com/advisories/GHSA-6vhf-4wcm-2r83>

> ## Summary
An improper link resolution flaw in gortex&#x27;s repository indexer allows a symlinked *file* entry pointing outside the indexed repository root to be silently walked, content-indexed, and later served verbatim — including to a fully out-of-root target — by the `search_text` MCP tool&#x27;s live re-read sink, which never applies the project&#x27;s own `guardSymlinkWithinRepo` confineme…

---

## 16. 🟡 High Severity — OpenLore: Path Traversal in OpenLore Spec-Generation Writer via Unsanitized LLM-Derived domain Field

**CVE:** `CVE-2026-87001` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.2% (percentile 14%)
**Reference:** <https://github.com/advisories/GHSA-5j8x-q7q6-58j5>

> **Summary**: An attacker who controls the content of a repository analyzed by `openlore generate` can cause the OpenSpec spec-generation pipeline to write attacker-influenced Markdown to an arbitrary filesystem path outside the target project, because the `domain` value returned by the Stage-3 LLM extraction call is used verbatim to build a spec&#x27;s output path with no traversal sanitization an…

---

## 17. 🟡 High Severity — async-upnp-client: SSRF via unvalidated service URLs and weak discovery-location validation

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

## 18. 🟡 High Severity — btrfs-backup-ng: Raw-target encryption silently ignored — backups written in plaintext

**CVE:** `CVE-2026-86057` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.1% (percentile 2%)
**Reference:** <https://github.com/advisories/GHSA-vr25-6vrh-869j>

> ### Summary
A raw target (`raw://` / `raw+ssh://`) configured with `encrypt = &quot;gpg&quot;` or `encrypt = &quot;openssl_enc&quot;` was written **unencrypted**. The configuration loader dropped the `encrypt` / `gpg_recipient` / `gpg_keyring` / `openssl_cipher` settings, so the raw endpoint received no encryption method and produced plaintext stream files — with no error or warning.

### Impact
A…

---

## 19. 🟡 High Severity — middleware-if-unless: Route Cache Collision Enables Authentication Middleware Bypass

**CVE:** `CVE-2026-85710` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.7% (percentile 55%)
**Reference:** <https://github.com/advisories/GHSA-qh3v-q696-68m4>

> ### Summary

The `fastHashEndpoints()` function in `middleware-if-unless` v1.6.0 (`index.js:20–34`) computes router cache keys using only the endpoint array&#x27;s length, first element, and last element. Two arrays that share the same length, first, and last endpoints but differ in any middle element produce an identical cache key. When a consuming application calls `auth.unless()` twice under th…

---

## 20. 🟡 High Severity — sdns: CD-bit query poisons shared cache - Bogus records served to validating (CD=0) clients

**CVE:** `CVE-2026-85998` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.3% (percentile 27%)
**My Stack:** `docker`
**Reference:** <https://github.com/advisories/GHSA-g5mh-6738-qgh9>

> ### Summary

A validating sdns instance (dnssec = &quot;on&quot;) does not isolate the DNSSEC validation state of cached data across the CD (Checking Disabled) bit. A single query with CD=1 for a Bogus (validation-failing) name causes sdns to cache the unvalidated answer and then serve it as NOERROR to subsequent CD=0 queries — which, per DNSSEC, must receive SERVFAIL.

The effect is a DNSSEC down…

---

## 21. 🟡 High Severity — sdns: Ghost-domain attack with prefetch after parent delegation withdrawal

**CVE:** `CVE-2026-85997` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.8% (percentile 57%)
**My Stack:** `docker`, `linux`
**Reference:** <https://github.com/advisories/GHSA-mqfw-f48p-2vc8>

> ## Summary

There appears to be a ghost-domain behavior in SDNS when cache prefetch is enabled.

In a local Docker lab, after the parent zone had already withdrawn the delegation for `loop.ghostzone.` and was returning `NXDOMAIN` for descendants, SDNS still refreshed the former child-side `NS` RRset from the old child authoritative server and continued returning positive answers below the withdraw…

---

## 22. 🟡 High Severity — FrontMCP: Transparent JWT Issuer and Audience Validation Bypass in `@frontmcp/auth` and `@frontmcp/sdk`

**CVE:** `CVE-2026-67532` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.4% (percentile 38%)
**Reference:** <https://github.com/advisories/GHSA-hvvp-67p3-j379>

> ### Summary

`verifyTransparentToken()` in `@frontmcp/auth` v1.4.0 extracts the `iss` claim from the unverified JWT payload and appends it to the issuer allowlist passed to `jose`&#x27;s `jwtVerify`. This makes the issuer check a tautology — a token&#x27;s own claimed issuer is always accepted — allowing any token signed by a configured JWKS key to authenticate regardless of its actual issuer. Add…

---

## 23. 🟡 High Severity — deja-vu: Agent config backups can expose credentials and crafted session IDs can alter resume commands

**CVE:** `CVE-2026-85991` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.3% (percentile 30%)
**Reference:** <https://github.com/advisories/GHSA-x885-hr98-9crg>

> ## Summary

Two security weaknesses were found while reviewing deja-vu&#x27;s trust boundaries around agent-config installation and session resume. Both are present in the current v0.12.0 release and in `main` at `0134378914a99f989f14ed8089fa88cc075e4663` (2026-07-18).

1. `deja install` creates long-lived `.bak` copies of agent configuration files with mode `0644`, and creates new agent config fi…

---

## 24. 🟡 High Severity — tinyhttp: Path Traversal in `res.sendFile()` and `res.download()` when `root` option is not specified.

**CVE:** `CVE-2026-85722` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.8% (percentile 58%)
**My Stack:** `node.js`
**Reference:** <https://github.com/advisories/GHSA-6j45-w2wp-gg6g>

> ### Summary
`res.sendFile()` and `res.download()` in `@tinyhttp/send` v2.2.5 fail to check for directory traversal sequences (`../`) when the `root` option is omitted. This allows an attacker to read **any file on the server filesystem** accessible to the Node.js process (including `/etc/passwd`).

### Details
Vulnerable part of the code:
file: `@tinyhttp/send/dist/sendFile.js` (lines 30–37)
```js…

---

## 25. 🟡 High Severity — Braintrust: LiteLLM instrumentation may record provider credentials in Braintrust trace metadata

**CVE:** `CVE-2026-85276` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.4% (percentile 36%)
**My Stack:** `aws`, `python`
**Reference:** <https://github.com/advisories/GHSA-xwg7-7579-vg67>

> ### Impact

An implementation bug in Braintrust-maintained LiteLLM instrumentation caused most keyword arguments passed directly to instrumented LiteLLM calls to be included in Braintrust span metadata.

This could include provider credentials and cloud secrets such as:

- `api_key`
- authorization and API-key headers
- Azure authentication tokens
- AWS access keys, secret keys, and session tokens…

---

## 26. 🟡 High Severity — Braintrust: Claude Agent SDK instrumentation may record API keys in Braintrust trace metadata

**CVE:** `CVE-2026-85273` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.4% (percentile 35%)
**My Stack:** `node.js`
**Reference:** <https://github.com/advisories/GHSA-h8xp-g5cq-35xw>

> ### Impact

An implementation bug in Braintrust-maintained Claude Agent SDK instrumentation caused API keys passed directly through `query({ options: { apiKey } })` to be included in Braintrust span metadata. This was not the result of a supply chain attack or a compromise of the npm package, build, or publishing process.

The affected API keys were transmitted to Braintrust and stored in customer…

---

## 27. 🟡 High Severity — Kubeflow Model Registry allows cross-tenant access through an overly broad Istio authorization policy

**CVE:** `CVE-2026-63631` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.8% (percentile 59%)
**Reference:** <https://github.com/advisories/GHSA-r7g8-78wq-m666>

> ## Summary

The Kubeflow Model Registry core REST server performs no authentication or authorization of its own. It never reads the caller identity; the only Authorization reference anywhere in the server is a CORS allowlist. Tenancy is meant to be enforced by deploying one Model Registry per profile namespace and by the Istio AuthorizationPolicy shipped in options/istio. That policy contains a ru…

---

## 28. 🟡 High Severity — Holocron: Remote code execution via git ext:: transport in a crafted webhook clone URL (holocron-sync --webhook)

**CVE:** `CVE-2026-81512` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 1.6% (percentile 77%)
**My Stack:** `docker`
**Reference:** <https://github.com/advisories/GHSA-82ww-mx23-fmq6>

> ## Impact

The webhook listener passes the push event&#x27;s repository.clone_url unsanitized into git clone (sync_one_repo → _ensure_local_mirror in src/holocron/mirror.py). Because the value is not restricted to an http(s) URL, a clone_url using git&#x27;s ext:: transport — e.g. ext::sh -c &quot;id&quot; — causes git to execute an arbitrary command on the host. In affected versions the Docker im…

---

## 29. 🟡 High Severity — Holocron: Path traversal / arbitrary file write via a crafted webhook repository name (holocron-sync --webhook)

**CVE:** `CVE-2026-81513` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 1.6% (percentile 78%)
**Reference:** <https://github.com/advisories/GHSA-wwxm-35r5-c6vw>

> ## Impact
repository.name is used as a filesystem path component (os.path.join(storage, f&quot;{name}.git&quot;) in src/holocron/mirror.py) with no validation. A crafted name containing ../ or an absolute path escapes the configured storage directory, causing git to write a mirror (and optional sidecar checkout of attacker-controlled repository content) to an attacker-chosen location. Writing cont…

---

## 30. 🟡 High Severity — Spiral Framework: Session id path traversal in spiral/session leading to arbitrary file write

**CVE:** `CVE-2026-77402` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 1.2% (percentile 68%)
**Reference:** <https://github.com/advisories/GHSA-c84m-p8px-4wpx>

> ## Impact

The HTTP session component takes the session id straight from the client-supplied `sid` cookie. The id validator `Session::validID()` was inert because it compared the result of `preg_match()` with `!== false`: `preg_match()` returns `1` on match, `0` on no match and `false` only on an engine error, so the allowlist accepted **every** string, including one containing path separators and…

---

## 31. 🟡 High Severity — Kargo: Privilege escalation via Generic Resource Creation API Endpoints

**CVE:** `CVE-2026-77624` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.9% (percentile 61%)
**My Stack:** `kubernetes`
**Reference:** <https://github.com/advisories/GHSA-xx8h-gw9m-m95p>

> ## Summary

GHSA-wp4p-hr79-q4g8 fixed a privilege-escalation flaw in Kargo&#x27;s project-scoped RBAC API by adding a per-request check that verifies a requester already holds every permission they confer. That check lives in Kargo&#x27;s dedicated Role-management layer. It is **not** reached by Kargo&#x27;s generic resource endpoints -- `POST`/`PUT /v1beta1/resources` (backing `kargo create -f` a…

---

## 32. 🟡 High Severity — Kargo: Missing Authorization Vulnerability in Generic Resource Creation API Endpoints

**CVE:** `CVE-2026-77623` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.9% (percentile 62%)
**My Stack:** `kubernetes`
**Reference:** <https://github.com/advisories/GHSA-f72x-6fm6-94rq>

> ## Summary

Kargo&#x27;s authorization model includes a `promote` verb -- a non-standard Kubernetes [&quot;dolphin verb&quot;](https://www.aquasec.com/blog/kubernetes-verbs/) -- that controls which `Stage`s a user may promote `Freight` to. It exists to grant promotion access on a per-`Stage` basis: standard `create` permission on `Promotion` resources is namespace- (Project-) wide, so the `promote…

---

## 33. 🟡 High Severity — Kanban: Command Execution via `runCommand` API is possible through DNS Rebinding

**CVE:** `CVE-2026-62678` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.4% (percentile 31%)
**Reference:** <https://github.com/advisories/GHSA-33x2-jv8j-4cxv>

> ### Summary
The `runCommand` tRPC endpoint executes arbitrary shell commands with `shell: true`. The server does not validate the `Host` header, making it vulnerable to DNS rebinding. Using DNS rebinding, a remote attacker with zero access can reach this endpoint. Requires tricking the user into visiting a URL. The root cause for this issue is the server exposes a shell execution endpoint on local…

---

## 34. 🟡 High Severity — DevGuard: Cross-tenant write to vulnerability events: missing object-level authorization on dependency-vuln event creation

**CVE:** `CVE-2026-77562` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.6% (percentile 50%)
**Reference:** <https://github.com/advisories/GHSA-2r59-v6hw-47v8>

> ### Impact

The endpoint that creates vulnerability events (status changes and comments) does not
verify that the targeted vulnerability belongs to the asset in the request path, and the
route is missing the object-level role check that all comparable mutating routes enforce.

```
POST /organizations/{org}/projects/{project}/assets/{asset}/refs/{ref}/dependency-vulns/{dependencyVulnID}
```


Root …

---

## 35. 🟡 High Severity — DevGuard: Path traversal in in-toto supply-chain link upload allows authenticated project members to write arbitrary files on the DevGuard server

**CVE:** `CVE-2026-63480` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 1.0% (percentile 65%)
**Reference:** <https://github.com/advisories/GHSA-55x7-cxhh-m8j3>

> ### Summary
 
The in-toto supply-chain attestation endpoint accepts a free-form `filename` field that is stored verbatim and later used to write files to disk without sanitization, enabling any authenticated project member to write attacker-controlled bytes to an arbitrary path writable by the DevGuard process.
 
**Endpoint:**
````
POST /api/v1/organizations/{org}/projects/{project}/assets/{asset}…

---

## 36. 🟡 High Severity — Microsoft Security Advisory CVE-2026-133290 - ASP.NET Core Elevation of Privilege Vulnerability

**CVE:** `CVE-2026-133290` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-11
**EPSS:** 0.4% (percentile 40%)
**My Stack:** `linux`
**Reference:** <https://github.com/advisories/GHSA-h75v-rcgg-854x>

> ## Executive summary

Microsoft is releasing this security advisory to provide information about a vulnerability in ASP.NET Core. This advisory provides guidance on updating affected applications and components.

On Linux, Negotiate authentication can fail to bind LDAP security identifiers to the authenticated Kerberos principal, allowing an authenticated attacker to elevate privileges.

## Announ…

---

## 37. 🟡 High Severity — MongoDB Node.js Driver: OIDC ENVIRONMENT confusion bypasses ALLOWED_HOSTS and leaks human-callback bearer tokens

**CVE:** `CVE-2026-126835` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-10
**EPSS:** 0.4% (percentile 31%)
**My Stack:** `node.js`, `jira`
**Reference:** <https://github.com/advisories/GHSA-c5cf-gf4q-92vj>

> ### Impact

Node.js applications that accept connection strings from less trusted sources (e.g., the user) may share bearer tokens with the domain specified in the connection string, even if that domain is not allowed to receive these tokens.

When constructing a `MongoClient`, a Node.js application may provide both an `OIDC_CALLBACK` (or `OIDC_HUMAN_CALLBACK`) and an `ENVIRONMENT`. In the situati…

---
