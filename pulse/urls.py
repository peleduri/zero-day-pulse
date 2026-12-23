"""Shared URL-safety helper for every external link the report renders."""
import re

_SAFE_URL_RE = re.compile(r"^https?://", re.IGNORECASE)
# Whitespace, control characters and angle brackets are never valid in a URL, and
# could end a Markdown <...> autolink early.
_BAD_URL_CHAR_RE = re.compile(r"[\s<>\x00-\x1f\x7f-\x9f]")


def safe_url(url) -> str:
    """Return ``url`` stripped if its scheme is http/https and it holds no
    whitespace, control character or angle bracket, else "".

    H1: blocks javascript:, data: and every other non-http scheme.
    """
    if not isinstance(url, str):
        return ""
    url = url.strip()
    return url if _SAFE_URL_RE.match(url) and not _BAD_URL_CHAR_RE.search(url) else ""
