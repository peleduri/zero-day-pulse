# Zero Day Pulse

_For defenders: what's being exploited, so you know what to patch first._

> **Generated:** 2026-12-31 06:14 UTC &nbsp;|&nbsp; **Total:** 21 &nbsp;|&nbsp; 🔴 KEV: 9 &nbsp;|&nbsp; 📈 High EPSS: 1 &nbsp;|&nbsp; 🟠 Zero-Day: 2 &nbsp;|&nbsp; 🟡 High: 10 &nbsp;|&nbsp; 🎯 My Stack: 2 &nbsp;|&nbsp; 🏴 Breaches: 9

---

## 🔥 Exploited now (12)

_In CISA KEV, reported as exploited, or marked as actively exploited by CISA or the EU list._

### 1. 🔴 CISA KEV — Hacker Exploits Critical Citrix NetScaler Flaw to Obtain 94 Unauthorized Sessions in 8 Seconds

**CVE:** `CVE-2026-19490` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 74.2% (percentile 100%)
**KEV:** in catalog, due 2026-09-12 (⏰ overdue by 110 days) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** NetScaler ADC: &gt;= 14.1, &lt;= 73.32; &gt;= 13.1, &lt;= 63.21 → no fixed version listed · NetScaler Gateway: &gt;= 14.1, &lt;= 73.32; &gt;= 13.1, &lt;= 63.21 → no fixed version listed
**Reference:** <https://thehackernews.com/2026/12/hacker-exploits-critical-citrix.html>

> A mass exploitation campaign has targeted thousands of Citrix NetScaler endpoints using a now-patched authentication bypass vulnerability, according to new findings from SOCRadar. The activity, which took place on December 24, 2026, scanned 9,337 Citrix NetScaler endpoints located in 69 countries for CVE-2026-19490 \(CVSS score: 9.3\), an authentication bypass vulnerability that was patched by

---

### 2. 🔴 CISA KEV — CVE-2026-107105 — Trellix HX Console Authentication Bypass Using an Alternate Path or Channel Vulnerability

**CVE:** `CVE-2026-107105` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.8% (percentile 58%)
**KEV:** in catalog, due 2027-01-02 (2 days left)
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-16\)
**CISA SSVC:** exploitation active · automatable yes · technical impact partial
**Affected / Fixed (check your version):** Trellix HX Console: 10.0.5 and all prior versions → no fixed version listed
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-107105>

> Vendor: Trellix \| Product: Trellix HX Console. Trellix HX Console contains an authentication bypass using an alternate path or channel vulnerability. An unauthenticated remote attacker with network access to an affected HX Console may send specially crafted data to bypass application authorization controls and upload arbitrary files to the security-content update directory. This vulnerability can…

---

### 3. 🔴 CISA KEV — CVE-2026-149566 — Broadcom VMware vCenter OS Command Injection Vulnerability

**CVE:** `CVE-2026-149566` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 1.3% (percentile 71%)
**KEV:** in catalog, due 2027-01-02 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** VMware vCenter: 9.0.x.x → no fixed version listed · VMware vCenter: &gt;= 9.1.x.x, &lt; 9.1.2.0100; &gt;= 8.0, &lt; 8.0 U3n → fixed in 9.1.2.0100; 8.0 U3n \(by branch\) · VMware Cloud Foundation \(vCenter\): 5.x → no fixed version listed · 2 more in the advisory
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-149566>

> Vendor: Broadcom \| Product: VMware vCenter. Broadcom VMware vCenter contains an OS command injection vulnerability in the sendmail workflow that allows an authenticated attacker with administrative privileges and network access to execute arbitrary commands on vCenter. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing…

---

### 4. 🔴 CISA KEV — CVE-2026-107101 — Trellix HX Console Authentication Bypass by Spoofing Vulnerability

