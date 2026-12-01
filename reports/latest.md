# Zero Day Pulse

> **Generated:** 2026-12-01 08:00 UTC &nbsp;|&nbsp; **Total:** 29 &nbsp;|&nbsp; 🔴 KEV: 2 &nbsp;|&nbsp; 📈 High EPSS: 1 &nbsp;|&nbsp; 🟠 Zero-Day: 2 &nbsp;|&nbsp; 🟡 High: 25 &nbsp;|&nbsp; 🎯 My Stack: 5 &nbsp;|&nbsp; ✨ Enriched: 0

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

## ⚡ Changed since last run (4)

- 🎯 New My Stack hit: CVE-2026-134019 [python] — PyTables: Remote code execution via auto-unpickled HDF5 attributes <https://github.com/advisories/GHSA-3r7g-mq96-7hhc>
- 🎯 New My Stack hit: CVE-2026-137182 [nginx] — Tinyauth: Nginx authentication bypass via spoofed X-Original-URL header <https://github.com/advisories/GHSA-vx8c-f5hh-c8pf>
- 🎯 New My Stack hit: CVE-2026-137199 [node.js, windows] — cross-spawn: Command injection on Windows when spawning batch files <https://github.com/advisories/GHSA-ghv9-86vm-4v8m>
- 🎯 New My Stack hit: CVE-2026-94597 [nginx] — NukeViet CMS: Remote Code Execution via image-upload bypass chain (PHP short-tag detection bypass + double-extension filename) <https://github.com/advisories/GHSA-2cvj-x8hg-6wcq>

---

## 🎯 My Stack Highlights

- 🟡 High Severity — Vulnerabilities in nginx Affecting Cisco Products: November 2026 — `CVE-2026-113425`, `CVE-2026-121810`, `CVE-2026-123007`, `CVE-2026-123633`, `CVE-2026-123634` — EPSS 46% — `nginx`
- 🟡 High Severity — PyTables: Remote code execution via auto-unpickled HDF5 attributes — `CVE-2026-134019` — EPSS 1% — `python`
- 🟡 High Severity — NukeViet CMS: Remote Code Execution via image-upload bypass chain (PHP short-tag detection bypass + double-extension filename) — `CVE-2026-94597` — EPSS 1% — `nginx`
- 🟡 High Severity — cross-spawn: Command injection on Windows when spawning batch files — `CVE-2026-137199` — EPSS n/a — `node.js`, `windows`
- 🟡 High Severity — Tinyauth: Nginx authentication bypass via spoofed X-Original-URL header — `CVE-2026-137182` — EPSS n/a — `nginx`

---

## 1. 🔴 CISA KEV — Hackers Exploit Rejetto HFS to Target Check Point Servers as CISA Flags Two Flaws

**CVE:** `CVE-2026-61500` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 2.3% (percentile 84%)
**KEV:** in catalog, due 2026-12-03
**Reference:** <https://thehackernews.com/2026/12/hackers-exploit-rejetto-hfs-to-target.html>

> The U.S. Cybersecurity and Infrastructure Security Agency (CISA) on Monday added two security flaws impacting Rejetto HTTP File Server (HFS) and TYPO3 to its Known Exploited Vulnerabilities (KEV) catalog, citing evidence of active exploitation.

The vulnerabilities are listed below -


  CVE-2026-61500 (CVSS v4 score: 9.3) - A use of cryptographically weak pseudo-random number generator

---

## 2. 🔴 CISA KEV — 30th November – Threat Intelligence Report

**CVE:** `CVE-2026-76466` | `CVE-2026-123903` | `CVE-2026-120705` | `CVE-2026-129243` | `CVE-2026-134624` &nbsp;|&nbsp; **Source:** Check Point Research &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 9.2% (percentile 96%)
**KEV:** in catalog, due 2026-11-23
**Reference:** <https://research.checkpoint.com/2026/30th-november-threat-intelligence-report/>

> For the latest discoveries in cyber research for the week of 30th November, please download our Threat Intelligence Bulletin. TOP ATTACKS AND BREACHES The US Air Force’s computing platform has been breached by attackers who reportedly exploited an undisclosed software vulnerability. The incident disrupted application migrations and software updates, potentially exposing sensitive military, personn…

---

## 3. 🟠 Zero-Day — NukeViet CMS: Authenticated path traversal to arbitrary file write via S/MIME certificate CN in SMTP settings

**CVE:** `CVE-2026-94563` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 0.4% (percentile 29%)
**Reference:** <https://github.com/advisories/GHSA-j79f-jrwm-2f2h>

