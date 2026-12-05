# Zero Day Pulse

> **Generated:** 2026-12-05 04:57 UTC &nbsp;|&nbsp; **Total:** 24 &nbsp;|&nbsp; 🔴 KEV: 0 &nbsp;|&nbsp; 📈 High EPSS: 1 &nbsp;|&nbsp; 🟠 Zero-Day: 4 &nbsp;|&nbsp; 🟡 High: 20 &nbsp;|&nbsp; 🎯 My Stack: 8 &nbsp;|&nbsp; ✨ Enriched: 0

---

## 🏁 Beat KEV

**Last 30 days**  
- All: collecting data since 2026-11-18 — Counted 4 · Earlier 0 · Same day/late 0 · Missed 4
- Edge devices: collecting data since 2026-11-18 — Counted 0 · Earlier 0 · Same day/late 0 · Missed 0
- Excluded: 28 warm-up, 0 old CVEs

**Last 90 days**  
- All: collecting data since 2026-11-18 — Counted 4 · Earlier 0 · Same day/late 0 · Missed 4
- Edge devices: collecting data since 2026-11-18 — Counted 0 · Earlier 0 · Same day/late 0 · Missed 0
- Excluded: 28 warm-up, 0 old CVEs

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

## ⚡ Changed since last run (7)

- 🎯 New My Stack hit: CVE-2026-141548 [docker, linux, python] — pymonocypher: argon2i_32 can overflow the heap on 32-bit builds when nb_blocks &gt;= 2**22 (work area size wraps) <https://github.com/advisories/GHSA-q7gf-2v9f-xq2p>
- 🎯 New My Stack hit: CVE-2026-145237 [kubernetes] — Istio: Cross-cluster secret disclosure via spoofed CLUSTER_ID in multicluster istiod <https://github.com/advisories/GHSA-gf6w-6mxv-5fj4>
- 🎯 New My Stack hit: CVE-2026-145366 [kubernetes] — Istio: Workload identity impersonation via a mis-encoded SAN when using an external certificate signer <https://github.com/advisories/GHSA-jjv7-h974-mjch>
- 🎯 New My Stack hit: CVE-2026-145368 [kubernetes] — Istio: istiod crash (DoS) on an xDS NACK for an unsubscribed resource type <https://github.com/advisories/GHSA-r567-vfff-9c27>
- 🎯 New My Stack hit: CVE-2026-145369 [kubernetes] — Istio Gateway can bypass strict gateway merging via internal annotations <https://github.com/advisories/GHSA-94hp-7c48-x2x3>
- 🎯 New My Stack hit: CVE-2026-145372 [kubernetes] — istiod crash-loop (DoS) via the gateway-name pod label when Gateway API is disabled <https://github.com/advisories/GHSA-vwc3-94w5-r373>
- 🎯 New My Stack hit: CVE-2026-68548 [windows] — Algernon: Authorization bypass on case-insensitive filesystems <https://github.com/advisories/GHSA-vm84-8c4p-64hx>

---

## 🎯 My Stack Highlights

- 🟡 High Severity — cross-spawn: Command injection on Windows when the command is not a plain program name or path — `CVE-2026-137197` — EPSS 1% — `windows`
- 🟡 High Severity — Algernon: Authorization bypass on case-insensitive filesystems — `CVE-2026-68548` — EPSS 1% — `windows`
- 🟡 High Severity — pymonocypher: argon2i_32 can overflow the heap on 32-bit builds when nb_blocks &gt;= 2**22 (work area size wraps) — `CVE-2026-141548` — EPSS <1% — `docker`, `linux`, `python`
- 🟡 High Severity — Istio: Workload identity impersonation via a mis-encoded SAN when using an external certificate signer — `CVE-2026-145366` — EPSS n/a — `kubernetes`
- 🟡 High Severity — Istio: istiod crash (DoS) on an xDS NACK for an unsubscribed resource type — `CVE-2026-145368` — EPSS n/a — `kubernetes`
- 🟡 High Severity — istiod crash-loop (DoS) via the gateway-name pod label when Gateway API is disabled — `CVE-2026-145372` — EPSS n/a — `kubernetes`
- 🟡 High Severity — Istio Gateway can bypass strict gateway merging via internal annotations — `CVE-2026-145369` — EPSS n/a — `kubernetes`
- 🟡 High Severity — Istio: Cross-cluster secret disclosure via spoofed CLUSTER_ID in multicluster istiod — `CVE-2026-145237` — EPSS n/a — `kubernetes`