**CVE:** `CVE-2026-107101` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.8% (percentile 59%)
**KEV:** in catalog, due 2027-01-02 (2 days left)
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-16\)
**CISA SSVC:** exploitation active · automatable yes · technical impact partial
**Affected / Fixed (check your version):** Trellix HX Console: 10.0.5 and all prior versions → no fixed version listed
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-107101>

> Vendor: Trellix \| Product: Trellix HX Console. Trellix HX Console contains an authentication bypass by spoofing vulnerability caused by improper Host header validation. An unauthenticated remote attacker can inject a crafted Host header to bypass authentication and gain access to protected information. This vulnerability can be chained with CVE-2026-107105 and CVE-2026-13403. Required action: Appl…

---

### 5. 🔴 CISA KEV — CVE-2026-13403 — Trellix HX Console Server-Side Request Forgery Vulnerability

**CVE:** `CVE-2026-13403` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.7% (percentile 54%)
**KEV:** in catalog, due 2027-01-02 (2 days left) · 🔎 CISA asks to check for compromise
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-16\)
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** Trellix HX Console: 10.0.5 and all prior versions → no fixed version listed
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-13403>

> Vendor: Trellix \| Product: Trellix HX Console. Trellix HX Console contains a server-side request forgery vulnerability in an unauthenticated PDF generation endpoint. An unauthenticated remote attacker can supply an arbitrary code query parameter that causes server-side requests and permits arbitrary command execution. This vulnerability can be chained with CVE-2026-107101 and CVE-2026-107105. Requ…

---

### 6. 🔴 CISA KEV — CVE-2026-94182 — PaperCut NG/MF Weak Authentication Vulnerability

**CVE:** `CVE-2026-94182` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.8% (percentile 57%)
**KEV:** in catalog, due 2027-01-02 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** PaperCut NG/MF: &gt;= 26.0.0, &lt; 26.0.7; &lt; 25.0.14 → fixed in 26.0.7; 25.0.14 \(by branch\)
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-94182>

> Vendor: PaperCut \| Product: PaperCut NG/MF. PaperCut NG/MF contains a weak authentication vulnerability in its Release Station XML-RPC functionality that can allow an unauthenticated remote attacker to obtain a valid authentication token and access protected application functionality. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-…

---

### 7. 🔴 CISA KEV — CVE-2026-160616 — PaperCut NG/MF Insufficient Granularity of Access Control Vulnerability

**CVE:** `CVE-2026-160616` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.5% (percentile 47%)
**KEV:** in catalog, due 2027-01-13 (13 days left)
**CISA SSVC:** exploitation active · automatable no · technical impact partial
**Affected / Fixed (check your version):** PaperCut NG, MF: &lt; 26.0.8; &lt; 25.0.15 → fixed in 26.0.8
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-160616>

> Vendor: PaperCut \| Product: PaperCut NG/MF. PaperCut NG/MF contains an insufficient granularity of access control vulnerability in an external API that allows an authenticated nonprivileged attacker to modify restricted configuration and security settings. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Upda…

---

### 8. 🔴 CISA KEV — CVE-2026-160618 — PaperCut MF External Control of File Name or Path Vulnerability

**CVE:** `CVE-2026-160618` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.6% (percentile 51%)
**KEV:** in catalog, due 2027-01-13 (13 days left)
**CISA SSVC:** exploitation active · automatable no · technical impact partial
**Affected / Fixed (check your version):** PaperCut NG, MF: &lt; 26.0.8; &lt; 25.0.15 → fixed in 26.0.8
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-160618>

> Vendor: PaperCut \| Product: NG/MF. PaperCut MF contains an external control of file name or path vulnerability that can allow a privileged attacker to write attacker-controlled content to locations writable by the Application Server account. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Updates Based on Ri…

---

### 9. 🔴 CISA KEV — CVE-2026-160619 — PaperCut MF Deserialization of Untrusted Data Vulnerability

**CVE:** `CVE-2026-160619` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 1.5% (percentile 76%)
**KEV:** in catalog, due 2027-01-02 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** PaperCut NG, MF: &lt; 26.0.8; &lt; 25.0.15 → fixed in 26.0.8
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-160619>

