# Zero Day Pulse

> **Generated:** 2026-12-16 08:12 UTC &nbsp;|&nbsp; **Total:** 9 &nbsp;|&nbsp; 🔴 KEV: 2 &nbsp;|&nbsp; 📈 High EPSS: 1 &nbsp;|&nbsp; 🟠 Zero-Day: 1 &nbsp;|&nbsp; 🟡 High: 6 &nbsp;|&nbsp; 🎯 My Stack: 0 &nbsp;|&nbsp; ✨ Enriched: 0

---

## 🏁 Beat KEV

**Last 30 days**  
- All: Counted 18 · Earlier 1 (6%) · Median lead 21d · Max lead 21d · Same day/late 1 · Missed 16
- Edge devices: collecting data since 2026-11-18 — Counted 5 · Earlier 0 · Same day/late 0 · Missed 5
- Excluded: 28 warm-up, 0 old CVEs

**Last 90 days**  
- All: Counted 18 · Earlier 1 (6%) · Median lead 21d · Max lead 21d · Same day/late 1 · Missed 16
- Edge devices: collecting data since 2026-11-18 — Counted 5 · Earlier 0 · Same day/late 0 · Missed 5
- Excluded: 28 warm-up, 0 old CVEs

**Biggest leads (90 days)**

- CVE-2026-123903 Broadcom +21d ← The Hacker News Security <https://thehackernews.com/2026/11/vmware-vcenter-hit-by-another-critical.html>

_Zero-days reported before a CVE ID exists can't be matched and count as missed._

---

## 1. 🔴 CISA KEV — CISA Flags Critical VMware vCenter and ONLYOFFICE Flaws Exploited in Real-World Attacks

**CVE:** `CVE-2026-123903` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-16
**EPSS:** 20.7% (percentile 98%)
**KEV:** in catalog, due 2026-12-18
**Reference:** <https://thehackernews.com/2026/12/cisa-flags-critical-vmware-vcenter-and.html>

> The U.S. Cybersecurity and Infrastructure Security Agency (CISA) on Tuesday added two critical security flaws impacting VMware vCenter and ONLYOFFICE Workspace to its Known Exploited Vulnerabilities (KEV) catalog, citing evidence of active exploitation.

The vulnerabilities are listed below -


  CVE-2026-123903 (CVSS score: 9.8) - An improper authentication vulnerability in vCenter Server&#x27;s

---

## 2. 🔴 CISA KEV — Self-Spreading Worm Exploits Critical ASP.NET RCE Flaw to Infect Microsoft IIS Servers

**CVE:** `CVE-2026-142748` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-15
**EPSS:** 100.0% (percentile 100%)
**KEV:** in catalog, due 2026-12-12 · ☠️ known ransomware use
**Reference:** <https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html>

> Cybersecurity researchers have disclosed details of a self-spreading worm that exploits the newly patched critical Microsoft ASP.NET flaw to breach vulnerable servers.

The worm, according to ESET, exploits CVE-2026-142748 (CVSS score: 9.8), also known as NemesIIS, which allows unauthenticated remote code execution.

&quot;Named NemesIIS Autohunt by its authors, the worm is designed to discover,

---

## 3. 🟠 Zero-Day — US Security Firm Accused of Arming Predator Spyware Maker With Zero-Days

**CVE:** _No CVE_ &nbsp;|&nbsp; **Source:** SecurityWeek &nbsp;|&nbsp; **Published:** 2026-12-15
**Reference:** <https://www.securityweek.com/us-security-firm-accused-of-arming-predator-spyware-maker-with-zero-days/>

> Kryptos Logic allegedly continued supplying exploits to Intellexa even after the spyware maker was blacklisted by the US government. The post US Security Firm Accused of Arming Predator Spyware Maker With Zero-Days appeared first on SecurityWeek .

---

## 4. 🟡 High Severity — Suspected AI Agent Exploits Critical Citrix NetScaler Flaw, Steals Configs in Six-Hour Attack

**CVE:** `CVE-2026-141110` &nbsp;|&nbsp; **Source:** The Hacker News Security &nbsp;|&nbsp; **Published:** 2026-12-15
**EPSS:** 0.8% (percentile 58%)
**Reference:** <https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html>