---

## 1. 🟠 Zero-Day — Hackers now exploiting critical Veeam flaws patched in August

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-04
**Reference:** <https://www.bleepingcomputer.com/news/security/hackers-now-exploiting-critical-veeam-flaws-patched-in-august/>

> Two critical-severity Veeam vulnerabilities patched in August are now being actively exploited in attacks, according to the Canadian Centre for Cyber Security. [...]

---

## 2. 🟠 Zero-Day — Another Acronis Backup Plugin Zero-Day Exploited in Attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-04
**Reference:** <https://www.securityweek.com/another-acronis-backup-plugin-zero-day-exploited-in-attacks/>

> A high-severity improper authorization flaw in the plugin could lead to sensitive information disclosure. The post Another Acronis Backup Plugin Zero-Day Exploited in Attacks appeared first on SecurityWeek .

---

## 3. 🟠 Zero-Day — Hackers exploit new Acronis Backup vulnerability in the wild

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-04
**Reference:** <https://www.bleepingcomputer.com/news/security/acronis-warns-of-new-backup-plugin-flaw-exploited-in-attacks/>

> Acronis has released hotfixes for an actively exploited vulnerability in its cPanel, WebHost Manager (WHM), and Plesk backup extension. [...]

---

## 4. 🟠 Zero-Day — New Unpatched Zimbra Flaw Lets Hackers Keep Mailbox Access Even After Password Resets

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-04
**Reference:** <https://thehackernews.com/2026/12/new-unpatched-zimbra-flaw-lets-hackers.html>

> An attacker who takes over a mailbox in Zimbra Collaboration Suite, a self-hosted email and calendar platform, can quietly retain access after the owner changes their password, cybersecurity company Rapid7 said on Wednesday.

The technique is one of nine vulnerabilities detailed in the report, five of which it lists as having no public fix.

Zimbra released version 10.1.22 the same day, but the

---

## 5. 🟡 High Severity — Istio: Workload identity impersonation via a mis-encoded SAN when using an external certificate signer

**CVE:** `CVE-2026-145366` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**My Stack:** `kubernetes`
**Reference:** <https://github.com/advisories/GHSA-jjv7-h974-mjch>

> ### Summary

