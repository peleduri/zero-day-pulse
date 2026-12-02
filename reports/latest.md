# Zero Day Pulse

> **Generated:** 2026-12-02 09:38 UTC &nbsp;|&nbsp; **Total:** 25 &nbsp;|&nbsp; 🔴 KEV: 0 &nbsp;|&nbsp; 📈 High EPSS: 1 &nbsp;|&nbsp; 🟠 Zero-Day: 3 &nbsp;|&nbsp; 🟡 High: 22 &nbsp;|&nbsp; 🎯 My Stack: 5 &nbsp;|&nbsp; ✨ Enriched: 0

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

## ⚡ Changed since last run (14)

- 📈 CVE-2026-102764 EPSS 3% → 61% (crossed 50%)
- 📈 CVE-2026-109618 EPSS 45% → 100% (crossed 50%)
- 📈 CVE-2026-109619 EPSS 21% → 100% (crossed 50%)
- 📈 CVE-2026-123903 EPSS 9% → 21% (crossed 10%)
- 📈 CVE-2026-129448 EPSS 24% → 52% (crossed 50%)
- 📈 CVE-2026-40217 EPSS 21% → 83% (crossed 50%)
- 📈 CVE-2026-59309 EPSS 2% → 56% (crossed 50%)
- 📈 CVE-2026-59726 EPSS 6% → 36% (crossed 10%)
- 📈 CVE-2026-76461 EPSS 3% → 40% (crossed 10%)
- 📈 CVE-2026-90436 EPSS 7% → 60% (crossed 50%)
- 🎯 New My Stack hit: CVE-2026-123125 [linux] — Symfony: Ip Constraint public/private Modes Accept IPv4-Mapped and IPv4-Compatible IPv6 Addresses: SSRF Filter Bypass <https://github.com/advisories/GHSA-4qpf-57w4-m3wc>
- 🎯 New My Stack hit: CVE-2026-140014 [windows] — cookie: Private cookie nonces can repeat in processes that fork <https://github.com/advisories/GHSA-8wcq-xq25-7fhm>
- 🎯 New My Stack hit: CVE-2026-140099 [node.js] — Forge: RSA multi-prime private keys are read as two-prime keys, and signatures leak a factor of the modulus <https://github.com/advisories/GHSA-w73w-hhm4-q25p>
- 🎯 New My Stack hit: CVE-2026-140244 [docker] — node-tar: Symlink containment bypass via nested symlink + &#x27;..&#x27; (lexical linkpath check) <https://github.com/advisories/GHSA-mhqm-9wj8-w7r4>

---

## 🎯 My Stack Highlights

- 🟡 High Severity — Vulnerabilities in nginx Affecting Cisco Products: November 2026 — `CVE-2026-113425`, `CVE-2026-121810`, `CVE-2026-123007`, `CVE-2026-123633`, `CVE-2026-123634` — EPSS 46% — `nginx`
- 🟡 High Severity — cookie: Private cookie nonces can repeat in processes that fork — `CVE-2026-140014` — EPSS <1% — `windows`
- 🟡 High Severity — Forge: RSA multi-prime private keys are read as two-prime keys, and signatures leak a factor of the modulus — `CVE-2026-140099` — EPSS <1% — `node.js`
- 🟡 High Severity — Symfony: Ip Constraint public/private Modes Accept IPv4-Mapped and IPv4-Compatible IPv6 Addresses: SSRF Filter Bypass — `CVE-2026-123125` — EPSS <1% — `linux`
- 🟡 High Severity — node-tar: Symlink containment bypass via nested symlink + &#x27;..&#x27; (lexical linkpath check) — `CVE-2026-140244` — EPSS n/a — `docker`

---

## 1. 🟠 Zero-Day — CISA orders federal agencies to patch HFS servers by Thursday

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Bleeping Computer &nbsp;|&nbsp; **Published:** 2026-12-01
**Reference:** <https://www.bleepingcomputer.com/news/security/cisa-orders-feds-to-patch-critical-hfs-flaw-exploited-in-attacks-by-thursday/>

