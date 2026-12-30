# Zero Day Pulse

_For defenders: what's being exploited, so you know what to patch first._

> **Generated:** 2026-12-30 21:20 UTC &nbsp;|&nbsp; **Total:** 29 &nbsp;|&nbsp; 🔴 KEV: 14 &nbsp;|&nbsp; 📈 High EPSS: 3 &nbsp;|&nbsp; 🟠 Zero-Day: 2 &nbsp;|&nbsp; 🟡 High: 13 &nbsp;|&nbsp; 🎯 My Stack: 3 &nbsp;|&nbsp; 🏴 Breaches: 10

---

## 🔥 Exploited now (16)

_In CISA KEV, reported as exploited, or marked as actively exploited by CISA or the EU list._

### 1. 🔴 CISA KEV — Hacker Exploits Critical Citrix NetScaler Flaw to Obtain 94 Unauthorized Sessions in 8 Seconds

**CVE:** `CVE-2026-19490` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 74.2% (percentile 100%)
**KEV:** in catalog, due 2026-09-12 (⏰ overdue by 109 days) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** NetScaler ADC: &gt;= 14.1, &lt;= 73.32; &gt;= 13.1, &lt;= 63.21 → no fixed version listed · NetScaler Gateway: &gt;= 14.1, &lt;= 73.32; &gt;= 13.1, &lt;= 63.21 → no fixed version listed
**Reference:** <https://thehackernews.com/2026/12/hacker-exploits-critical-citrix.html>

> A mass exploitation campaign has targeted thousands of Citrix NetScaler endpoints using a now-patched authentication bypass vulnerability, according to new findings from SOCRadar. The activity, which took place on December 24, 2026, scanned 9,337 Citrix NetScaler endpoints located in 69 countries for CVE-2026-19490 \(CVSS score: 9.3\), an authentication bypass vulnerability that was patched by

---

### 2. 🔴 CISA KEV — CVE-2026-107105 — Trellix HX Console Authentication Bypass Using an Alternate Path or Channel Vulnerability

**CVE:** `CVE-2026-107105` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.8% (percentile 58%)
**KEV:** in catalog, due 2027-01-02 (3 days left)
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-16\)
**CISA SSVC:** exploitation active · automatable yes · technical impact partial
**Affected / Fixed (check your version):** Trellix HX Console: 10.0.5 and all prior versions → no fixed version listed
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-107105>

> Vendor: Trellix \| Product: Trellix HX Console. Trellix HX Console contains an authentication bypass using an alternate path or channel vulnerability. An unauthenticated remote attacker with network access to an affected HX Console may send specially crafted data to bypass application authorization controls and upload arbitrary files to the security-content update directory. This vulnerability can…

---

### 3. 🔴 CISA KEV — CVE-2026-149566 — Broadcom VMware vCenter OS Command Injection Vulnerability

**CVE:** `CVE-2026-149566` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 1.3% (percentile 71%)
**KEV:** in catalog, due 2027-01-02 (3 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** VMware vCenter: 9.0.x.x → no fixed version listed · VMware vCenter: &gt;= 9.1.x.x, &lt; 9.1.2.0100; &gt;= 8.0, &lt; 8.0 U3n → fixed in 9.1.2.0100; 8.0 U3n \(by branch\) · VMware Cloud Foundation \(vCenter\): 5.x → no fixed version listed · 2 more in the advisory
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-149566>

> Vendor: Broadcom \| Product: VMware vCenter. Broadcom VMware vCenter contains an OS command injection vulnerability in the sendmail workflow that allows an authenticated attacker with administrative privileges and network access to execute arbitrary commands on vCenter. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing…

---

### 4. 🔴 CISA KEV — CVE-2026-107101 — Trellix HX Console Authentication Bypass by Spoofing Vulnerability

**CVE:** `CVE-2026-107101` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.8% (percentile 59%)
**KEV:** in catalog, due 2027-01-02 (3 days left)
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-16\)
**CISA SSVC:** exploitation active · automatable yes · technical impact partial
**Affected / Fixed (check your version):** Trellix HX Console: 10.0.5 and all prior versions → no fixed version listed
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-107101>

