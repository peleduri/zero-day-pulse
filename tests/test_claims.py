"""Exploitation claims, tested on real headlines the pipeline collected."""
import pytest

from pulse.claims import claims_exploitation

CLAIMS = [
    "Critical ServiceNow AI Platform Bug Exploited in Attacks Allows Unauthenticated Code Execution",
    "Critical JetBrains TeamCity flaw exploited to hijack build agents",
    "Hackers Exploit 10 Veeam and OpenEMR Vulnerabilities in Active Cyberattacks",
    "Critical Apache Roller RCE Flaw Under Active Exploitation, No Authentication Required",
    "New Microsoft Exchange Zero-Day CVE-2026-145693 Under Active Attack with No Patch Available",
    "Etherscan Says Attackers Exploited ASP.NET and IIS Flaws to Breach Some Servers",
    "Newly Patched VMware vCenter Flaw Exploited as Zero-Day by Chinese APT",
    "Apple Patches iPhone Zero-Day Vulnerability Suspected of Exploitation in Targeted Attacks",
    "The flaw may have been exploited in sophisticated attacks.",
    "The high-severity use-after-free in Chrome\u2019s XML component is already exploited in attacks.",
    "A use after free flaw is being exploited by hackers",
    "The bug is known to be exploited",
    "The flaw may be exploited in the wild, Google said",
]
NOT_CLAIMS = [
    # the false 21-day "win": the zero-day was a different, earlier bug
    "VMware vCenter Hit by Another Critical 9.8-Rated Auth Bypass Flaw After Zero-Day Exploitation",
    "Broadcom makes no mention of any of the newly disclosed flaws as being exploited in the wild.",
    "We are not aware of any customers being exploited by these vulnerabilities.",
    "If exploited, an unauthenticated attacker could impersonate a build agent.",
    "The flaw could be exploited in the wild by remote attackers.",
    "An attacker exploits the flexibility of GraphQL to overwhelm a server.",
    "Mitigating prompt injection attacks with a layered defense strategy",
    "Unpatched Cacti Zero-Day Enables RCE in Just Four HTTP Requests via Guest Access",
    "Apache Warns of Critical 9.8-Rated Submarine Vulnerability With No Patch Planned",
    "None of the vulnerabilities are labeled as already exploited.",
    "To actively exploit this issue, an attacker would need an authenticated backend account.",
    "It is unclear whether the bug is being exploited",
    "The bug may be exploited by hackers",
    "The bug is not known to be exploited",
]


@pytest.mark.parametrize("text", CLAIMS)
def test_claim(text):
    assert claims_exploitation(text)
    assert claims_exploitation("Patch notes", "Fixes one bug. " + text)


@pytest.mark.parametrize("text", NOT_CLAIMS)
def test_not_a_claim(text):
    assert not claims_exploitation(text)
    assert not claims_exploitation("Patch notes", "Fixes one bug. " + text)


def test_negation_only_cancels_its_own_sentence():
    assert claims_exploitation("", "CVE-1 is not exploited. CVE-2 is actively exploited.")


def test_empty():
    assert not claims_exploitation(None, None)
