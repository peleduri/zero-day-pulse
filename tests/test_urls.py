import pytest

from pulse.urls import safe_url


@pytest.mark.parametrize("url", ["https://a.example/x", "http://a.example", " HTTPS://A.example/x "])
def test_http_urls_kept(url):
    assert safe_url(url) == url.strip()


@pytest.mark.parametrize("url", ["javascript:alert(1)", "data:text/html,x", "//a.example", "ftp://a.example", "", None, 5])
def test_everything_else_is_dropped(url):
    assert safe_url(url) == ""


@pytest.mark.parametrize("ch", ["\r", "\n", "\t", " ", "\x00", "\x7f", "\x85", "\u2028", "<", ">"])
def test_urls_with_whitespace_control_or_angle_characters_are_dropped(ch):
    assert safe_url(f"https://a.example/{ch}x") == ""