> ## Summary
When an authenticated non-super administrator (settings-module admin) adds an S/MIME signing certificate via the `smimeadd` handler (`admin/settings/smtp.php:220-296`), the on-disk output filename is derived **entirely from the certificate&#x27;s X.509 Subject CN** with only `str_replace(&#x27;@&#x27;,&#x27;__&#x27;)` applied. Because an X.509 CN may legally contain `/` and `..`, an att…

---

## 4. 🟠 Zero-Day — Securing the Agentic Endpoint: Wiz Workstation Sensor Enters Public Preview

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Wiz Research &nbsp;|&nbsp; **Published:** 2026-11-30
**Reference:** <https://www.wiz.io/blog/wiz-workstation-sensor-public-preview>

> Map workstation-to-cloud blast radius, catch rogue coding agents drifting from user intent, and stop malicious packages before they lead to  cloud breaches.

---

## 5. 🟡 High Severity — Hackers Target Critical WP Rocket Flaw Allowing Unauthenticated Remote Code Execution

**CVE:** `CVE-2026-125812` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 1.3% (percentile 71%)
**Reference:** <https://thehackernews.com/2026/12/hackers-target-critical-wp-rocket-flaw.html>

> Threat actors are actively exploiting a newly patched critical security flaw in the WP Rocket caching plugin for WordPress.

The vulnerability, tracked as CVE-2026-125812, is rated 9.8 on the CVSS scoring system. It affects all versions of the plugin prior to version 3.24.2, which was released on November 19, 2026. According to WP Rocket&#x27;s website, the premium caching plugin is used by more

---

## 6. 🟡 High Severity — cross-spawn: Command injection on Windows when spawning batch files

**CVE:** `CVE-2026-137199` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**My Stack:** `node.js`, `windows`
**Reference:** <https://github.com/advisories/GHSA-ghv9-86vm-4v8m>

> ### Impact

On Windows, `cross-spawn` runs commands that aren&#x27;t executables (`.exe` or `.com`), such as batch files (`.bat` or `.cmd`), through `cmd.exe`, and escapes the command and its arguments for it.

A batch file that forwards its arguments, e.g. with `%*`, makes `cmd.exe` parse them a second time. `cross-spawn` only accounted for that second parse when the batch file was an npm cmd-shi…

---

## 7. 🟡 High Severity — Vite+: Shell Command Injection via an Unvalidated Registry Version String

**CVE:** `CVE-2026-137190` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**Reference:** <https://github.com/advisories/GHSA-p79r-mf8q-r78h>

> ## Summary

`vp env use` changes the active runtime for the current terminal by printing shell statements that a wrapper in the user&#x27;s profile evaluates, so anything in that output is shell code. With no project file selecting a version, Vite+ asks the registry for the latest one, the registry comes from an `.npmrc` inside the project directory, and the reply is interpolated into an export st…

---

## 8. 🟡 High Severity — PinePaper MCP: Server-side request forgery in URL fetching

**CVE:** `CVE-2026-137188` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**Reference:** <https://github.com/advisories/GHSA-r32g-3hfv-h4jj>

> ### Summary

In @pinepaper.studio/mcp-server 1.6.13 through 1.6.21, tools that fetch a URL taken from their arguments did so from the MCP server process without checking the destination. Internal, loopback and link-local addresses were not refused, redirects were followed without re-checking each hop, and the NAT64 local-use prefix `64:ff9b:1::/48` was not treated as internal. Content from those a…

---

## 9. 🟡 High Severity — @zereight/mcp-gitlab gitlab_api_request: Project allowlist is silently skipped for any GitLab API path that has no parseable project ID

**CVE:** `CVE-2026-137187` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**Reference:** <https://github.com/advisories/GHSA-5xhm-p3jx-2fmc>

> gitlab_api_request (tools/gitlab-api-request.ts) is gated by an operator-configured per-project allowlist (allowedProjectIds) intended to restrict which GitLab projects this MCP server&#x27;s caller can reach via arbitrary /api/v4 paths.

assertProjectAllowlist (tools/gitlab-api-request.ts:184-204) calls readProjectIdFromApiRelativePath(relativePath) to extract a project ID from the request path, …

---

## 10. 🟡 High Severity — codebase-memory-mcp: git option injection through base_branch in detect_changes allows writing a file outside the project

**CVE:** `CVE-2026-114496` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.2% (percentile 5%)
**Reference:** <https://github.com/advisories/GHSA-2vj2-hwgx-6f23>

> ### Summary

