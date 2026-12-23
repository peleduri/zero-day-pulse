import pytest

from pulse.urls import clean_text, link_host, safe_url


@pytest.mark.parametrize("url", ["https://a.example/x", "http://a.example", " HTTPS://A.example/x "])
def test_http_urls_kept(url):
    assert safe_url(url) == url.strip()


@pytest.mark.parametrize("url", ["javascript:alert(1)", "data:text/html,x", "//a.example", "ftp://a.example", "", None, 5])
def test_everything_else_is_dropped(url):
    assert safe_url(url) == ""


@pytest.mark.parametrize("ch", ["\r", "\n", "\t", " ", "\x00", "\x7f", "\x85", "\u2028", "<", ">"])
def test_urls_with_whitespace_control_or_angle_characters_are_dropped(ch):
    assert safe_url(f"https://a.example/{ch}x") == ""


@pytest.mark.parametrize("url", [
    "https://www.cisa.gov@evil.example/", "https://user:pw@a.example/", "https://a.example\\@evil.example/",
    "https://evil.example\\.a.example/", "https://a\u202eb.example/", "https://a.example/\u200bx",
    "https://", "https:///x", "https://[bad", "https://a.example:port/", "https://evil%2eexample/",
    "https://a.example/\ud800"])
def test_urls_that_hide_or_break_their_host_are_dropped(url):
    assert safe_url(url) == ""


@pytest.mark.parametrize("url", [
    "https://a.example/@user/post", "https://a.example/?q=a@b", "https://a.example:8443/x",
    "https://[2001:db8::1]/", "https://a.example/%E2%80%AE", "https://b\u00fccher.example/\u05d0"])
def test_ordinary_urls_survive(url):
    assert safe_url(url) == url


def test_link_host_is_what_the_browser_opens():
    assert link_host("https://WWW.Example.com:443/x") == "www.example.com"
    assert link_host("https://\u0430pple.example/") == "xn--pple-43d.example"  # Cyrillic a


def test_clean_text():
    assert clean_text("a\u202eb\u200bc\u2066d\ufeffe\x00f\u00adg") == "abcdefg"
    assert clean_text("a\ud800b \ud83d\ude00") == "a\ufffdb \U0001f600"
    assert clean_text("caf\u00e9 \u05e9\u05dc\u05d5\u05dd \u2620\ufe0f\nx") == "caf\u00e9 \u05e9\u05dc\u05d5\u05dd \u2620\ufe0f\nx"


def test_a_huge_link_or_a_noncharacter_is_dropped():
    assert safe_url("https://a.example/" + "x" * 270_000) == ""
    assert safe_url("https://a.example/" + "x" * 1000)
    assert safe_url("https://a.example/\ufffe") == ""
