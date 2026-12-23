import base64
import hashlib
import re
import unittest

from pulse.report import _epss_label, _epss_level, generate_html_report, generate_markdown_report


def _body(html):
    # skip the static <style> block so CSS class names don't count as rendered output
    return html.split("<body>", 1)[1]


def _f(**kw):
    base = {"title": "t", "cve_ids": ["CVE-2026-0001"], "source": "s",
            "published": "2026-11-17T00:00:00+00:00", "is_zero_day": True, "epss": None}
    base.update(kw)
    return base


class EpssBadgeTests(unittest.TestCase):
    def test_thresholds(self):
        self.assertEqual(_epss_level(_f(epss=0.5)), "red")
        self.assertEqual(_epss_level(_f(epss=0.1)), "yellow")
        self.assertEqual(_epss_level(_f(epss=0.09)), "grey")
        self.assertEqual(_epss_level(_f(epss=None)), "grey")

    def test_labels(self):
        self.assertEqual(_epss_label(_f(epss=0.61)), "EPSS 61%")
        self.assertEqual(_epss_label(_f(epss=0.001)), "EPSS <1%")
        self.assertEqual(_epss_label(_f(epss=None)), "EPSS n/a")

    def test_badge_in_html(self):
        html = generate_html_report([_f(epss=0.61), _f(epss=0.2), _f(epss=None)], "now")
        self.assertIn('<span class="badge badge-epss epss-red">EPSS 61%</span>', html)
        self.assertIn('<span class="badge badge-epss epss-yellow">EPSS 20%</span>', html)
        self.assertIn('<span class="badge badge-epss epss-grey">EPSS n/a</span>', html)


class KevBadgeTests(unittest.TestCase):
    def test_due_date_and_ransomware(self):
        html = generate_html_report([_f(in_kev=True, kev_due_date="2026-12-05", kev_ransomware=True)], "now")
        self.assertIn("KEV due 2026-12-05", html)
        self.assertIn("badge-ransom", html)
        md = generate_markdown_report([_f(in_kev=True, kev_due_date="2026-12-05", kev_ransomware=True)], "now")
        self.assertIn("**KEV:** in catalog, due 2026-12-05", md)
        self.assertIn("ransomware", md)

    def test_no_kev_badge_without_in_kev(self):
        html = _body(generate_html_report([_f()], "now"))
        self.assertNotIn("badge-kevdue", html)
        self.assertNotIn("badge-ransom", html)


class StatsTests(unittest.TestCase):
    FINDINGS = [
        _f(in_kev=True, epss=0.9, stack_match=["nginx"]),
        _f(is_kev=True, epss=0.5),
        _f(epss=0.49, stack_match=["eks"]),
        _f(epss=None),
    ]

    def _stat(self, html, label):
        m = re.search(r'<span class="stat-value[^"]*">(\d+)</span><span class="stat-label">'
                      + re.escape(label) + "</span>", html)
        return int(m.group(1)) if m else None

    def test_counts_with_stack(self):
        html = generate_html_report(self.FINDINGS, "now", my_stack=["nginx", "eks"])
        self.assertEqual(self._stat(html, "In KEV"), 2)
        self.assertEqual(self._stat(html, "High EPSS"), 2)
        self.assertEqual(self._stat(html, "My Stack"), 2)
        self.assertEqual(self._stat(html, "Total"), 4)
        md = generate_markdown_report(self.FINDINGS, "now", my_stack=["nginx", "eks"])
        self.assertIn("📈 High EPSS: 2", md)
        self.assertIn("🎯 My Stack: 2", md)

    def test_no_stack_output_when_my_stack_empty(self):
        # stale stack_match values on findings must not leak out when my_stack is empty
        for stack in (None, []):
            html = _body(generate_html_report(self.FINDINGS, "now", my_stack=stack))
            md = generate_markdown_report(self.FINDINGS, "now", my_stack=stack)
            self.assertIsNone(self._stat(html, "My Stack"))
            self.assertEqual(self._stat(html, "High EPSS"), 2)
            for needle in ("My Stack", "badge-stack", "stack-section", "All Findings"):
                self.assertNotIn(needle, html)
            self.assertNotIn("My Stack", md)


