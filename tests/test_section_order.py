"""What to patch comes first, our own score last, the same way in both reports."""
import re

import pytest

from pulse.report import generate_html_report, generate_markdown_report

FINDINGS = [{"title": "exploited bug", "cve_ids": ["CVE-2026-1001"], "in_kev": True, "is_zero_day": True,
             "exploited_now": True, "stack_match": ["acme"]},
            {"title": "plain advisory", "cve_ids": ["CVE-2026-1002"], "is_high_severity": True}]
PARTS = dict(
    my_stack=["acme"], changes=[{"kind": "entered_kev", "cve": "CVE-2026-1001"}],
    breaches=[{"kind": "news", "title": "Acme hacked", "link": "https://news.example/a"}],
    scoreboard={"go_live": "2026-11-18", "windows": {}, "caveat": "c"})
ORDER = ["Exploited now", "Changed since last run", "My Stack", "New advisories", "Breach disclosures", "Beat KEV"]


@pytest.mark.parametrize("render", [generate_markdown_report, generate_html_report])
def test_order(render):
    text = render(FINDINGS, "now", **PARTS)
    heads = re.findall(r"^## (.*)|<h2 class=\"section-head[^>]*>(.*?)</h2>", text, re.M)
    heads = [a or b for a, b in heads]
    assert len(heads) == len(ORDER) and all(want in got for want, got in zip(ORDER, heads)), heads


@pytest.mark.parametrize("render", [generate_markdown_report, generate_html_report])
def test_a_quiet_day_still_shows_the_rest(render):
    text = render([], "now", **PARTS)
    assert text.index("No actionable findings") < text.index("Acme hacked") < text.index("🏁 Beat KEV")