> The US Cybersecurity and Infrastructure Security Agency (CISA) ordered government agencies on Monday to patch a critical Rejetto HFS (HTTP File Server) flaw that hackers are exploiting in the wild. [...]

---

## 2. 🟠 Zero-Day — Android Setup Wizard pre-provisioned state escape (Pixel, Samsung, Motorola, others), unpatched, vendor Won&#x27;t Fix

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Full Disclosure &nbsp;|&nbsp; **Published:** 2026-12-01
**Reference:** <https://seclists.org/fulldisclosure/2026/Dec/3>

> Posted by Major Johnson on Dec 01 Hi all, I&#x27;m publishing research on escaping the Android Setup Wizard (OOBE) before a device is provisioned. Google closed my report as Won&#x27;t Fix, and current retail devices are still affected. Summary On a new or factory-reset device, three independent entry vectors leave the device in a pre-provisioned state (user_setup_complete=0, device_provisioned=0)…

---

## 3. 🟠 Zero-Day — 0day Rubbish batch 19 - 7 advisories (2 unauthenticated) in closed-source products

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** Full Disclosure &nbsp;|&nbsp; **Published:** 2026-12-01
**Reference:** <https://seclists.org/fulldisclosure/2026/Dec/1>

> Posted by disclosure via Fulldisclosure on Dec 01 Hello, We are publishing a batch of seven advisories in closed-source products. Each ships a full root-cause analysis and a working proof of concept; details are in the linked pages and in the repository. Summary: 1. Moxa MGate 5121 - CVSS 9.8 unauthenticated root command execution through the local-log clear page&#x27;s diff action https://0day-ru…

---

## 4. 🟡 High Severity — node-tar parses PAX extended headers by newline-splitting instead of length-delimiting, causing record dropping and forged-field injection

**CVE:** `CVE-2026-140235` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-02
**Reference:** <https://github.com/advisories/GHSA-rgjp-p5j7-w36x>

> ### Summary
node-tar parses POSIX pax extended headers by splitting the header body on every newline and validating each resulting line&#x27;s length prefix, instead of consuming length-delimited records as the format specifies. A record whose value contains a newline (which occurs legitimately whenever an archived filename contains a newline) is mishandled two ways: the true record is dropped (th…

---

## 5. 🟡 High Severity — node-tar: Symlink containment bypass via nested symlink + &#x27;..&#x27; (lexical linkpath check)

**CVE:** `CVE-2026-140244` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-02
**My Stack:** `docker`
**Reference:** <https://github.com/advisories/GHSA-mhqm-9wj8-w7r4>

> ### Summary

node-tar checks that a symlink&#x27;s target stays inside `cwd`, but the check is lexical. It runs `path.resolve(dirname, linkpath)`, which collapses `..` without following symlinks. Entry 1 `s1 -&gt; .` is accepted because its target is cwd. Entry 2 `s2 -&gt; s1/../secret.txt` resolves lexically to `&lt;cwd&gt;/secret.txt` and is accepted too. On disk the kernel resolves `s1` to cwd …

---

## 6. 🟡 High Severity — node-tar: Symlink linkpath containment bypass via entry paths ending in &#x27;/.&#x27;

**CVE:** `CVE-2026-140245` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-02
**Reference:** <https://github.com/advisories/GHSA-jmj2-9c5q-vw73>

> ### Summary

A relative symlink linkpath is validated against path.posix.dirname(entry.path) but created at path.resolve(cwd, entry.path). An entry named &#x27;x/.&#x27; shifts the check&#x27;s base one level shallower, so one &#x27;..&#x27; is absorbed by the check and the link still escapes the extraction directory, with default options and no warning. Regression in 7.5.5-7.5.22 (introduced by t…

---

## 7. 🟡 High Severity — node-tar: Symlink target escapes the extraction directory through an in-archive symlink chain

**CVE:** `CVE-2026-140249` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-02
**Reference:** <https://github.com/advisories/GHSA-4pf9-5fpx-xmr6>

> ### Summary

Summary
With default options, tar.x() in tar 7.5.5 through 7.5.23 (the latest release) creates a symbolic link that points outside the extraction directory, and raises no warning. The archive needs only a directory and two symlinks. This breaks the README&#x27;s listed protection that &quot;Link and SymbolicLink entries are not allowed to target locations outside of the extraction fol…

