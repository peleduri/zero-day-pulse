import re
import unittest

from pulse.report import (_day, _md_code, _md_text, generate_changes_markdown,
                          generate_html_report, generate_markdown_report)


class ReportKevCountTests(unittest.TestCase):
    FINDINGS = [
        {"title": "old KEV via news", "cve_ids": ["CVE-2021-44228"], "in_kev": True,
         "is_zero_day": True, "epss": 0.9443, "epss_percentile": 0.9999, "link": "javascript:alert(1)"},
        {"title": "zero-day", "cve_ids": [], "is_zero_day": True},
    ]

    def test_markdown_counts_in_kev_and_shows_epss(self):
        md = generate_markdown_report(self.FINDINGS, "now")
        self.assertIn("🔴 KEV: 1", md)
        self.assertIn("🟠 Zero-Day: 1", md)
        self.assertIn("**EPSS:** 94.4%", md)
        self.assertNotIn("javascript:", md)

    def test_html_counts_in_kev(self):
        html = generate_html_report(self.FINDINGS, "now")
        self.assertIn('<span class="stat-value kev">1</span>', html)
        self.assertNotIn("javascript:", html)


# Text a feed could carry that must stay plain text in the tracker issue.
HOSTILE = ("News @octocat ![i](https://evil.example/i.png) [Fix](https://evil.example/p)\n\n"
           "# Fake heading\r\rowner/repo#1 GH-7 www.evil.example ~~~ `x` <!-- <b>")
LIVE = ("@octocat", "![i]", "](", "://evil", "www.evil", "#1", "GH-7", "\n# Fake", "\r", "<!--", "<b>")


class MarkdownIsInertTests(unittest.TestCase):
    def _all_sections(self, text=HOSTILE, day="2026-12-20", link="https://ok.example/a"):
        """The hostile value in every section that prints external data."""
        f = {"title": text, "summary": text, "source": text, "published": day, "link": link,
             "cve_ids": ["CVE-2026-0001"], "is_zero_day": True, "stack_match": ["nginx"],
             "in_kev": True, "kev_due_date": day}
        item = {"title": text, "source": text, "detail": text, "published": day, "link": link, "kind": "news"}
        return dict(
            findings=[f], my_stack=["nginx"], breaches=[item],
            changes=[{"kind": "entered_kev", "cve": "CVE-2026-0001", "title": text, "link": link,
                      "kev_due_date": day}],
            campaigns=[{"name": text, "blurb": text, "as_of": day, "headlines": [item],
                        "links": [{"title": text, "url": link}]}],
            scoreboard={"go_live": day, "caveat": text, "windows": {},
                        "top_leads": [{"cve": "CVE-2026-0001", "vendor": text, "source": text,
                                       "lead_days": 3, "link": link}]})

    def _md(self, **kw):
        a = self._all_sections(**kw)
        return generate_markdown_report(a.pop("findings"), "now", **a)

    def test_feed_text_is_inert_in_every_section(self):
        a = self._all_sections()
        for md in (self._md(), generate_changes_markdown(a["changes"])):
            for live in LIVE:
                self.assertNotIn(live, md)
        self.assertIn("`CVE-2026-0001`", md := self._md())
        self.assertIn("**KEV:** in catalog, due 2026-12-20", md)

    def test_bad_link_characters_drop_the_link_everywhere(self):
        for ch in ("\r", "\n", "\x0b", "\x00", "\x85", "\u2028", " ", "<", ">"):
            md = self._md(link=f"https://ok.example/{ch}x")
            self.assertNotIn("ok.example", md, repr(ch))
        self.assertEqual(self._md().count("<https://ok.example/a>"), 6)

    def test_only_real_dates_are_printed(self):
        for bad in ("x\n<!--", "2026-13-45", "<i>soon</i>", "٢٠٢٦-١٢-٠١"):
            a = self._all_sections(text="t", day=bad)
            findings = a.pop("findings")
            for out in (generate_markdown_report(findings, "now", **a),
                        generate_html_report(findings, "now", **a).split("<body>", 1)[1]):
                self.assertNotIn(bad[:10], out)
                self.assertNotIn("due ", out)
                self.assertIn("unknown date", out)
        self.assertEqual(_day("2026-12-20T07:18:08+00:00"), "2026-12-20")

    def test_long_titles_and_summaries_are_cut(self):
        a = self._all_sections(text="A" * 5000)
        a["campaigns"] = a["scoreboard"] = None
        findings = a.pop("findings")
        findings[0]["source"] = a["breaches"][0]["source"] = "S"
        for out in (generate_markdown_report(findings, "now", **a), generate_html_report(findings, "now", **a)):
            runs = {len(m) for m in re.findall(r"A{200,}", out)}
            self.assertLessEqual(runs, {300, 400})
            self.assertIn("A" * 300 + "…", out)
        self.assertNotIn("A" * 301, generate_changes_markdown(a["changes"]))

    def test_ordinary_text_stays_readable_and_is_escaped_once(self):
        self.assertEqual(_md_text("AT&T: CVE-2026-0001 in PAN-OS 11.2 <12"),
                         "AT&amp;T: CVE-2026-0001 in PAN-OS 11.2 &lt;12")
        self.assertEqual(_md_text("8.5 million accounts"), "8.5 million accounts")
        self.assertEqual(_md_code("AT&T"), "`AT&T`")
        self.assertEqual(_md_code("a`b\nc"), "`a'b c`")

    def test_summary_is_one_line_without_heading_marks(self):
        f = {"title": "t", "summary": "### Summary\n\nA bug.\n## Impact\nBad.", "is_zero_day": True}
        self.assertIn("\n> Summary A bug. Impact Bad.\n", generate_markdown_report([f], "now"))

    def test_text_cannot_open_a_block(self):
        for text in ("# h", "- item", "+ item", "1. item", "--- x", "==="):
            self.assertRegex(_md_text(text), r"^\d*\\")


if __name__ == "__main__":
    unittest.main()