> Vendor: Trellix \| Product: Trellix HX Console. Trellix HX Console contains an authentication bypass by spoofing vulnerability caused by improper Host header validation. An unauthenticated remote attacker can inject a crafted Host header to bypass authentication and gain access to protected information. This vulnerability can be chained with CVE-2026-107105 and CVE-2026-13403. Required action: Appl…

---

### 5. 🔴 CISA KEV — CVE-2026-52728 — pluginsGLPI GenericObject Improper Control of Generation of Code Vulnerability

**CVE:** `CVE-2026-52728` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 2.1% (percentile 83%)
**KEV:** in catalog, due 2027-01-01 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** pluginsGLPI genericobject: &gt;= 2.12.0, &lt; 2.14.15 → fixed in 2.14.15
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-52728>

> Vendor: pluginsGLPI \| Product: GenericObject. pluginsGLPI GenericObject contains an improper control of generation of code vulnerability in object-type name handling. An authenticated user with permission to update GenericObject object types can inject PHP code into generated locale files, leading to arbitrary code execution in the web-server context. The vulnerability has been observed chained wi…

---

### 6. 🔴 CISA KEV — CVE-2026-13403 — Trellix HX Console Server-Side Request Forgery Vulnerability

**CVE:** `CVE-2026-13403` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.7% (percentile 54%)
**KEV:** in catalog, due 2027-01-02 (3 days left) · 🔎 CISA asks to check for compromise
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-16\)
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** Trellix HX Console: 10.0.5 and all prior versions → no fixed version listed
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-13403>

> Vendor: Trellix \| Product: Trellix HX Console. Trellix HX Console contains a server-side request forgery vulnerability in an unauthenticated PDF generation endpoint. An unauthenticated remote attacker can supply an arbitrary code query parameter that causes server-side requests and permits arbitrary command execution. This vulnerability can be chained with CVE-2026-107101 and CVE-2026-107105. Requ…

---

### 7. 🔴 CISA KEV — CVE-2026-94182 — PaperCut NG/MF Weak Authentication Vulnerability