Before 0.9.0 the `base_branch` argument of the `detect_changes` tool was checked for shell metacharacters but not for a leading dash. The value was placed in the revision position of a `git diff` invocation, so a value shaped like a git option was honoured by git. An option such as `--output=&lt;path&gt;` made git write its diff to a caller-chosen file.

### Impact

A caller of detect…

---

## 11. 🟡 High Severity — codebase-memory-mcp: Heap buffer overflow on artifact import via int-truncated decompression capacity

**CVE:** `CVE-2026-114495` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.2% (percentile 5%)
**Reference:** <https://github.com/advisories/GHSA-8xwq-xv2x-853r>

> ### Summary

When a repository contains a `.codebase-memory/` artifact, indexing it imports the artifact automatically. Before 0.9.0 the decompression buffer was allocated with the 64-bit `original_size` from the attacker-controlled `artifact.json`, but the capacity handed to the Zstandard decompressor was truncated to `int`. A size with bit 31 set became negative, was sign-extended back to a huge…

---

## 12. 🟡 High Severity — codebase-memory-mcp: Stack out-of-bounds write in query_graph via a RETURN or WITH clause with more than 32 items

**CVE:** `CVE-2026-114494` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.2% (percentile 4%)
**Reference:** <https://github.com/advisories/GHSA-vpgh-g3jg-ggx9>

> ### Summary

Before 0.9.0 the Cypher parser did not bound the number of projection items in a `RETURN` or `WITH` clause, while the projection executors indexed fixed 32-element stack arrays with a loop bounded by the parsed count. A query with more than 32 projection items written through the `query_graph` tool wrote past those arrays. A related path read uninitialized stack slots when building re…

---

## 13. 🟡 High Severity — PyTables: Remote code execution via auto-unpickled HDF5 attributes

**CVE:** `CVE-2026-134019` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 0.9% (percentile 56%)
**My Stack:** `python`
**Reference:** <https://github.com/advisories/GHSA-3r7g-mq96-7hhc>

> ### Summary
PyTables stores non-primitive Python objects as pickled HDF5 attributes and, on read, auto-unpickles them using a heuristic (a `numpy.bytes_` scalar whose value ends in `b&#x27;.&#x27;` is treated as a pickle) with no allowlist and no safe unpickler. As a result, merely opening a malicious `.h5` file and reading a metadata attribute can execute attacker-controlled code. HDF5 is widely …

---

## 14. 🟡 High Severity — Vulnerability in Oracle OpenJDK (Java4Shell) Affecting Cisco Products: November 2026

**CVE:** `CVE-2026-114938` &nbsp;|&nbsp; **Source:** Cisco Security Advisories (PSIRT) &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 72.5% (percentile 100%)
**Reference:** <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerability%20in%20Oracle%20OpenJDK%20(Java4Shell)%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>

> On November 17, 2026, Oracle announced the availability of fixes for a vulnerability in OpenJDK that could lead to remote code execution identified by CVE-2026-114938. The vulnerability affects OpenJDK Java 17.0.6 and later on x86-64 platforms when processing Base64 encoded content. For more information, see the Oracle Critical Security Patch Update Advisory - November 2026 and the OpenJDK Vulnera…

---

## 15. 🟡 High Severity — NukeViet CMS: Remote Code Execution via image-upload bypass chain (PHP short-tag detection bypass + double-extension filename)

**CVE:** `CVE-2026-94597` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 0.8% (percentile 53%)
**My Stack:** `nginx`
**Reference:** <https://github.com/advisories/GHSA-2cvj-x8hg-6wcq>

> ### Impact

This is a Remote Code Execution (RCE) vulnerability (`CWE-434`) reachable through NukeViet&#x27;s file-upload pipeline (`NukeViet\Files\Upload::save_file()`).
The pipeline is used by the admin uploader and by user-facing endpoints: avatar, banner, and comment attachments (when enabled).

An attacker uploads a valid image (for example a GIF) with PHP code appended after the image data -…

---

## 16. 🟡 High Severity — TastyIgniter: Unrestricted outbound URL fetch in Media::addFromUrl() is a latent SSRF gadget

**CVE:** `CVE-2026-134024` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 0.5% (percentile 32%)
**Reference:** <https://github.com/advisories/GHSA-rfq9-vxwf-vmg8>

> ### Summary
The framework-level media-attachment helper `Media::addFromUrl()` performs an outbound HTTP GET against a caller-supplied URL with no host/scheme validation — no protection against loopback, link-local/cloud-metadata, or private-network targets. No shipped feature in the current codebase currently calls this method, so there is no live attack path today, but any future first-party or m…

---

