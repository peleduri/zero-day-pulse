"""Shared safety helpers for the external links and text the report renders."""
import re
from urllib.parse import urlsplit

_SAFE_URL_RE = re.compile(r"^https?://", re.IGNORECASE)

# Characters that show nothing but change how text reads: soft hyphen, zero-width
# characters, text-direction controls, BOM and Unicode tags.
_INVISIBLE = "\u00ad\u061c\u180e\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff\U000e0000-\U000e007f"
_CONTROL = "\x00-\x08\x0e-\x1f\x7f-\x84\x86-\x9f"  # the rest are whitespace
_HIDDEN_RE = re.compile(f"[{_INVISIBLE}{_CONTROL}]")

# Never valid in a URL. Angle brackets could end a Markdown <...> autolink early,
# and browsers read a backslash as "/", so the real host would differ from ours.
_BAD_URL_CHAR_RE = re.compile(rf"[\s<>\\{_INVISIBLE}{_CONTROL}\x85\ud800-\udfff\ufffe\uffff]")
MAX_URL_LEN = 2048     # one huge link must not make a published file too big
_HOST_RE = re.compile(r"[a-z0-9._:-]+")


def replace_surrogates(text: str) -> str:
    """Join surrogate pairs and turn a lone surrogate into U+FFFD, so ``text`` can
    always be encoded as UTF-8."""
    return text.encode("utf-16", "surrogatepass").decode("utf-16", "replace")


def clean_text(text) -> str:
    """``text`` without invisible, text-direction or control characters. NOT escaped."""
    return _HIDDEN_RE.sub("", replace_surrogates(str(text)))


def link_host(url: str) -> str:
    """The host a browser would open, lower case, non-ASCII names as punycode.
    "" if it has none, is malformed, or carries a user name or password."""
    try:
        parts = urlsplit(url)
        parts.port  # raises on a bad port
        host = parts.hostname or ""
        if not host.isascii():
            host = host.encode("idna").decode("ascii").lower()
    except ValueError:  # includes UnicodeError
        return ""
    return host if "@" not in parts.netloc and _HOST_RE.fullmatch(host) else ""


def safe_url(url) -> str:
    """Return ``url`` stripped if it is a plain http/https link, else "".

    H1: blocks javascript:, data: and every other non-http scheme. Also drops links
    that hide their real host (user:pass@) or hold whitespace, control or invisible
    characters.
    """
    if not isinstance(url, str):
        return ""
    url = url.strip()
    if len(url) > MAX_URL_LEN or not _SAFE_URL_RE.match(url) or _BAD_URL_CHAR_RE.search(url) or not link_host(url):
        return ""
    return url