**CVE:** `CVE-2026-94182` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.8% (percentile 57%)
**KEV:** in catalog, due 2027-01-02 (3 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** PaperCut NG/MF: &gt;= 26.0.0, &lt; 26.0.7; &lt; 25.0.14 → fixed in 26.0.7; 25.0.14 \(by branch\)
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-94182>

> Vendor: PaperCut \| Product: PaperCut NG/MF. PaperCut NG/MF contains a weak authentication vulnerability in its Release Station XML-RPC functionality that can allow an unauthenticated remote attacker to obtain a valid authentication token and access protected application functionality. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-…

---

### 8. 🔴 CISA KEV — CVE-2026-160616 — PaperCut NG/MF Insufficient Granularity of Access Control Vulnerability

**CVE:** `CVE-2026-160616` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.5% (percentile 47%)
**KEV:** in catalog, due 2027-01-13 (14 days left)
**CISA SSVC:** exploitation active · automatable no · technical impact partial
**Affected / Fixed (check your version):** PaperCut NG, MF: &lt; 26.0.8; &lt; 25.0.15 → fixed in 26.0.8
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-160616>

> Vendor: PaperCut \| Product: PaperCut NG/MF. PaperCut NG/MF contains an insufficient granularity of access control vulnerability in an external API that allows an authenticated nonprivileged attacker to modify restricted configuration and security settings. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Upda…

---

### 9. 🔴 CISA KEV — CVE-2026-160618 — PaperCut MF External Control of File Name or Path Vulnerability

**CVE:** `CVE-2026-160618` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.6% (percentile 51%)
**KEV:** in catalog, due 2027-01-13 (14 days left)
**CISA SSVC:** exploitation active · automatable no · technical impact partial
**Affected / Fixed (check your version):** PaperCut NG, MF: &lt; 26.0.8; &lt; 25.0.15 → fixed in 26.0.8
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-160618>

> Vendor: PaperCut \| Product: NG/MF. PaperCut MF contains an external control of file name or path vulnerability that can allow a privileged attacker to write attacker-controlled content to locations writable by the Application Server account. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Updates Based on Ri…

---

### 10. 🔴 CISA KEV — CVE-2026-160619 — PaperCut MF Deserialization of Untrusted Data Vulnerability

**CVE:** `CVE-2026-160619` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 1.5% (percentile 76%)
**KEV:** in catalog, due 2027-01-02 (3 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** PaperCut NG, MF: &lt; 26.0.8; &lt; 25.0.15 → fixed in 26.0.8
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-160619>

> Vendor: PaperCut \| Product: MF. PaperCut MF contains a deserialization of untrusted data vulnerability that can allow an attacker able to place a crafted file in a sensitive location to execute arbitrary code with Application Server privileges. Required action: Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Updates Based on…

---

### 11. 🔴 CISA KEV — brotlic-sys has out-of-bounds write in bundled brotli C decoder

**CVE:** `CVE-2026-111497` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2026-11-10 (⏰ overdue by 50 days)
**Exploited according to:** ENISA / EU CSIRTs network \(2026-12-16\)
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** rust brotlic-sys: &lt; 0.2.3 → fixed in 0.2.3 · go github.com/andybalholm/brotli: &lt; 1.2.7 → fixed in 1.2.7 · npm blink-server: &lt;= 0.1.5 → fixed in 0.1.6 · 16 more in the advisory
**Reference:** <https://github.com/advisories/GHSA-764j-84wf-2r33>

> \`brotlic-sys\` bundles and compiles Google's brotli C library. All releases before 0.2.3 bundle a brotli version affected by CVE-2026-111497, an out-of-bounds write in the decoder's block-switch handling. A crafted brotli stream can corrupt memory, potentially leading to a crash or code execution in applications that decompress untrusted data. Only decompression is affected: \`BrotliDecoder\`, \`Decom…

---

### 12. 🔴 CISA KEV — CVE-2026-161211 — Validator Nu.Validator Improper Control of Generation of Code Vulnerability

**CVE:** `CVE-2026-161211` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 6.3% (percentile 94%)
**KEV:** in catalog, due 2027-01-01 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable yes · technical impact total
**Affected / Fixed (check your version):** validator: &lt; 26.12.22 → fixed in 26.12.22 · nu.validator validator: &lt; 26.12.22 → fixed in 26.12.22 · validator vnu-jar: &lt; 26.12.22 → fixed in 26.12.22
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-161211>

> Vendor: Validator \| Product: Nu.Validator. Validator Nu.Validator contains an improper control of generation of code vulnerability which can allow an unauthenticated remote attacker to supply a malicious schema to an affected checker web service, which can result in arbitrary command execution in the context of the user running the checker service. Required action: Apply mitigations in accordance…

---

### 13. 🔴 CISA KEV — CVE-2020-15175 — Teclib GLPI Files or Directories Accessible to External Parties Vulnerability

**CVE:** `CVE-2020-15175` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 69.8% (percentile 99%)
**Also reported by:** The Hacker News Security <https://thehackernews.com/2026/12/cisa-flags-4-actively-exploited-flaws.html>
**KEV:** in catalog, due 2027-01-01 (2 days left) · 🔎 CISA asks to check for compromise
**CISA SSVC:** exploitation active · automatable no · technical impact total
**Affected / Fixed (check your version):** glpi-project glpi: &lt; 9.5.2 → fixed in 9.5.2
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2020-15175>

> Vendor: GLPI Project / Teclib \| Product: GLPI. Teclib GLPI contains a files or directories accessible to external parties vulnerability in the pluginimage.send.php endpoint. An unauthenticated remote attacker can submit crafted parameters that remove the .htaccess file protecting GLPI's files directory, potentially exposing sensitive files including logs and user sessions and enabling theft of adm…

---

### 14. 🔴 CISA KEV — CVE-2026-149358 — CAREL boss Supervisors Use of Weak Credentials Vulnerability

**CVE:** `CVE-2026-149358` &nbsp;|&nbsp; **Source:** CISA KEV &nbsp;|&nbsp; **Published:** 2026-12-29
**KEV:** in catalog, due 2027-01-01 (2 days left) · 🔎 CISA asks to check for compromise
**Reference:** <https://nvd.nist.gov/vuln/detail/CVE-2026-149358>

> Vendor: CAREL \| Product: boss Supervisors. CAREL boss supervisors contain a use of weak credentials vulnerability that allows a remote attacker with access to the web management interface to use predictable credentials for a built-in privileged account. Successful exploitation can provide administrative access, expose supervision data, and allow changes to settings such as set points, schedules, a…

---

### 15. 🟠 Zero-Day — Critical ByteDance AI Agent Vulnerability Exploited in Attacks

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-30
**Reference:** <https://www.securityweek.com/critical-bytedance-ai-agent-vulnerability-exploited-in-attacks/>

> The max-severity flaw was fixed in UI-TARS source code, but the patch was never pushed to NPM. The post Critical ByteDance AI Agent Vulnerability Exploited in Attacks appeared first on SecurityWeek .

---

### 16. 🟡 High Severity — CISA Urges Immediate Patching of Seven Exploited Vulnerabilities

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-30
**Reference:** <https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/>

> The cybersecurity agency added GLPI, Carel boss, Nu.Validator, Movable Type, SonicWall SMA 1000, and Rocket flaws to the KEV catalog. The post CISA Urges Immediate Patching of Seven Exploited Vulnerabilities appeared first on SecurityWeek .

---

## ⚡ Changed since last run (2)

- 🔴 CVE-2026-107101 entered KEV \(due 2027-01-02\) — CVE-2026-107101 — Trellix HX Console Authentication Bypass by Spoofing Vulnerability <https://nvd.nist.gov/vuln/detail/CVE-2026-107101>
- 📈 CVE-2026-149407 EPSS 1% → 15% \(crossed 10%\)

---

## 🎯 My Stack Highlights

- 🟡 High Severity — Forge: Denial of service via unbounded PBE iteration counts in PKCS#​12 and encrypted private keys — `CVE-2026-161292` — EPSS 1% — `node.js`
- 🟡 High Severity — minimatch: Superlinear Compile-Time CPU DoS in mergeRows via Repeated #mergeKeys Recomputation — `CVE-2026-162207` — EPSS 1% — `node.js`
- 🟡 High Severity — node-tar: Windows Drive Root Bypasses preservePaths False in PackBase.#finish\(\) via Post-Strip winchars.decode\(\) — `CVE-2026-161970` — EPSS <1% — `node.js`, `windows`

---

## 📋 New advisories (13)

_We did not recognise a report of exploitation in our sources. There may still be one._

### 17. 🟠 Zero-Day — Vite+: Repository-controlled vite-plus package executes during shell completion

**CVE:** `CVE-2026-162169` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.3% (percentile 17%)
**CISA SSVC:** exploitation poc · automatable no · technical impact total
**Affected / Fixed (check your version):** npm vite-plus: &gt;= 0.1.15, &lt;= 1.11.0 → fixed in 1.11.1
**Reference:** <https://github.com/advisories/GHSA-h9gv-f842-2hfx>

> Summary Vite+ 1.6.0 dynamically completes task names by launching the project-local \`vite-plus\` CLI. A repository can commit a minimal \`node\_modules/vite-plus/package.json\` and \`node\_modules/vite-plus/dist/bin.js\`; after a user clones the repository, pressing Tab after \`vp run\` or \`vpr\` executes that JavaScript before the user confirms a command or installs dependencies. The same-user code executi…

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

### 22. 🟡 High Severity — HTML Minifier: Cross-site scripting through CSS and JavaScript escapes in attribute values

**CVE:** `CVE-2026-162104` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.4% (percentile 35%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** npm html-minifier: &gt;= 0.6.0, &lt;= 5.6.2 → fixed in 5.6.3 · npm html-minifier-next: &lt;= 9.1.4 → no fixed version listed · npm html-minifier-terser: &lt;= 8.0.0 → no fixed version listed
**Reference:** <https://github.com/advisories/GHSA-xj2w-hgmw-33h3>

> With \`minifyJS\` or \`minifyCSS\`, HTML Minifier could write escaped ampersands in attribute values \(e.g., \`\\u0026#​34;\` in event handlers\) as character references, which browsers decode, so that untrusted text could end the string it’s in and run as code. The same problem affects scripts \(\`minifyJS\`\) and style sheets \(\`minifyCSS\`\) in unencoded \`srcdoc\` attributes, where it can add markup that runs sc…

---

### 23. 🟡 High Severity — Forge: PKCS#​12 and X.509 authentication bypass via ASN.1 BMPString values accepted as OCTET STRINGs

**CVE:** `CVE-2026-161285` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.2% (percentile 8%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** npm node-forge: &lt;= 1.4.5 → fixed in 1.4.6
**Reference:** <https://github.com/advisories/GHSA-gf9w-p28v-g2cc>

> Summary node-forge accepted an ASN.1 BMPString in three places that require an OCTET STRING: chunked PKCS#​7 data in a PKCS#​12 file, the value of an X.509 certificate or CSR extension, and the certificate in a PKCS#​12 certificate bag. A MAC or signature could then match although the parsed data differs from what was authenticated. Fixed in node-forge 1.4.6. Details \`asn1.fromDer\(\)\` returns a BMPStr…

---

### 24. 🟡 High Severity — minimatch: Superlinear Compile-Time CPU DoS in mergeRows via Repeated #mergeKeys Recomputation

**CVE:** `CVE-2026-162207` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.7% (percentile 55%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**My Stack:** `node.js`
**Affected / Fixed (check your version):** npm minimatch: &gt;= 11.0.0, &lt; 11.0.25 → fixed in 11.0.25
**Reference:** <https://github.com/advisories/GHSA-p9q2-3w37-w9wr>

> Summary Under default options \(\`optimizationLevel: 1\`, \`noext: false\`\), \`Minimatch.mergeRows\(\)\` recomputes the full prefix/suffix key matrix via \`this.#mergeKeys\(\)\` inside the per-column loop \(\`for \(let k = 0; k &lt; len; k++\)\`\) on every column \`k\` that merges even a single pair of rows. This is a residual of \`GHSA-cf2h-pxjq-68xw\`: a single \`6.5 KB\` pattern \(\`M=40, d=8\`, within default \`MAX\_PATTERN\_L…

---

### 25. 🟡 High Severity — node-tar: Windows Drive Root Bypasses preservePaths False in PackBase.#finish\(\) via Post-Strip winchars.decode\(\)

**CVE:** `CVE-2026-161970` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-30
**EPSS:** 0.3% (percentile 17%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**My Stack:** `node.js`, `windows`
**Affected / Fixed (check your version):** npm tar: &lt;= 8.2.0 → fixed in 8.2.1
**Reference:** <https://github.com/advisories/GHSA-q375-c72j-q2hj>

> Summary When packing files or directories from disk with \`platform: 'win32'\` and default \`preservePaths: false\`, \`PackBase.#finish\(\)\` in \`src/pack.ts\` calls \`winchars.decode\(\)\` after \`stripAbsolutePath\(\)\`. A source filename or directory starting with a drive letter followed by \`U+F03A\` \(the \`winchars\` encoding of \`:\`\) passes \`stripAbsolutePath\(\)\` without stripping or warning and is then decoded in…

---

### 26. 🟡 High Severity — Forge: Denial of service via unbounded PBE iteration counts in PKCS#​12 and encrypted private keys

**CVE:** `CVE-2026-161292` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.7% (percentile 56%)
**CISA SSVC:** exploitation poc · automatable yes · technical impact partial
**My Stack:** `node.js`
**Affected / Fixed (check your version):** npm node-forge: &lt;= 1.4.4 → fixed in 1.4.5
**Reference:** <https://github.com/advisories/GHSA-6pgf-8pq2-6hv6>

> Summary \`pkcs12.pkcs12FromAsn1\(\)\` and \`pki.decryptPrivateKeyInfo\(\)\` ran key derivation with the iteration count found in the data, with no upper bound. Key derivation is synchronous, so a crafted PKCS#​12 file or encrypted private key of a few hundred bytes blocks the process for hours, and a PKCS#​12 MAC count too long for a JavaScript number never finishes. Fixed in node-forge 1.4.5, which adds \`f…

---

### 27. 🟡 High Severity — Forge: Incomplete PKCS#​7 padding validation in RC2 decryption

**CVE:** `CVE-2026-161308` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.2% (percentile 14%)
**CISA SSVC:** exploitation none · automatable no · technical impact partial
**Affected / Fixed (check your version):** npm node-forge: &lt;= 1.4.4 → fixed in 1.4.5
**Reference:** <https://github.com/advisories/GHSA-2j99-9xr9-8qvj>

> Summary RC2 decryption \(\`forge.rc2\`\) accepted malformed PKCS#​7 padding: only a count larger than the output was rejected, so a zero count, counts larger than a block and mismatched padding bytes were accepted, and up to 255 bytes of plaintext could be silently removed. This affects encrypted private keys and PKCS#​12 files that use RC2. The fix for GHSA-2vgq-wchc-25w7 in 1.4.1 covered AES and DES o…

---

### 28. 🟡 High Severity — OpenTelemetry Go: Malformed OTLP exporter headers can disclose credentials in application logs

**CVE:** `CVE-2026-162195` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 0.3% (percentile 18%)
**Affected / Fixed (check your version):** go go.opentelemetry.io/otel/exporters/otlp/otlplog/otlploggrpc: &gt;= 0.5.0, &lt;= 0.23.0 → fixed in 0.24.0 · go go.opentelemetry.io/otel/exporters/otlp/otlplog/otlploghttp: &gt;= 0.2.0-alpha, &lt;= 0.23.0 → fixed in 0.24.0 · go go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc: &gt;= 0.34.0, &lt;= 1.47.0 → fixed in 1.48.0 · 3 more in the advisory
**Reference:** <https://github.com/advisories/GHSA-g3pw-h497-xqr9>

> Summary During OTLP exporter configuration, malformed header settings can place credentials in diagnostic output. In \`otlploggrpc\` and \`otlploghttp\`, one malformed entry in \`OTEL\_EXPORTER\_OTLP\_HEADERS\` or \`OTEL\_EXPORTER\_OTLP\_LOGS\_HEADERS\` causes an error containing the \*\*entire raw header setting\*\*, including otherwise valid credential headers. The default OpenTelemetry error handler writes that e…

---

### 29. 🟡 High Severity — WooCommerce: Blind SQL Injection in Authenticated Webhook Search API

**CVE:** `CVE-2021-32790` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-29
**EPSS:** 1.3% (percentile 71%)
**Affected / Fixed (check your version):** composer woocommerce/woocommerce: &gt;= 3.3.0, &lt; 3.3.6 → fixed in 3.3.6 · composer woocommerce/woocommerce: &gt;= 3.4.0, &lt; 3.4.8 → fixed in 3.4.8 · composer woocommerce/woocommerce: &gt;= 3.5.0, &lt; 3.5.9 → fixed in 3.5.9 · 20 more in the advisory
**Reference:** <https://github.com/advisories/GHSA-7vx5-x39w-q24g>

> Impact This vulnerability impacts all WooCommerce sites running 3.3.0 or later of the WooCommerce plugin. Malicious actors \(already\) having admin access, or API keys to the WooCommerce site can exploit vulnerable endpoints of \`/wp-json/wc/v3/webhooks\`, \`/wp-json/wc/v2/webhooks\` and other webhook listing API. Read-only SQL queries can be executed using this exploit, while data will not be returned,…

---

## 🏴 Breach disclosures (10)

- **🔓 Leak** — Vail Resorts: 8,945,406 accounts leaked — Breached 2026-12-01 · Dates of birth, Email addresses, Family members' names, Genders +8 more — Have I Been Pwned, 2026-12-30 <https://haveibeenpwned.com/Breach/Vail>
- **📋 State notice** — Vagaro: 71,910 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-10-23 — Washington State Attorney General's Office, 2026-12-21 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Consumer Portfolio Services, Inc.: 71,185 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-11-12 — Washington State Attorney General's Office, 2026-12-18 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Guitar Center, Inc.: 117,924 Washington residents affected — Breach notice, counts Washington residents only · Cyberattack · breach dated 2026-11-27 — Washington State Attorney General's Office, 2026-12-15 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Avant, LLC: 596,917 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-04-08 to 2026-10-26 — Washington State Attorney General's Office, 2026-12-07 <https://www.atg.wa.gov/data-breach-notifications>
- **📋 State notice** — Proliance Surgeons, Inc.: 1,689,801 Washington residents affected — Breach notice, counts Washington residents only · Unauthorized Access · breach dated 2026-07-30 to 2026-09-02 — Washington State Attorney General's Office, 2026-12-01 <https://www.atg.wa.gov/data-breach-notifications>
- **📰 News** — Apache Software Foundation discloses breach, resets credentials — Bleeping Computer, 2026-12-30 <https://www.bleepingcomputer.com/news/security/apache-software-foundation-discloses-breach-resets-credentials/>
- **📰 News** — Slovakia confirms cyberattack on government systems — The Record by Recorded Future, 2026-12-30 <https://therecord.media/slovakia-cyberattack-government-office>
- **📰 News** — ezTaxReturn Data Breach Impacts 2.6 Million People — SecurityWeek, 2026-12-30 <https://www.securityweek.com/eztaxreturn-data-breach-impacts-2-6-million-people/>
- **📰 News** — Apache Software Foundation Breached via Public Syncope Demo, Exposing Backups and Credentials — The Hacker News Security, 2026-12-30 <https://thehackernews.com/2026/12/apache-software-foundation-breached-via.html>

---

## 🧭 Threat context

### ARTEX

ARTEX is an AI pentest framework, released as open source in July 2026. Microsoft says state-backed and criminal actors now abuse it, and that it adds no new attack techniques. The FBI dates malicious use to at least August 2026. Reported ways in include stolen credentials, leaked secrets, password spraying and web app flaws. CrowdStrike says finding ARTEX is not enough to attribute an attack. An ARTEX headline does not mean a zero-day. _(as of 2026-12-23)_

- Source: Microsoft defender guidance <https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/>
- Source: FBI FLASH \(PDF\) <https://www.ic3.gov/CSA/2026/261113.pdf>
- Source: CrowdStrike explainer <https://www.crowdstrike.com/en-us/cybersecurity-101/artificial-intelligence/artex/>
- 📰 Clear Rules, Creative Excuses: What Using ARTEX Teaches Us About Guardrails — Unit 42 \(Palo Alto\), 2026-12-30 <https://unit42.paloaltonetworks.com/what-using-artex-teaches-us-about-guardrails/>

---

## 📦 Malicious packages (248 reports in 7 days)

_Packages that GitHub's advisory database lists as malware. There is usually no CVE. A package that isn't listed here is not known to be safe._

**If you installed a listed version: treat that machine as compromised. From a clean machine, rotate every password, key and token it could reach. Updating or removing the package is not enough.**

| Day (UTC) | npm | pip | rubygems | all |
| --- | --- | --- | --- | --- |
| 2026-12-30 | 26 | 8 | 0 | 34 |
| 2026-12-29 | 65 | 5 | 1 | 71 |
| 2026-12-28 | 69 | 3 | 0 | 72 |
| 2026-12-27 | 9 | 12 | 0 | 21 |
| 2026-12-26 | 2 | 1 | 0 | 3 |
| 2026-12-25 | 4 | 12 | 0 | 16 |
| 2026-12-24 | 16 | 12 | 3 | 31 |

- npm `tdhg-demp` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-x7fg-987r-9p5j>
- npm `by-idb` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-x6p3-v86j-wrfc>
- npm `by-sensors` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-j5rx-m2wr-w8gc>
- npm `by-browser-detector` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-wg7f-5gw3-98hr>
- npm `fcw-dashboard-components` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-xfm8-p7h9-4455>
- npm `user-journey-tracker` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-m9rm-6hf4-4rr2>
- npm `sftc-advance-components` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-f8g9-ggxx-fwr7>
- npm `paasprint-sdk` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-8244-9r4x-jr93>
- npm `ug-env-switch-ball` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-6qrc-vh2m-36wh>
- npm `@semi-bot/semi-theme-vtest1798559758` — \= 1.0.1 · 2026-12-30 · <https://github.com/advisories/GHSA-g6ww-wpw7-27c7>
- npm `@lendtod/baileys` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-c378-8ppx-f5f6>
- npm `@roxylabss/baileys` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-79m5-m7gw-r769>
- npm `@xyora/baileys` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-hj3g-973j-mgx6>
- npm `amber-otter-helper` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-vcr7-9m4q-fhcv>
- npm `amber-otter-helper.remote` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-974c-x9c9-q2qx>
- npm `quiet-pine-helper.remote` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-v9w8-5r5m-3hmc>
- npm `quiet-pine-helper` — all versions · 2026-12-30 · <https://github.com/advisories/GHSA-r7q4-f7pp-jgwp>
- pip `neofetch` — \= 0.1.8 · 2026-12-30 · <https://github.com/advisories/GHSA-4396-w8g5-mwpg>
- pip `fastfetch` — \= 0.1.3; = 0.1.8 · 2026-12-30 · <https://github.com/advisories/GHSA-j9w2-8p8f-wgr5>
- npm `@ironwallet/mcp-server` — \= 1.3.2; = 1.3.1 · 2026-12-30 · <https://github.com/advisories/GHSA-mx29-vmmg-mmhj>

_228 more reports are counted but not listed here._  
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