## 17. 🟡 High Severity — TastyIgniter: Password-reset request endpoint leaks account existence via response-time side channel

**CVE:** `CVE-2026-134022` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 0.4% (percentile 23%)
**Reference:** <https://github.com/advisories/GHSA-w5x6-r6v9-m8mg>

> ### Summary
While the &quot;forgot password&quot; endpoint returns an identical response body regardless of whether an account exists, it performs measurably more work (a database write plus sending an email) on the &quot;account exists&quot; path than on the &quot;no such account&quot; path, allowing account enumeration via response timing under a real mail configuration.

### Details
`onRequestR…

---

## 18. 🟡 High Severity — Jupyter MCP Server: Host-header spoof bypasses the CVE-2026-77359/GHSA-9x8x-crjq-g64h fix

**CVE:** `CVE-2026-137189` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**Reference:** <https://github.com/advisories/GHSA-f8rf-rcrx-h6r9>

> ## Summary

The fix for CVE-2026-77359/CVE-2026-77318 (GHSA-9x8x-crjq-g64h) added a middleware that checks whether `request.url.hostname` is `localhost`/`127.0.0.1`/`::1` before allowing access to the `/api/connect`, `/api/stop`, and `/api/healthz` management routes. That check reads Starlette&#x27;s parsed URL, which is built from the client-supplied `Host` header whenever one is present - not fr…

---

## 19. 🟡 High Severity — NukeViet CMS: Remote Code Execution via unrestricted custom field validation callback in the `users` module

**CVE:** `CVE-2026-94562` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 1.0% (percentile 63%)
**Reference:** <https://github.com/advisories/GHSA-hjxg-4v29-j33c>

> ### Impact

_What kind of vulnerability is it? Who is impacted?_

The `users` module lets an administrator define custom profile fields. When a field uses the `callback` validation type, the supplied function name (`func_callback`) was accepted after only a `function_exists()` check — with **no allow-list and no restriction on which functions may be used**.

As a result, a function such as `system…

---

## 20. 🟡 High Severity — NukeViet: Pre-authentication SSRF via incomplete X-Forwarded-Host fix

**CVE:** `CVE-2026-94561` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 0.6% (percentile 40%)
**Reference:** <https://github.com/advisories/GHSA-8xch-674f-grqr>

> ## Summary

NukeViet 4.6.00 remains vulnerable to pre-authentication SSRF despite the fix for CVE-2026-55372 / GHSA-4chg-4752-w88r.

The fix validates the host derived from `X-Forwarded-Host`, but NukeViet separately retains the ordinary `Host` header as `NV_SERVER_NAME`. During server-information cache initialization, `set_ini_file()` constructs a cURL URL from this unvalidated value and sends th…

---

## 21. 🟡 High Severity — mcp-ssh-manager: Remote code execution (RCE) via command injection in the backup subsystem

**CVE:** `CVE-2026-129995` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 1.2% (percentile 69%)
**Reference:** <https://github.com/advisories/GHSA-qwwm-vrm9-4mw8>

> ## Summary

`src/backup-manager.js` builds shell command strings for the `ssh_backup_*` tools by concatenating **caller-controlled tool arguments** (`database`, `dbUser`, `dbPassword`, `dbHost`, `backupDir`, `paths`, `exclude`, …) directly into the string with **no shell escaping**. The resulting string is passed to `ssh.execCommand()`, which runs it through the remote server&#x27;s login shell. A…

---

## 22. 🟡 High Severity — isomorphic-git: Arbitrary File Write via Symlink

**CVE:** `CVE-2026-86017` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 0.6% (percentile 42%)
**Reference:** <https://github.com/advisories/GHSA-pvh8-4vwp-j58p>

> ### Summary
There is an **arbitrary file write vulnerability** in `isomorphic-git` (verified on `v1.38.7`). When applying tree changes during `git cherry-pick`, the helper `applyTreeChanges` materializes files by joining the worktree root with the entry path and writing the blob contents, but it never checks whether any leading path component is a symbolic link. An attacker who can cause a victim …

---

## 23. 🟡 High Severity — NukeViet CMS: PHP Object Injection to RCE in extension store via unverified HTTP response

**CVE:** `CVE-2026-61832` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 0.6% (percentile 43%)
**Reference:** <https://github.com/advisories/GHSA-9xfw-vx6g-wpmm>

> ### Impact

**PHP Object Injection leading to Remote Code Execution (RCE).**

The extension/store management handlers deserialize an HTTP response body with an unrestricted `unserialize()` (no `allowed_classes` restriction), while the bundled HTTP client disables TLS certificate verification by default. Because the certificate of the remote endpoint is not validated, a network / man-in-the-middle …

