"""Does an entry's own text say a vulnerability IS being exploited?

"Zero-day keyword" and "exploitation claim" are different questions. The zero-day
list also holds topics ("prompt injection", "unpatched") that say nothing about
attacks, and it misses plain wording such as "Exploited in Attacks". Beat KEV
needs the second question answered, and a false win costs more than a false miss,
so anything hedged, negated or about an earlier bug does not count.

A vendor saying a bug "may have been exploited" does count: that is how Apple and
others announce attacks. "Could be exploited" is only a severity statement.
"""
import re

_ACTORS = (r"(?:hackers|attackers|threat actors|cybercriminals|criminals|adversaries|"
           r"ransomware (?:gangs?|groups?|operators?|actors?)|(?:state|nation)[- ](?:backed|sponsored|linked) \w+|"
           r"\w+-(?:linked|nexus) (?:hackers?|actors?|group))")

_CLAIM_RE = re.compile("|".join((
    r"\bactive(?:ly)?\s+(?:being\s+)?(?:exploit\w*|attack(?:ed|s)?)\b",
    r"\bexploit(?:ed|ation|ing)\s+in\s+(?:the\s+wild|(?:\w+\s+){0,3}attacks?)\b",
    r"\b(?:is|are|was|were|been|being|already|now)\s+(?:being\s+|also\s+|already\s+)*exploited\b",
    r"\b(?:flaws?|bugs?|vulnerabilit(?:y|ies)|zero-?days?)\s+(?:also\s+|now\s+)?exploited\b",
    r"\bexploited\s+(?:as|by)\s+(?:an?\s+)?(?:0-?day|zero[- ]day|" + _ACTORS + r")",
    r"\b" + _ACTORS + r"\s+(?:(?:are|have|now|been|actively|also)\s+)*exploit(?:s|ed|ing)?\b",
    r"\battacks?\s+(?:that\s+)?exploit(?:s|ing)?\b",
    r"\b(?:detected|observed|confirmed|suspected|evidence of|reports of|reported)\s+(?:in-the-wild\s+)?exploitation\b",
    r"\bknown\s+to\s+be\s+(?:actively\s+)?exploited\b",
    r"\bsuspected\s+of\s+(?:active\s+)?exploitation\b",
    r"\b(?:0-?day|zero[- ]day)\s+(?:exploitation|attacks?)\b",
)), re.IGNORECASE)

# Actors are plural on purpose: "an attacker exploits X by ..." describes a weakness.

# Cancels a claim in the same sentence.
_NOT_RE = re.compile("|".join((
    r"\b(?:no|not|none|without|never|nor|unaware|isn't|aren't|wasn't|weren't|hasn't|haven't)\b[^.;]{0,90}\bexploit",
    r"\bexploit\w*[^.;]{0,40}\b(?:is|was|has)\s+not\b",
    r"\b(?:if|when|once|unless|until|before)\s+(?:\w+\s+){0,3}exploit",
    r"\b(?:could|can|might|would|likely to)\s+(?:\w+\s+){0,3}(?:be\s+)?exploit",
    # "may HAVE BEEN exploited" counts, and so does "may be exploited in the wild"
    r"\bmay\s+(?:also\s+|potentially\s+)?be\s+exploited\b(?!\s+in\s+the\s+wild)",
    r"\b(?:whether|unclear if|unknown if)\b[^.;]{0,90}\bexploit",
    r"^\W*to\s+(?:\w+\s+){0,2}exploit",     # "To actively exploit this issue, an attacker needs ..."
)), re.IGNORECASE)

# "Another critical flaw AFTER zero-day exploitation" is about the earlier bug.
# The lookahead keeps "use-after-free", which would otherwise hide the rest of its clause.
_BACKGROUND_RE = re.compile(r"\b(?:after(?![- ]free\b)|following|since)\b[^.;,]*", re.IGNORECASE)
_SENTENCE_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"'(\[])|\n+")


def claims_exploitation(title: str, summary: str = "") -> bool:
    """True if any sentence of the title or summary plainly says it is exploited."""
    for sentence in [str(title or ""), *_SENTENCE_RE.split(str(summary or ""))]:
        text = _BACKGROUND_RE.sub(" ", sentence.replace("\u2019", "'"))
        if _CLAIM_RE.search(text) and not _NOT_RE.search(text):
            return True
    return False