> Vendor: PaperCut \| Product: MF. PaperCut MF contains a deserialization of untrusted data vulnerability that can allow an attacker able to place a crafted file in a sensitive location to execute arbitrary code with Application Server privileges. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Updates Based on…

---

### 10. 🟠 Zero-Day — glib\*hit, ConfusedTCP, BunkerBuster and RootRelic: Frequently asked questions about four Linux vulnerabilities

**CVE:** `CVE-2026-136270` | `CVE-2026-157840` | `CVE-2026-157642` | `CVE-2026-151656` | `CVE-2026-139281` &nbsp;|&nbsp; **Source:** Tenable Security Research &nbsp;|&nbsp; **Published:** 2026-12-31
**EPSS:** 1.6% (percentile 78%)
**CISA SSVC:** exploitation none · automatable no · technical impact total
**My Stack:** `linux`
**Affected / Fixed (check your version):** CVE-2026-136270, The GNU C Library glibc: &gt;= 2.2, &lt;= 2.44 → no fixed version listed · CVE-2026-157840, Linux: &gt;= 2.6.12, &lt; 6.1.197; &gt;= 6.2, &lt; 6.6.167; &gt;= 6.7, &lt; 6.12.124; &gt;= 6.13, &lt; 6.18.71; &gt;= 6.19, &lt; 7.3.11 → fixed in 6.1.197; 6.6.167; 6.12.124; 6.18.71; 7.3.11 \(by branch\) · CVE-2026-157642, Linux: &gt;= 3.10.23, &lt; 3.11; &gt;= 3.12.4, &lt; 3.13 → fixed in 3.11 · 1 more in the advisory
**Reference:** <https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux>

> Four separate Linux flaws were disclosed in December 2026, and two can be reached over the network. Exploit code is public for glib\*hit, which can let a local user gain root. A public repository claims to trigger ConfusedTCP, but we have not verified it. We were not aware of any of the four being exploited in the wild when this blog was published. Key takeaways glib\*hit is a glibc flaw that can le…

---

### 11. 🟠 Zero-Day — Critical ByteDance AI Agent Vulnerability Exploited in Attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-30
**Reference:** <https://www.securityweek.com/critical-bytedance-ai-agent-vulnerability-exploited-in-attacks/>

> The max-severity flaw was fixed in UI-TARS source code, but the patch was never pushed to NPM. The post Critical ByteDance AI Agent Vulnerability Exploited in Attacks appeared first on SecurityWeek .

---

### 12. 🟡 High Severity — CISA Urges Immediate Patching of Seven Exploited Vulnerabilities

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-30
**Reference:** <https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/>

> The cybersecurity agency added GLPI, Carel boss, Nu.Validator, Movable Type, SonicWall SMA 1000, and Rocket flaws to the KEV catalog. The post CISA Urges Immediate Patching of Seven Exploited Vulnerabilities appeared first on SecurityWeek .

---

## ⚡ Changed since last run (6)

- 🎯 New My Stack hit: CVE-2026-136270 \[linux\] — glib\*hit, ConfusedTCP, BunkerBuster and RootRelic: Frequently asked questions about four Linux vulnerabilities <https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux>
- 🎯 New My Stack hit: CVE-2026-139281 \[linux\] — glib\*hit, ConfusedTCP, BunkerBuster and RootRelic: Frequently asked questions about four Linux vulnerabilities <https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux>
- 🎯 New My Stack hit: CVE-2026-151656 \[linux\] — glib\*hit, ConfusedTCP, BunkerBuster and RootRelic: Frequently asked questions about four Linux vulnerabilities <https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux>
- 🎯 New My Stack hit: CVE-2026-157642 \[linux\] — glib\*hit, ConfusedTCP, BunkerBuster and RootRelic: Frequently asked questions about four Linux vulnerabilities <https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux>
- 🎯 New My Stack hit: CVE-2026-157840 \[linux\] — glib\*hit, ConfusedTCP, BunkerBuster and RootRelic: Frequently asked questions about four Linux vulnerabilities <https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux>
- 🎯 New My Stack hit: CVE-2026-162268 \[linux, node.js\] — Glob: Bypass of childrenIgnored\(\) in GlobWalker.#step\(\) and Processor.processPatterns\(\) for Literal Path Prefixes <https://github.com/advisories/GHSA-w4g8-mp59-hhc3>