class MyStackSectionTests(unittest.TestCase):
    FINDINGS = [  # already in the main sort order; titles name the expected stack position
        _f(title="no-match", in_kev=True, epss=0.99, stack_match=[]),
        _f(title="S4 zd-no-epss", epss=None, stack_match=["a"], published="2026-11-17"),
        _f(title="S5 not-zd-no-epss", epss=None, is_zero_day=False, stack_match=["a"], published="2026-11-18"),
        _f(title="S3 low-epss", epss=0.05, stack_match=["a"]),
        _f(title="S1 kev-low-epss", in_kev=True, epss=0.01, stack_match=["a", "b"]),
        _f(title="S2 high-epss", epss=0.8, stack_match=["b"]),
        _f(title="S6 older", epss=None, is_zero_day=False, stack_match=["a"], published="2026-11-01"),
    ]
    EXPECTED = ["S1 kev-low-epss", "S2 high-epss", "S3 low-epss", "S4 zd-no-epss",
                "S5 not-zd-no-epss", "S6 older"]

    def _order(self, text, titles):
        return sorted(titles, key=text.index)

    def test_html_section_order_and_full_list_unchanged(self):
        html = _body(generate_html_report(self.FINDINGS, "now", my_stack=["a", "b"]))
        exploited, tail = html.split('<section class="section stack-section">', 1)
        stack_part, rest = tail.split("</section>", 1)
        all_part = exploited + rest
        self.assertIn("Exploited now", exploited)
        self.assertIn("New advisories", rest)
        self.assertNotIn("no-match", stack_part)
        self.assertEqual(self._order(stack_part, self.EXPECTED), self.EXPECTED)
        # grouped into exploited now / new advisories, input order kept inside each
        all_titles = [f["title"] for f in self.FINDINGS if f.get("in_kev")]
        all_titles += [f["title"] for f in self.FINDINGS if not f.get("in_kev")]
        self.assertEqual(self._order(all_part, all_titles), all_titles)
        self.assertIn('<span class="badge badge-stack">b</span>', html)
        self.assertIn("stack-head", html)

    def test_markdown_highlights_follow_exploited_now(self):
        md = generate_markdown_report(self.FINDINGS, "now", my_stack=["a", "b"])
        self.assertIn("## 🎯 My Stack Highlights", md)
        full, tail = md.split("## 🎯 My Stack Highlights", 1)
        self.assertIn("Exploited now", full)
        top, rest = tail.split("## 📋 New advisories", 1)
        self.assertIn("no-match", full + rest)
        self.assertEqual(self._order(top, self.EXPECTED), self.EXPECTED)
        self.assertNotIn("no-match", top)
        self.assertIn("**My Stack:** `a`, `b`", full)

    def test_no_section_when_no_matches(self):
        findings = [_f(stack_match=[])]
        html = _body(generate_html_report(findings, "now", my_stack=["nginx"]))
        self.assertNotIn("stack-section", html)
        self.assertIn('<span class="stat-value stack">0</span>', html)
        md = generate_markdown_report(findings, "now", my_stack=["nginx"])
        self.assertNotIn("My Stack Highlights", md)


class SafetyTests(unittest.TestCase):
    EVIL = _f(title='<script>alert("x")</script>', summary="<img src=x onerror=alert(1)>",
              source="<b>src</b>", in_kev=True, kev_due_date="<i>soon</i>", stack_match=["<x>"],
              link="https://v.example/'onmouseover='x\"'><a><svg/onload=1>")

    def test_html_escapes_everything(self):
        html = generate_html_report([self.EVIL], "now", my_stack=["<x>"])
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt;", html)
        for raw in ("<img", "<b>src", "<i>soon", "<svg", "<x>", "'onmouseover='", '"><a>'):
            self.assertNotIn(raw, html)

    def test_markdown_escapes_title(self):
        md = generate_markdown_report([self.EVIL], "now", my_stack=["<x>"])
        self.assertNotIn("<script>", md)
        self.assertNotIn("<img", md)
        self.assertIn("&lt;script&gt;", md)

    def test_no_external_assets(self):
        html = generate_html_report([self.EVIL, _f(epss=0.7)], "now",
                                    repo_url="https://github.com/o/r", my_stack=["<x>"])
        self.assertEqual(len(re.findall(r"(?i)<script\b", html)), 1)  # ours: see CspTests
        # the only links are our own feeds, by relative path
        self.assertNotRegex(html, r'(?i)<link\b(?! rel="alternate" type="application/atom\+xml"'
                                  r' title="[\w ]+" href="feeds/[a-z]+\.xml">)')
        self.assertNotRegex(html, r"(?i)\bsrc\s*=\s*[\"']?\s*(https?:)?//")
        self.assertNotRegex(html, r"(?i)@import|url\(")

    def test_unsafe_repo_url_not_linked(self):
        html = generate_html_report([], "now", repo_url="javascript:alert(1)")
        self.assertNotIn("javascript:", html)


class CspTests(unittest.TestCase):
    def _pages(self):
        # with and without findings: the page template is built differently
        yield generate_html_report([], "now")
        yield generate_html_report([SafetyTests.EVIL, _f(epss=0.7)], "2026-12-23 15:47 UTC", my_stack=["<x>"],
                                   repo_url="https://github.com/o/r")

    def test_only_our_script_and_style_and_their_hashes_match(self):
        for html in self._pages():
            csp = re.findall(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)">', html)
            self.assertEqual(len(csp), 1)
            policy = dict(d.strip().split(" ", 1) for d in csp[0].split(";"))
            for tag, directive in (("script", "script-src"), ("style", "style-src")):
                found = re.findall(rf"(?is)<{tag}\b[^>]*>(.*?)</{tag}>", html)
                self.assertEqual(len(found), 1)
                self.assertEqual(len(re.findall(rf"(?i)<{tag}\b", html)), 1)
                digest = base64.b64encode(hashlib.sha256(found[0].encode()).digest()).decode()
                self.assertEqual(policy[directive], f"'sha256-{digest}'")
            self.assertEqual(policy["default-src"], "'none'")
            self.assertNotIn("unsafe", csp[0])
            # the policy must come before anything it governs, and would block these
            self.assertLess(html.index("Content-Security-Policy"), html.index("<style"))
            self.assertNotRegex(html, r"(?i)<[a-z][^>]*\s(style|on[a-z]+)\s*=")

    def test_stale_banner_is_hidden_until_the_script_shows_it(self):
        html = generate_html_report([], "2026-12-23 15:47 UTC")
        self.assertRegex(html, r'<div id="stale"[^>]* hidden>')
        self.assertIn('<time id="generated" datetime="2026-12-23T15:47Z">2026-12-23 15:47 UTC</time>', html)
        self.assertIn("13 * 3600000", html)


if __name__ == "__main__":
    unittest.main()