A URI SAN is a context-specific, primitive GeneralName with tag number 6 (identifier octet `0x86`). `ExtractIDsFromSAN` ([san.go](https://github.com/istio/istio/blob/1.32.0/security/pkg/pki/util/san.go#L149-L194)) matched on the tag number alone, ignoring the ASN.1 class and the constructed bit, and an unmapped tag fell through to a DNS identity. So an entry in another class with tag …

---

## 6. 🟡 High Severity — Istio: istiod crash (DoS) on an xDS NACK for an unsubscribed resource type

**CVE:** `CVE-2026-145368` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**My Stack:** `kubernetes`
**Reference:** <https://github.com/advisories/GHSA-r567-vfff-9c27>

> ### Summary

A discovery request with error_detail set (an xDS NACK) for a resource type the stream never subscribed to makes istiod dereference a nil pointer and exit. Both the state-of-the-world and delta ADS paths are affected. The plaintext xDS port 15010 requires no authentication, so any workload that can reach istiod can crash the control plane, and repeating the request keeps it down.

###…

---

## 7. 🟡 High Severity — istiod crash-loop (DoS) via the gateway-name pod label when Gateway API is disabled

**CVE:** `CVE-2026-145372` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**My Stack:** `kubernetes`
**Reference:** <https://github.com/advisories/GHSA-vwc3-94w5-r373>

> ### Summary

When Kubernetes Gateway API support is disabled (`PILOT_ENABLE_GATEWAY_API=false`), istiod can be made to panic with a nil pointer dereference through either of two paths:

1. adding the `gateway.networking.k8s.io/gateway-name` label to an injected workload pod (panic while generating the pod&#x27;s inbound listeners), or
2. creating an Istio `Gateway` (`networking.istio.io`) whose TL…

---

## 8. 🟡 High Severity — Istio Gateway can bypass strict gateway merging via internal annotations

**CVE:** `CVE-2026-145369` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**My Stack:** `kubernetes`
**Reference:** <https://github.com/advisories/GHSA-94hp-7c48-x2x3>

> ### Summary

Istio validation rejects the internal annotations `internal.istio.io/parent-namespace` and `internal.istio.io/parents` when users set them, but it does not reject `internal.istio.io/gateway-semantics` and `internal.istio.io/service-account-name`. A user who can create an Istio `Gateway` in one namespace can set these two annotations to make the `Gateway` look like one generated by the…

---

## 9. 🟡 High Severity — Istio: Control-plane DoS via unbounded JWKS fetch in `RequestAuthentication`

**CVE:** `CVE-2026-145370` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**Reference:** <https://github.com/advisories/GHSA-7vw6-2xxx-fch6>

> ### Summary

istiod&#x27;s JWKS resolver reads remote JWKS and OpenID discovery HTTP responses with no size limit. A principal able to create or update a `RequestAuthentication` can point `jwksUri` (or `issuer`, for OpenID discovery) at an endpoint that returns an arbitrarily large response, causing istiod to buffer the entire body in memory and be `OOMKilled`. Because this runs in istiod&#x27;s d…

---

## 10. 🟡 High Severity — filelock: SoftFileLock recovery can admit two holders through a foreign-owned record

**CVE:** `CVE-2026-144351` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.2% (percentile 11%)
**Reference:** <https://github.com/advisories/GHSA-69rv-9gxw-r2jh>

> ## Impact

During stale-marker recovery, `SoftFileLock` can admit two holders if another account can create entries in a shared sticky lock directory. This requires a POSIX filesystem that supports atomic name exchange. An affected caller can enter a critical section while its peer still holds the lock.

## Affected versions and fix

Versions 4.2.1 through 4.2.12 are affected. Upgrade to filelock …

---

## 11. 🟡 High Severity — filelock: SoftFileLock recovery can admit two holders through a live break name

**CVE:** `CVE-2026-144350` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.1% (percentile 4%)
**Reference:** <https://github.com/advisories/GHSA-gvhc-qmqx-22pq>

> ## Impact

On POSIX filesystems with atomic name exchange, `SoftFileLock` can misidentify an active recovery record as abandoned. If another local account can create markers in the shared sticky lock directory, racing recoveries can let two holders enter the same critical section.

## Affected versions and fix

Versions 4.2.1 through 4.2.12 are affected. Upgrade to filelock `4.3.0` or later. Recov…

---

## 12. 🟡 High Severity — filelock: ReadWriteLock write holds overlap after WAL header race

**CVE:** `CVE-2026-144385` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.2% (percentile 11%)
**Reference:** <https://github.com/advisories/GHSA-vggp-mrgc-7g8j>

> ## Impact

Two `ReadWriteLock` callers can both enter write critical sections if another account can modify their shared SQLite lock database. The overlap can occur when the database changes to write-ahead logging (WAL) while acquisition is waiting.

## Affected versions and fix

The confirmed affected version is 4.2.12. Upgrade to filelock `4.3.0` or later. After beginning the transaction, the lo…

---

## 13. 🟡 High Severity — filelock: SoftReadWriteLock admits overlapping writers through a moved writable tree

**CVE:** `CVE-2026-144393` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.2% (percentile 8%)
**Reference:** <https://github.com/advisories/GHSA-jw9g-h6rh-jp8v>

> ## Impact

On POSIX, `SoftReadWriteLock` can accept a protocol directory whose owner it trusts but whose permissions allow another account to write. In a shared sticky lock location, an account with control over such a directory can cause two processes to hold write locks concurrently without a compromise notification.

## Affected version and mitigation

The confirmed affected release is filelock…

---

## 14. 🟡 High Severity — filelock: Mixed strict and soft locks can overlap after foreign sentinel removal

**CVE:** `CVE-2026-144403` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.2% (percentile 8%)
**Reference:** <https://github.com/advisories/GHSA-6w8w-m5rc-xhvp>

> ## Impact

On POSIX, a `StrictSoftFileLock` holder and a soft-lock client using the same path could both enter their critical sections if another account owned the sentinel in a shared sticky directory. This compromises mutual exclusion during a mixed-client migration. The report established overlapping holds.

## Affected versions and mitigation

Confirmed affected: `= 4.2.12`. Upgrade to `4.3.0`…

---

## 15. 🟡 High Severity — pymonocypher: argon2i_32 can overflow the heap on 32-bit builds when nb_blocks &gt;= 2**22 (work area size wraps)

**CVE:** `CVE-2026-141548` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.2% (percentile 11%)
**My Stack:** `docker`, `linux`, `python`
**Reference:** <https://github.com/advisories/GHSA-q7gf-2v9f-xq2p>

> ## Summary

On builds where `size_t` is 32 bits, `argon2i_32()` computes the size of the Argon2 work area as `nb_blocks * 1024` in `size_t`, and the product wraps for `nb_blocks &gt;= 2**22`. `malloc` is then asked for a much smaller buffer (8 KiB for `nb_blocks = 2**22 + 8`), while `crypto_argon2()` still fills about `nb_blocks` blocks of 1 KiB (it rounds the count down to a multiple of 4). Whene…

---

## 16. 🟡 High Severity — Potato: SSRF protection in /api/web_agent/proxy can be bypassed with a redirect or a backslash in the URL

**CVE:** `CVE-2026-141557` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.6% (percentile 49%)
**Reference:** <https://github.com/advisories/GHSA-hh7f-fmp2-c679>

> ### Summary

When a task config uses the `web_agent_trace` or `web_agent_recorder` display type, Potato registers a web proxy at `/api/web_agent/proxy/&lt;url&gt;` for logged-in annotators. The proxy is meant to refuse private and loopback addresses, and it does return 403 for `http://127.0.0.1:8080/`. Two kinds of input get past that check, and the proxy returns the internal response to the calle…

---

## 17. 🟡 High Severity — Glob: Absolute `ignore` pattern silently bypassed when `root`/`cwd` path contains braces

**CVE:** `CVE-2026-144291` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.9% (percentile 61%)
**Reference:** <https://github.com/advisories/GHSA-c6wh-w8c3-cv3g>

> ### Summary

`glob`&#x27;s `ignore` option composes an absolute ignore pattern by pasting the
resolved `root`/`cwd` path into a glob *string*, then re-parsing that string
with `minimatch`. The path is escaped with `minimatch`&#x27;s `escape()`, but
`escape()` only escapes `{` and `}` when `magicalBraces` is enabled — which
`glob` does not do. A root path containing braces is therefore brace-expand…

---

## 18. 🟡 High Severity — Istio: Cross-cluster secret disclosure via spoofed CLUSTER_ID in multicluster istiod

**CVE:** `CVE-2026-145237` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**My Stack:** `kubernetes`
**Reference:** <https://github.com/advisories/GHSA-gf6w-6mxv-5fj4>

> ### Summary

In multicluster installations, a proxy can report a different cluster in its node metadata than the one its token was validated against, and istiod serves it secrets from the claimed cluster.

### Details

istiod validates an XDS client&#x27;s Kubernetes token against the cluster named in the `clusterid` gRPC header, but then uses the client-supplied `CLUSTER_ID` from node metadata fo…

---

## 19. 🟡 High Severity — Algernon: Authorization bypass on case-insensitive filesystems

**CVE:** `CVE-2026-68548` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.8% (percentile 56%)
**My Stack:** `windows`
**Reference:** <https://github.com/advisories/GHSA-vm84-8c4p-64hx>

> ## Summary
Algernon&#x27;s URL-prefix authorization gate matches its protected prefixes (`/admin`, `/repo`, `/data`) with **case-sensitive** `strings.HasPrefix`, while the exact same raw `req.URL.Path` is later resolved against the filesystem. On case-insensitive filesystems (Windows NTFS — always; macOS APFS/HFS+ — default), a request for `/Admin/secret.lua` evades every protected-prefix check, f…

---

## 20. 🟡 High Severity — Fulgur is vulnerable to denial of service via unbounded CSS counters() expansion

**CVE:** `CVE-2026-68538` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.6% (percentile 52%)
**Reference:** <https://github.com/advisories/GHSA-395p-pj7r-jm42>

> `fulgur` converts untrusted HTML/CSS into PDF, commonly on a server that processes input supplied by many tenants. In versions from 0.15.0 up to (but not including) the patched release, resolving the CSS `counters(name, sep)` function in generated content was bounded neither in the size of a single expansion nor in the aggregate work across an element tree.

A CSS counter chain grows by one entry …

---

## 21. 🟡 High Severity — cross-spawn: Command injection on Windows when the command is not a plain program name or path

**CVE:** `CVE-2026-137197` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.8% (percentile 59%)
**My Stack:** `windows`
**Reference:** <https://github.com/advisories/GHSA-w3gc-668g-rf8f>

> ### Impact

On Windows, cross-spawn runs commands that aren&#x27;t executables, such as batch files (`.bat` and `.cmd`), through `cmd.exe`, and escapes their arguments for it. Batch files need a stricter escaping, because `cmd.exe` parses their arguments a second time. 7.1.0 and 6.0.7 fixed that escaping ([GHSA-ghv9-86vm-4v8m](https://github.com/moxystudio/node-cross-spawn/security/advisories/GHSA…

---

## 22. 🟡 High Severity — Critical JetBrains TeamCity flaw exploited to hijack build agents

**CVE:** `CVE-2026-136858` &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 1.4% (percentile 73%)
**Reference:** <https://www.bleepingcomputer.com/news/security/critical-jetbrains-teamcity-flaw-exploited-to-hijack-build-agents/>

> Hackers are targeting JetBrains TeamCity On-Premises in attacks that exploit a critical vulnerability tracked as CVE-2026-136858 to hijack build agents. [...]

---

## 23. 🟡 High Severity — Exposing a Vulnerable Keycloak Server to the Internet, (Fri, Dec 4th)

**CVE:** `CVE-2026-114938` &nbsp;|&nbsp; **Source:** SANS Internet Storm Center &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 72.5% (percentile 99%)
**Reference:** <https://isc.sans.edu/diary/rss/33576>

> About two weeks ago, the &quot;Java4Shell&quot; vulnerability was announced and patched (CVE-2026-114938). This memory corruption vulnerability in Java&amp;#;x26;#;39;s BASE64 decoder can be exploited by passing specially crafted BASE64 strings to a Java application. Web applications do, of course, love to use BASE64, and are often exposed. One application specifically identified as vulnerable and…

---

## 24. 🟡 High Severity — Kotlin Ecosystem Security Digest #1

**CVE:** `CVE-2026-135284` | `CVE-2026-135282` | `CVE-2026-135283` | `CVE-2026-135285` | `CVE-2026-142044` | `CVE-2026-142047` | `CVE-2026-142043` | `CVE-2026-142046` | `CVE-2026-142048` | `CVE-2026-142045` &nbsp;|&nbsp; **Source:** JetBrains Security Blog &nbsp;|&nbsp; **Published:** 2026-12-04
**EPSS:** 0.7% (percentile 54%)
**Reference:** <https://blog.jetbrains.com/kotlin/2026/12/kotlin-ecosystem-security-digest-1-copy/>

> Welcome to the first Kotlin Ecosystem Security Digest. This issue covers security fixes in Kotlin 2.5.0, Ktor, kotlinx.serialization, and kotlinx-io. We’ve also included a critical SQL injection fix in Exposed and other earlier disclosures. Check the versions and features your projects use against the advisories below. The fixed versions show where each patch shipped. When […]

---