---

## 24. 🟡 High Severity — Vulnerabilities in nginx Affecting Cisco Products: November 2026

**CVE:** `CVE-2026-113425` | `CVE-2026-121810` | `CVE-2026-123007` | `CVE-2026-123633` | `CVE-2026-123634` &nbsp;|&nbsp; **Source:** Cisco Security Advisories (PSIRT) &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 46.1% (percentile 99%)
**My Stack:** `nginx`
**Reference:** <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerabilities%20in%20nginx%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>

> On November 18, 2026, nginx announced the availability of a fix for multiple critical vulnerabilities in nginx that could lead to remote code execution. These vulnerabilities affect nginx releases 1.9.5 through 1.31.8 and is fixed in releases 1.31.9 (mainline) and 1.30.7 (stable). These vulnerabilities were identified by the following CVEs: CVE-2026-113425: NGINX ngx_mail_proxy_module vulnerabilit…

---

## 25. 🟡 High Severity — mcp-ssh-manager: Command injection in database helpers (ssh_db_list / ssh_db_dump / ssh_db_import)

**CVE:** `CVE-2026-77383` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 0.7% (percentile 50%)
**Reference:** <https://github.com/advisories/GHSA-4jx9-2fwj-pg4j>

> ### Impact

Every `ssh_db_*` tool argument — `database`, `table`, `collection`, output/input file paths, and the `user` / `host` / `port` / `password` connection fields — arrives from tool-call parameters and was interpolated directly into a **shell-evaluated** command string in `src/database-manager.js`. A caller able to invoke a database tool with a crafted value (`$(...)`, backticks, `; cmd`, `…

---

## 26. 🟡 High Severity — http4s: Ember Server Accepts Duplicate Content-Length Headers

**CVE:** `CVE-2026-69217` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 0.5% (percentile 36%)
**Reference:** <https://github.com/advisories/GHSA-p83c-4wj9-p6w9>

> Ember&#x27;s HTTP/1.1 parser accepts a request that carries two `Content-Length` headers with differing values, accepting the latter value.  [RFC 9112 §6.3](https://www.rfc-editor.org/info/rfc9112/#section-6.3-2.5) requires a recipient to respond `400` (Bad Request) and close the connection. 

When an Ember server is deployed behind a intermediary that frames on a different occurrence of the heade…

---

## 27. 🟡 High Severity — Tinyauth: Nginx authentication bypass via spoofed X-Original-URL header

**CVE:** `CVE-2026-137182` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**My Stack:** `nginx`
**Reference:** <https://github.com/advisories/GHSA-vx8c-f5hh-c8pf>

> **Summary**

Tinyauth&#x27;s Nginx forward-auth endpoint trusts the client-supplied `X-Original-URL` header when determining which application&#x27;s access controls to enforce. This allows an attacker to bypass authentication by referencing another application&#x27;s public path or bypass application-specific access restrictions by referencing an application they are authorized to access.

**Who …

---

## 28. 🟡 High Severity — node-opcua-client is vulnerable to prototype pollution via fieldsToJson()

**CVE:** `CVE-2026-69200` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 0.3% (percentile 21%)
**Reference:** <https://github.com/advisories/GHSA-cv5q-7543-48q4>

> ### Summary

A Prototype Pollution vulnerability exists in `node-opcua-client@2.144.0` due to an unsafe internal implementation of the `fieldsToJson()` function, which allows attackers to inject malicious properties into the global prototype chain via unsanitized field names.

Although [CVE-2024-57086](https://nvd.nist.gov/vuln/detail/CVE-2024-57086) addressed this issue in the `node-opcua-alarm-c…

---

## 29. 🟡 High Severity — CVE-2026-125958: N-able N-central Privilege Escalation via Unsigned Upgrade Packages

**CVE:** `CVE-2026-125958` | `CVE-2026-86206` | `CVE-2026-86207` | `CVE-2026-129271` &nbsp;|&nbsp; **Source:** Rapid7 Blog &nbsp;|&nbsp; **Published:** 2026-11-30
**EPSS:** 1.3% (percentile 70%)
**Reference:** <https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages>

> Overview Earlier this year Rapid7 Intelligence conducted research into N-able N-central and developed an unauthenticated RCE exploitation chain that was disclosed to N-able in late August. The exploit chain consisted of three vulnerabilities that allowed a remote unauthenticated attacker to execute arbitrary code with root privileges on the underlying OS. N-able and Rapid7 disclosed the first two …

---