---

## 8. 🟡 High Severity — node-tar: Symlink containment bypass via chained symlinks lets tar.x() create links that resolve outside the extraction directory (regression since 7.5.5)

**CVE:** `CVE-2026-140250` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-02
**Reference:** <https://github.com/advisories/GHSA-3wwj-8j6r-q339>

> ### Summary

With default options, `tar.x()` in `tar@7.5.22` (and every release since 7.5.5) extracts a symbolic link that resolves outside the extraction directory when the link target passes through another symlink from the same archive and then uses `..` — for example `sub/up -&gt; ..` followed by `esc -&gt; sub/up/..`. Both symlink-target checks collapse `..` lexically before considering symli…

---

## 9. 🟡 High Severity — Addressable URI#hostname strips brackets from hosts that aren&#x27;t IP literals

**CVE:** `CVE-2026-141535` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**Reference:** <https://github.com/advisories/GHSA-c7j3-jq7p-v3pr>

> ### Impact

`Addressable::URI.parse` accepts a host in brackets even when the text inside isn&#x27;t an IPv6 address or an IPvFuture literal, such as `http://[127.0.0.1]/` or `http://[localhost]/`. `#host` keeps the brackets, but `#hostname` strips them, so code that checks `host` and connects to `hostname` checks one name and connects to another. `Net::HTTP` connects to `hostname` when given an A…

---

## 10. 🟡 High Severity — Addressable::Template#match and #extract take variable names from the URI, so a URI can add or reassign variables

**CVE:** `CVE-2026-141524` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**Reference:** <https://github.com/advisories/GHSA-q5vw-6v74-fg2g>

> ### Impact

`Addressable::Template#match` and `#extract` take the name of a variable in a `;`, `?` or `&amp;` expression from the URI, not from the template, when the variable isn&#x27;t exploded. The template `/search{?q}` matches `/search?admin=true` and gives `{&quot;q&quot; =&gt; nil, &quot;admin&quot; =&gt; &quot;true&quot;}`: the mapping has a variable the template doesn&#x27;t have, and `q`…

---

## 11. 🟡 High Severity — CVE-2026-114938 Portfolio Status: Impact of Java Vulnerability (CVE-2026-114938) on Palo Alto Networks Products (Severity: CRITICAL)

**CVE:** `CVE-2026-114938` &nbsp;|&nbsp; **Source:** Palo Alto Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 72.5% (percentile 99%)
**Reference:** <https://security.paloaltonetworks.com/CVE-2026-114938>

---

## 12. 🟡 High Severity — Addressable pure IDNA implementation skips the nameprep bidi rule, so hosts under different domains can display identically

**CVE:** `CVE-2026-141530` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**Reference:** <https://github.com/advisories/GHSA-fccw-gx6q-mh6c>

> ### Impact

Nameprep, part of IDNA2003, requires a label with a right-to-left character to have no left-to-right characters, and to start and end with a right-to-left character (Section 6 of RFC 3491 and Section 6 of RFC 3454). Without the rule, two strings with the same characters in a different order can display identically. `Addressable::IDNA.to_unicode` in the pure-Ruby IDNA implementation, an…

---

## 13. 🟡 High Severity — Symfony: Ip Constraint public/private Modes Accept IPv4-Mapped and IPv4-Compatible IPv6 Addresses: SSRF Filter Bypass

**CVE:** `CVE-2026-123125` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.2% (percentile 11%)
**My Stack:** `linux`
**Reference:** <https://github.com/advisories/GHSA-4qpf-57w4-m3wc>

> ### Description

`Symfony\Component\Validator\Constraints\IpValidator` decides the public, private and reserved classification for the `Ip` constraint&#x27;s filtered modes solely from PHP&#x27;s `FILTER_FLAG_NO_PRIV_RANGE` and `FILTER_FLAG_NO_RES_RANGE` flags, with no second check.

Those flags are an incomplete basis for this purpose, in two ways.