> An agentic threat actor is exploiting a newly patched critical security flaw impacting Citrix NetScaler Service Virtual Machine (SVM), according to Defused Cyber.

The vulnerability in question is CVE-2026-141110 (CVSS score: 9.4), which allows an unauthenticated attacker to bypass authentication controls and access restricted resources on the appliance.

Successful exploitation of the flaw

---

## 5. 🟡 High Severity — go.qbee.io/transport: Symlink-chain path traversal in TAR extraction

**CVE:** `CVE-2026-55828` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-15
**EPSS:** 0.4% (percentile 33%)
**Reference:** <https://github.com/advisories/GHSA-6jjj-57g2-ph6c>

> ### Summary

go.qbee.io/transport contains an incomplete fix for the symlink-chain path traversal issue previously tracked as GHSA-f9m7-vc86-p6jj / CVE-2026-55828.

While the patch in v1.26.25 successfully blocked the final-symlink overwrite variant, it remained possible to bypass this validation by utilizing an intermediate symlink path component during directory and file extraction. This allowed…

---

## 6. 🟡 High Severity — [NotCVE-2026-0021] Freshermeat Release Tracking Worker SSRF Allows Authenticated Users to Reach Internal Hosts and Capture GitHub Credentials

**CVE:** `CVE-2026-0021` &nbsp;|&nbsp; **Source:** Full Disclosure &nbsp;|&nbsp; **Published:** 2026-12-15
**EPSS:** 0.1% (percentile 1%)
**Reference:** <https://seclists.org/fulldisclosure/2026/Dec/20>

> Posted by advisories on Dec 15 ---------------------------------------------------------------------------- NotCVE Advisory — NotCVE-2026-0021 ---------------------------------------------------------------------------- [-] Summary: Server-side request forgery in the release-tracking worker of Freshermeat, an open-source software directory and release tracker by Cédric Bonhomme, allows an authenti…

---

## 7. 🟡 High Severity — Mint HTTP/1 chunked response decoder allows unbounded memory consumption

**CVE:** `CVE-2026-56810` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-15
**EPSS:** 0.4% (percentile 39%)
**Reference:** <https://github.com/advisories/GHSA-c59h-fq4p-r36r>

> ### Summary

Mint (`Mint.HTTP1`) contains an unbounded-memory denial of service in its chunked transfer-encoding decoder. When decoding a `chunked` response body, Mint buffers every partial fragment of the current chunk in memory and does not release it to the caller until the full declared chunk length has arrived. The chunk size is read straight from the server and parsed with no upper bound, so…

---

## 8. 🟡 High Severity — hpax: Unbounded HPACK integer decoding can cause CPU denial of service

**CVE:** `CVE-2026-58226` &nbsp;|&nbsp; **Source:** GitHub Security Advisories &nbsp;|&nbsp; **Published:** 2026-12-15
**EPSS:** 0.6% (percentile 49%)
**Reference:** <https://github.com/advisories/GHSA-jj2p-32j7-whj2>

> ### Summary

`hpax`, the Elixir HPACK (HTTP/2 header compression) decoder used by the Mint/Bandit ecosystem, decodes HPACK variable-length integers with no cap on the decoded value or the number of continuation octets. An unauthenticated remote attacker who can send an HTTP/2 header block to any server using this decoder can supply a single integer built from a long run of continuation octets, for…

---

## 9. 🟡 High Severity — Apple Patches December 2026, (Tue, Dec 15th)

**CVE:** `CVE-2026-112411` | `CVE-2026-112412` | `CVE-2026-112419` | `CVE-2026-112420` | `CVE-2026-112422` | `CVE-2026-112431` | `CVE-2026-112435` | `CVE-2026-112436` | `CVE-2026-112439` | `CVE-2026-112445` &nbsp;|&nbsp; **Source:** SANS Internet Storm Center &nbsp;|&nbsp; **Published:** 2026-12-15
**EPSS:** 0.4% (percentile 38%)
**Reference:** <https://isc.sans.edu/diary/rss/33626>

> Apple today released another update across its entire OS ecosystem. This update fixes 331 different vulnerabilities. None of the vulnerabilities are labeled as already exploited.

---