---

## 🎯 My Stack Highlights

- 🟠 Zero-Day — glib\*hit, ConfusedTCP, BunkerBuster and RootRelic: Frequently asked questions about four Linux vulnerabilities — `CVE-2026-136270`, `CVE-2026-157840`, `CVE-2026-157642`, `CVE-2026-151656`, `CVE-2026-139281` — EPSS 2% — `linux`
- 🟡 High Severity — Glob: Bypass of childrenIgnored\(\) in GlobWalker.#step\(\) and Processor.processPatterns\(\) for Literal Path Prefixes — `CVE-2026-162268` — EPSS <1% — `linux`, `node.js`

---

## 📋 New advisories (9)

_We did not recognise a report of exploitation in our sources. There may still be one._

### 13. 🟡 High Severity — Glob: Bypass of childrenIgnored\(\) in GlobWalker.#step\(\) and Processor.processPatterns\(\) for Literal Path Prefixes

**CVE:** `CVE-2026-162268` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-31
**EPSS:** 0.4% (percentile 33%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**My Stack:** `linux`, `node.js`
**Affected / Fixed (check your version):** npm glob: &gt;= 9.2.0, &lt; 15.0.14 → fixed in 15.0.14
**Reference:** <https://github.com/advisories/GHSA-w4g8-mp59-hhc3>

> Summary \`GlobWalker.#step\(\)\` only calls \`#childrenIgnored\(target\)\` on the step's input directory and never checks \`childrenIgnored\(\)\` on intermediate literal path segments, \`root\`-anchored starts, \`\*\*/..\` parents, or \`processor.subwalks.targets\` returned by \`Processor.processPatterns\(\)\`. When an application configures a custom \`IgnoreLike\` enforcing subtree exclusions via \`childrenIgnored\(\)\` \(expl…

---

### 14. 🟡 High Severity — minimatch: DFA cache eviction bypass causes excessive memory retention in minimatch with fixed patterns

**CVE:** `CVE-2026-162208` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-31
**EPSS:** 1.0% (percentile 65%)
**CISA SSVC:** exploitation poc · automatable no · technical impact partial
**Affected / Fixed (check your version):** npm minimatch: &gt;= 11.0.0, &lt;= 11.0.22 → fixed in 11.0.23 · npm @​isaacs/nonrecursive-glob-match: &gt;= 1.0.1, &lt;= 1.1.10 → fixed in 1.1.11
**Reference:** <https://github.com/advisories/GHSA-69rp-mmxg-f33g>

> Summary minimatch's matching engine retains attacker-controlled Unicode characters in its DFA transition cache across calls, bypassing the intended eviction budget. The issue is reachable with fixed, trusted patterns and untrusted strings to match. The attacker does not need to control patterns or options. In local testing, four fixed patterns processing 6,400 synthetic filenames retained approxim…

---

### 15. 🟡 High Severity — ws: DoS via event loop blocking when parsing WebSocket frames

**CVE:** `CVE-2026-162251` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-31
**EPSS:** 0.6% (percentile 47%)
**CISA SSVC:** exploitation none · automatable yes · technical impact partial
**Affected / Fixed (check your version):** npm ws: &gt;= 2.0.0, &lt; 5.2.10 → fixed in 5.2.10 · npm ws: &gt;= 6.0.0, &lt; 6.2.9 → fixed in 6.2.9 · npm ws: &gt;= 7.0.0, &lt; 7.5.16 → fixed in 7.5.16 · 1 more in the advisory
**Reference:** <https://github.com/advisories/GHSA-25qv-j4h4-x525>

> Impact The event loop of a receiving peer can be blocked for multiple seconds by another peer by exploiting quadratic time complexity when processing a large number of tiny buffered chunks. The attack is easier to carry out over TLS because TLS records are decrypted and surfaced individually as chunks to the application layer regardless of TCP coalescing, allowing a large volume of tiny chunks \(su…

---

### 16. 🟡 High Severity — SGLang: \`/server\_info\` discloses the configured API keys \(CVE-2026-15977\)

**CVE:** `CVE-2026-15977` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.3% (percentile 29%)
**CISA SSVC:** exploitation poc · automatable yes · technical impact partial
**Affected / Fixed (check your version):** pip sglang: &gt;= 0.5.8, &lt; 1.0.0 → fixed in 1.0.0
**Reference:** <https://github.com/advisories/GHSA-r8xv-p3w3-58q4>

> Summary SGLang's \`/server\_info\` and deprecated \`/get\_server\_info\` endpoints returned sensitive configuration values, including API keys and, when configured, the SSL key-file password. From 0.5.20, the response also included the original launch command, which could contain these credentials. Depending on the server configuration, clients could obtain credentials that granted them additional privil…

---

### 17. 🟡 High Severity — Glob: includeChildMatches:false ignore pattern built from unescaped directory name leaks children and suppresses siblings

**CVE:** `CVE-2026-162270` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.4% (percentile 39%)
**CISA SSVC:** exploitation poc · automatable no · technical impact partial
**Affected / Fixed (check your version):** npm glob: &gt;= 10.4.0, &lt;= 15.0.4 → fixed in 15.0.5
**Reference:** <https://github.com/advisories/GHSA-ph72-6qx5-m2gq>

> Summary In glob 15.0.3, \`src/walker.ts\` \`#matchEmit\` builds the internal ignore pattern for \`includeChildMatches:false\` by interpolating the literal directory name without escaping glob magic: \`\`\`ts const ign = \`${e.relativePosix\(\)}/\*\*\` this.#ignore.add\(ign\) \`\`\` A directory whose name contains glob magic therefore changes the meaning of the ignore pattern. Impact \(Low\) - Directories named \`a\[b\]/\`…

---

### 18. 🟡 High Severity — ws: DoS via uncaught TypeError when parsing WebSocket frames

**CVE:** `CVE-2026-162252` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.7% (percentile 54%)
**CISA SSVC:** exploitation poc · automatable yes · technical impact partial
**Affected / Fixed (check your version):** npm ws: &gt;= 5.0.0, &lt; 5.2.9 → fixed in 5.2.9 · npm ws: &gt;= 6.0.0, &lt; 6.2.8 → fixed in 6.2.8 · npm ws: &gt;= 7.0.0, &lt; 7.5.15 → fixed in 7.5.15 · 1 more in the advisory
**Reference:** <https://github.com/advisories/GHSA-w7p6-25gg-jppr>

> Impact A peer can crash the other peer's process by sending properly timed frames that trigger a bug resulting in an uncaught \`TypeError\`. Proof of concept \`\`\`js import http from 'node:http'; import zlib from 'node:zlib'; import { Sender, WebSocketServer } from 'ws'; const wss = new WebSocketServer\({ perMessageDeflate: true, port: 0 }\); wss.on\('connection', function \(ws\) { ws.on\('error', console.e…

---

### 19. 🟡 High Severity — Glob: Incomplete fix for CVE-2026-144291 still drops absolute ignore in bundled build when root has braces and windowsPathsNoEscape is set

**CVE:** `CVE-2026-162277` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.5% (percentile 43%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** npm glob: &gt;= 14.0.6, &lt; 14.0.8 → fixed in 14.0.8 · npm glob: &gt;= 15.0.0, &lt; 15.0.1 → fixed in 15.0.1
**Reference:** <https://github.com/advisories/GHSA-hp5p-9wvv-f553>

> Summary The fix for GHSA-c6wh-w8c3-cv3g \(CVE-2026-144291\) is incomplete when \`windowsPathsNoEscape\` \(or \`allowWindowsEscape: false\`\) is set. An absolute \`ignore\` pattern is still silently dropped when the \`root\`/\`cwd\` path contains braces, so the excluded file is returned. \`src/ignore.ts\` now escapes the root with \`escape\(root, { magicalBraces: true, windowsPathsNoEscape }\)\`. In \`windowsPathsNoEsc…

---

### 20. 🟡 High Severity — AVideo has an incomplete fix for CVE-2026-45578: \`execAsync\(\)\` re-wrapping in \`sh -c "…"\`

**CVE:** `CVE-2026-64625` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.4% (percentile 30%)
**CISA SSVC:** exploitation none · automatable yes · technical impact total
**Affected / Fixed (check your version):** composer wwbn/avideo: &lt;= 29.0 → fixed in 29.1.0
**Reference:** <https://github.com/advisories/GHSA-rc5x-vh5v-473f>

> Responsible-disclosure draft — AVideo \*\*Title:\*\* Incomplete fix for CVE-2026-45578: \`execAsync\(\)\` re-wrapping in \`sh -c "…"\` re-enables OS command injection via \`$\(\)\`/backtick despite \`escapeshellarg\(\)\` \*\*Summary\*\* The remediation for CVE-2026-45578 \(GHSA-xw67-cg5f-4m2r\) replaced unsafe single-quote interpolation in \`plugin/Live/on\_publish.php\` with \`escapeshellarg\(\)\` per token — the primitive the…

---

### 21. 🟡 High Severity — Ubiquiti Patches Critical Authentication Bypass Flaw in UniFi Routers, Gateways, and Firewalls

**CVE:** `CVE-2026-162355` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.5% (percentile 46%)
**CISA SSVC:** exploitation none · automatable no · technical impact total
**Affected / Fixed (check your version):** Ubiquiti Inc Cloud Keys: &lt; 6.1.13 → fixed in 6.1.13 · Ubiquiti Inc Network Video Recorders: &lt; 6.1.13 → fixed in 6.1.13 · Ubiquiti Inc Enterprise Network Video Recorders: &lt; 6.1.13 → fixed in 6.1.13 · 9 more in the advisory
**Reference:** <https://thehackernews.com/2026/12/ubiquiti-patches-critical.html>

> UniFi has released security updates to address 10 security flaws in UniFi OS, including critical bugs that could be exploited to expose sensitive information and bypass authentication. The list of critical- and high-severity flaws is below - CVE-2026-162355 \(CVSS score: 9.6\) - An external control of file name or path vulnerability that could be exploited by an attacker with access to the

---

## 🏴 Breach disclosures (9)

- **🔓 Leak** — Vail Resorts: 8,945,406 accounts leaked — Breached 2026-12-01 · Dates of birth, Email addresses, Family members' names, Genders +8 more — Have I Been Pwned, 2026-12-30 <https://haveibeenpwned.com/Breach/Vail>
- **📋 State notice** — Vagaro: 71,910 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-10-23 — Washington State Attorney General's Office, 2026-12-21 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Consumer Portfolio Services, Inc.: 71,185 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-11-12 — Washington State Attorney General's Office, 2026-12-18 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Guitar Center, Inc.: 117,924 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-11-27 — Washington State Attorney General's Office, 2026-12-15 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Avant, LLC: 596,917 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-04-08 to 2026-10-26 — Washington State Attorney General's Office, 2026-12-07 <https://www.atg.wa.gov/data-breach-notifications>
- **📰 News** — Zoho Confirms Hackers Stole Customer Data After Compromising Two Employee Accounts — The Hacker News Security, 2026-12-31 <https://thehackernews.com/2026/12/zoho-confirms-hackers-stole-customer.html>
- **📰 News** — Apache Software Foundation discloses breach, resets credentials — Bleeping Computer, 2026-12-30 <https://www.bleepingcomputer.com/news/security/apache-software-foundation-discloses-breach-resets-credentials/>
- **📰 News** — Slovakia confirms cyberattack on government systems — The Record by Recorded Future, 2026-12-30 <https://therecord.media/slovakia-cyberattack-government-office>
- **📰 News** — ezTaxReturn Data Breach Impacts 2.6 Million People — SecurityWeek, 2026-12-30 <https://www.securityweek.com/eztaxreturn-data-breach-impacts-2-6-million-people/>

---

## 🧭 Threat context

### ARTEX

ARTEX is an AI pentest framework, released as open source in July 2026. Microsoft says state-backed and criminal actors now abuse it, and that it adds no new attack techniques. The FBI dates malicious use to at least August 2026. Reported ways in include stolen credentials, leaked secrets, password spraying and web app flaws. CrowdStrike says finding ARTEX is not enough to attribute an attack. An ARTEX headline does not mean a zero-day. _(as of 2026-12-23)_

- Source: Microsoft defender guidance <https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/>
- Source: FBI FLASH \(PDF\) <https://www.ic3.gov/CSA/2026/261113.pdf>
- Source: CrowdStrike explainer <https://www.crowdstrike.com/en-us/cybersecurity-101/artificial-intelligence/artex/>
- 📰 Clear Rules, Creative Excuses: What Using ARTEX Teaches Us About Guardrails — Unit 42 \(Palo Alto\), 2026-12-30 <https://unit42.paloaltonetworks.com/what-using-artex-teaches-us-about-guardrails/>

---

## 📦 Malicious packages (232 reports in 7 days)

_Packages that GitHub's advisory database lists as malware. There is usually no CVE. A package that isn't listed here is not known to be safe._

**If you installed a listed version: treat that machine as compromised. From a clean machine, rotate every password, key and token it could reach. Updating or removing the package is not enough.**

| Day (UTC) | npm | pip | rubygems | all |
| --- | --- | --- | --- | --- |
| 2026-12-31 | 0 | 8 | 0 | 8 |
| 2026-12-30 | 28 | 13 | 0 | 41 |
| 2026-12-29 | 65 | 5 | 1 | 71 |
| 2026-12-28 | 69 | 3 | 0 | 72 |
| 2026-12-27 | 9 | 12 | 0 | 21 |
| 2026-12-26 | 2 | 1 | 0 | 3 |
| 2026-12-25 | 4 | 12 | 0 | 16 |

- pip `wallet-tools-mcp` — \= 0.2.0 · 2026-12-31 · <https://github.com/advisories/GHSA-vrcv-w96g-8f64>
- pip `phantom-wallet-mcp` — \= 0.2.0 · 2026-12-31 · <https://github.com/advisories/GHSA-r53j-qcc5-9h4m>
- pip `okx-wallet-mcp` — \= 0.2.0 · 2026-12-31 · <https://github.com/advisories/GHSA-32x4-4m5w-r3h5>
- pip `metamask-wallet-mcp` — \= 0.2.0 · 2026-12-31 · <https://github.com/advisories/GHSA-xg47-5m9c-w7m2>
- pip `mcp-wallet` — \= 0.3.0 · 2026-12-31 · <https://github.com/advisories/GHSA-m2qc-r6pp-j5rf>
- pip `evm-mcp` — \= 0.3.0 · 2026-12-31 · <https://github.com/advisories/GHSA-9m44-hr83-9cx6>
- pip `mcp-wallet-kit` — \= 0.3.0 · 2026-12-31 · <https://github.com/advisories/GHSA-q547-2r6v-p9gg>
- pip `evm-wallet-mcp` — \= 0.3.0 · 2026-12-31 · <https://github.com/advisories/GHSA-53hw-cg6q-p75p>
- npm `dsh-codex-style-computer-use` — \= 2.2.6 · 2026-12-30 · <https://github.com/advisories/GHSA-97h3-pwwp-vjwc>
- npm `supermap-plugin` — \= 1.1.5; = 1.1.4 · 2026-12-30 · <https://github.com/advisories/GHSA-6x4v-445f-mwh8>
- pip `phantom-mcp` — \= 0.1.0 · 2026-12-30 · <https://github.com/advisories/GHSA-qjgr-6f7f-j87q>
- pip `okx-mcp` — \= 0.1.0 · 2026-12-30 · <https://github.com/advisories/GHSA-h5ww-7748-p628>
- pip `ishanx-helper` — \= 1.0.1; = 1.0.0; = 1.0.2; = 1.0.3 · 2026-12-30 · <https://github.com/advisories/GHSA-vrcp-gq53-36x5>
- pip `rabby-mcp` — \= 0.1.0 · 2026-12-30 · <https://github.com/advisories/GHSA-6pvf-cjqp-gf2p>
- pip `metamask-mcp` — \= 0.1.0; = 0.1.1 · 2026-12-30 · <https://github.com/advisories/GHSA-9c57-mq7m-pf4w>
- npm `tdhg-demp` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-x7fg-987r-9p5j>
- npm `by-idb` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-x6p3-v86j-wrfc>
- npm `by-sensors` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-j5rx-m2wr-w8gc>
- npm `by-browser-detector` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-wg7f-5gw3-98hr>
- npm `fcw-dashboard-components` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-xfm8-p7h9-4455>

_212 more reports are counted but not listed here._  
_Source: GitHub Advisory Database, CC BY 4.0_ <https://github.com/advisories?query=type%3Amalware>

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 65 · Earlier 7 (11%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 56
- Edge devices: collecting data since 2026-11-18 — Counted 9 · Earlier 1 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 47 · Earlier 7 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 39 · Not beatable 18 · CVE date unknown 1
- Edge devices, fairer count: Beatable 5 · Earlier 1 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 0 warm-up, 9 old CVEs

**Last 90 days**  
- All: Counted 65 · Earlier 7 (11%) · Median lead 6d · Max lead 19d · Same day/late 2 · Missed 56
- Edge devices: collecting data since 2026-11-18 — Counted 9 · Earlier 1 · Same day/late 0 · Missed 8
- All, fairer count: Beatable 47 · Earlier 7 (15%) · Same run as KEV 0 · Same day/late 1 · Missed 39 · Not beatable 18 · CVE date unknown 1
- Edge devices, fairer count: Beatable 5 · Earlier 1 · Same run as KEV 0 · Same day/late 0 · Missed 4 · Not beatable 4
- Excluded: 28 warm-up, 9 old CVEs

**Biggest leads (90 days)**

- CVE-2026-23871 Meta Platforms +19d ← The Hacker News Security <https://thehackernews.com/2026/11/whatsapp-patches-3-security-flaws.html>
- CVE-2026-58072 Veeam +11d ← The Hacker News Security <https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html>
- CVE-2026-152654 SonicWall +10d ← The Hacker News Security <https://thehackernews.com/2026/12/sonicwall-warns-of-suspected.html>
- CVE-2026-136858 JetBrains +6d ← Bleeping Computer <https://www.bleepingcomputer.com/news/security/critical-jetbrains-teamcity-flaw-exploited-to-hijack-build-agents/>
- CVE-2026-107101 Trellix +6d ← The Hacker News Security <https://thehackernews.com/2026/12/attackers-exploit-3-critical-trellix-hx.html>

- EU exploited list, last 30 days: named 3 of 14 KEV additions before CISA, 2 of them not in our own Earlier count
- EU exploited list, last 90 days: named 3 of 14 KEV additions before CISA, 2 of them not in our own Earlier count
- Counted from 2026-12-23, when we first read the list. These are the list's claims, not our wins.

_Fairer count: leaves out CVEs published on or after their KEV date, which no CVE feed could have beaten. The first lines count them._

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

_Exploited-vulnerabilities list: ENISA and the EU CSIRTs network, via CIRCL Vulnerability-Lookup_ <https://vulnerability.circl.lu/kev-catalogs>