**Whole ranges are covered by neither flag.** `…

---

## 14. 🟡 High Severity — Symfony: ScopingHttpClient Sends the Credentials of Its Default Scope to Other Origins Through Network-Path References

**CVE:** `CVE-2026-121971` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.3% (percentile 26%)
**Reference:** <https://github.com/advisories/GHSA-gq53-v8w2-gjhj>

> ### Description

`ScopingHttpClient` applies the options of a scope, such as `auth_bearer`, `auth_basic`, `headers` or `local_cert`, to the URLs that match that scope only. A relative URL is resolved against the `base_uri` of the default scope, and the options of that scope were merged before the URL was resolved. A network-path reference such as `//evil.example/steal` carries its own host: it res…

---

## 15. 🟡 High Severity — Symfony: ObjectNormalizer Dotted-Key Property-Path Traversal Bypasses #[Ignore] on Nested Objects

**CVE:** `CVE-2026-122053` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.3% (percentile 28%)
**Reference:** <https://github.com/advisories/GHSA-hqp2-7rr8-hf26>

> ### Description

`ObjectNormalizer::isAllowedAttribute()` treats any attribute name containing `.` (and, from 6.4, `[`) as writable, and `setAttributeValue()` hands the name straight to `PropertyAccessor::setValue()`, which parses it as a property path and traverses into the nested object.

A payload key such as `customer.admin` therefore writes to `$order-&gt;customer-&gt;admin`, bypassing the `#…

---

## 16. 🟡 High Severity — NATS Server: Denial of service via repeated pre-authentication leafnode INFO messages

**CVE:** `CVE-2026-58250` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.5% (percentile 45%)
**Reference:** <https://github.com/advisories/GHSA-3g5q-cfh2-cq67>

> ### Background

NATS.io is a high performance open source pub-sub distributed communication technology, built for the cloud, on-premise, IoT and edge computing.

The NATS Server supports leafnode connections between servers.

### Problem Description

An unauthenticated peer with network access to a leafnode listener with compression enabled could crash the server during the pre-authentication leaf…

---

## 17. 🟡 High Severity — Vulnerabilities in nginx Affecting Cisco Products: November 2026

**CVE:** `CVE-2026-113425` | `CVE-2026-121810` | `CVE-2026-123007` | `CVE-2026-123633` | `CVE-2026-123634` &nbsp;|&nbsp; **Source:** Cisco Security Advisories (PSIRT) &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 46.1% (percentile 99%)
**My Stack:** `nginx`
**Reference:** <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerabilities%20in%20nginx%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>

> On November 18, 2026, nginx announced the availability of a fix for multiple critical vulnerabilities in nginx that could lead to remote code execution. These vulnerabilities affect nginx releases 1.9.5 through 1.31.8 and is fixed in releases 1.31.9 (mainline) and 1.30.7 (stable). These vulnerabilities were identified by the following CVEs: CVE-2026-113425: NGINX ngx_mail_proxy_module vulnerabilit…

---

## 18. 🟡 High Severity — cookie: Private cookie nonces can repeat in processes that fork

**CVE:** `CVE-2026-140014` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.4% (percentile 40%)
**My Stack:** `windows`
**Reference:** <https://github.com/advisories/GHSA-8wcq-xq25-7fhm>

> ## Who is affected

Only applications that call `fork()` and then add private (encrypted) cookies on the thread that forked, in more than one of the resulting processes. This is an uncommon way to deploy a Rust web application. In particular:

 * **Rocket is not affected.**
 * **axum is not affected as normally run.** It is affected only when an application forks worker processes itself and runs e…

---

## 19. 🟡 High Severity — Forge: RSA multi-prime private keys are read as two-prime keys, and signatures leak a factor of the modulus

**CVE:** `CVE-2026-140099` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.3% (percentile 22%)
**My Stack:** `node.js`
**Reference:** <https://github.com/advisories/GHSA-w73w-hhm4-q25p>

> ### Summary

`pki.privateKeyFromPem()` and `pki.privateKeyFromAsn1()` ignore the RSAPrivateKey version and the otherPrimeInfos field, so a multi-prime RSA key is read with only its first two primes. Signatures made with such a key are invalid, and each one reveals a factor of the modulus to anyone who sees it. Fixed in node-forge 1.4.4.

### Details

RFC 8017 (A.1.2) allows RSA private keys with m…

---

## 20. 🟡 High Severity — Terser: Input sourcemap sourcesContent leaks, revealing input source code

**CVE:** `CVE-2026-140012` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.4% (percentile 41%)
**Reference:** <https://github.com/advisories/GHSA-6jpm-p5cq-9q44>

> ### Impact

Leakage of user source code, which may include comments, constants with secret tokens, etc.

When using Terser with an input sourcemap (sourceMap.content), and this input sourcemap has original source information (`sourcesContent`), Terser leaks this `sourcesContent` into the output, even when the user specified `includeSources: false` to opt-out.

### Details

To help developers debug…

---

## 21. 🟡 High Severity — http-proxy-middleware smuggles a second request when fixRequestBody runs before body arrival

**CVE:** `CVE-2026-140103` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.5% (percentile 45%)
**Reference:** <https://github.com/advisories/GHSA-vp89-2qrg-8fwc>

> ### Summary

`fixRequestBody` treats `req.readableLength === 0` as proof that a body parser consumed the request body. The same value is observed before any body byte has arrived. An unauthenticated client can therefore send the request headers first, wait one event-loop turn, and then send a body containing a complete second HTTP request.

When a body-parser 1.x parser declined the declared media…

---

## 22. 🟡 High Severity — minimatch: minimatch.escape() output matches more or less than the literal input

**CVE:** `CVE-2026-140006` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.3% (percentile 23%)
**Reference:** <https://github.com/advisories/GHSA-c859-jr93-m5j4>

> ### Summary

`minimatch.escape()` is documented to &quot;Escape all magic characters in a glob pattern, so that it will only ever match literal strings.&quot; (README, section `minimatch.escape(pattern, options = {})`). In minimatch 11.0.5 (latest release; `main` is at the `v11.0.5` tag, commit `ea0a4a6`) four classes of input break that contract:

1. A leading `!` is left unescaped. `escape(&#x27…

---

## 23. 🟡 High Severity — Bahmni-Core: Path traversal enables arbitrary file write via admin CSV import

**CVE:** `CVE-2026-63194` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 0.5% (percentile 44%)
**Reference:** <https://github.com/advisories/GHSA-pmw7-2mfv-4592>

> ### Impact
Insufficient validation of input paths during the admin CSV import process allows for potential arbitrary file write.

### Patches
Patches should be applied to bahmnicore-omod versions 0.93 and above.

### Workarounds
1. On the ingress-controller or proxy block/restrict access to /openmrs/ws/rest/v1/bahmnicore/admin/upload/* onto trusted IP addresses. 
2. Until application of the patche…

---

## 24. 🟡 High Severity — Google and Anthropic AI Found an 18-Year-Old UEFI Flaw That Can Bypass Secure Boot

**CVE:** `CVE-2026-97631` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 1.4% (percentile 74%)
**Reference:** <https://thehackernews.com/2026/12/google-and-anthropic-ai-found-18-year.html>

> AI models at Google and Anthropic independently found a critical flaw in EDK II&#x27;s network-boot code months before its October disclosure, the two companies said in accounts published last week and on Monday.

The 18-year-old bug, tracked as CVE-2026-97631, allows an attacker who can reach a machine over the network while it boots to run code on it before the operating system loads. In lab

---

## 25. 🟡 High Severity — Vulnerability in PHP Affecting Cisco Products: November 2026

**CVE:** `CVE-2026-126714` &nbsp;|&nbsp; **Source:** Cisco Security Advisories (PSIRT) &nbsp;|&nbsp; **Published:** 2026-12-01
**EPSS:** 31.6% (percentile 98%)
**Reference:** <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerability%20in%20PHP%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>

> On November 19, 2026, the PHP Foundation announced the availability of security fixes that address a critical vulnerability that could lead to remote code execution. This vulnerability is identified by CVE-2026-126714. For information about this vulnerability, see the advisory GHSA-fm2m-fjf5-v3cp . This vulnerability is being referenced as phpAfterShell . For information about Splunk products and …

---
