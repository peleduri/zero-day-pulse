"""pulse.fetch against canned replies: a fake adapter, plus one local socket."""
import gzip
import io
import socket
import threading
import time

import pytest
import requests
from requests.adapters import BaseAdapter
from urllib3 import HTTPResponse

from pulse import fetch
from pulse.feeds import load_config


class _Adapter(BaseAdapter):
    """Answers from ``replies`` {url: (status, headers, body)} and records requests."""

    def __init__(self, replies):
        super().__init__()
        self.replies, self.sent = replies, []

    def send(self, request, **kw):
        self.sent.append(request)
        status, headers, body = self.replies[request.url]
        resp = requests.Response()
        resp.status_code, resp.url, resp.request = status, request.url, request
        resp.headers.update(headers)
        resp.raw = HTTPResponse(body if hasattr(body, "read") else io.BytesIO(body),
                                headers=headers, preload_content=False)
        return resp

    def close(self):
        pass


@pytest.fixture
def serve(monkeypatch):
    def install(replies):
        adapter = _Adapter(replies)

        def session():
            s = requests.Session()
            s.adapters.clear()
            s.mount("https://", adapter)
            s.mount("http://", adapter)     # so a test fails if fetch lets http through
            return s
        monkeypatch.setattr(fetch, "_session", session)
        return adapter
    return install


URL = "https://feed.test/rss"


def test_plain_and_gzip_replies(serve):
    adapter = serve({URL + "?a=1": (200, {}, b'{"x": 1}'),
                     URL: (200, {"Content-Encoding": "gzip"}, gzip.compress(b"hello"))})
    resp = fetch.get(URL, params={"a": 1})
    assert (resp.status_code, resp.json(), resp.url) == (200, {"x": 1}, URL + "?a=1")
    assert fetch.get(URL).text == "hello"
    assert adapter.sent[0].headers["User-Agent"] == fetch.USER_AGENT


def test_size_cap_counts_decompressed_bytes(serve):
    serve({URL: (200, {"Content-Encoding": "gzip"}, gzip.compress(b" " * 5_000_000)),
           URL + "2": (200, {}, b"x" * 1001), URL + "3": (200, {}, b"x" * 1000)})
    for url in (URL, URL + "2"):
        with pytest.raises(fetch.FetchError, match="larger than"):
            fetch.get(url, max_bytes=1000)
    assert len(fetch.get(URL + "3", max_bytes=1000).content) == 1000


def test_one_chunk_cannot_expand_past_the_cap():
    resp = requests.Response()
    resp.headers["Content-Encoding"] = "gzip"
    resp.raw = HTTPResponse(io.BytesIO(gzip.compress(b" " * 50_000_000)), preload_content=False)
    import tracemalloc
    tracemalloc.start()
    with pytest.raises(fetch.FetchError):
        fetch._read(resp, 100_000, time.monotonic() + 30)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    assert peak < 2_000_000


def test_bytes_after_the_compressed_body_are_not_collected():
    class Endless(io.RawIOBase):
        sent = 0

        def readable(self):
            return True

        def readinto(self, b):
            Endless.sent += len(b)
            assert Endless.sent < 5_000_000, "kept reading after the end of the body"
            b[:] = body.ljust(len(b), b"\0") if Endless.sent == len(b) else bytes(len(b))
            return len(b)

    body = gzip.compress(b"{}")
    resp = requests.Response()
    resp.headers["Content-Encoding"] = "gzip"
    resp.raw = HTTPResponse(io.BufferedReader(Endless()), preload_content=False)
    assert fetch._read(resp, 1000, time.monotonic() + 30) == b"{}"


@pytest.mark.parametrize("encoding, body", [("br", b"x"), ("gzip, gzip", b"x"),
                                            ("gzip", gzip.compress(b"hello" * 100)[:-12])])
def test_unreadable_encodings_are_refused(serve, encoding, body):
    serve({URL: (200, {"Content-Encoding": encoding}, body)})
    with pytest.raises(fetch.FetchError):
        fetch.get(URL)


def test_total_time_is_bounded_even_when_bytes_keep_coming(serve):
    class Drip(io.RawIOBase):
        def readable(self):
            return True

        def readinto(self, b):
            time.sleep(0.05)
            b[0] = 32
            return 1
    serve({URL: (200, {}, Drip())})
    start = time.monotonic()
    with pytest.raises(fetch.FetchError):
        fetch.get(URL, total_timeout=0.3)
    assert time.monotonic() - start < 2


def test_https_redirect_is_followed_without_custom_headers(serve):
    adapter = serve({URL: (301, {"Location": "/new"}, b""),
                     "https://feed.test/new": (302, {"Location": "https://cdn.test/x"}, b""),
                     "https://cdn.test/x": (200, {}, b"ok")})
    resp = fetch.get(URL, headers={"X-Token": "t", "Accept": "a/b"})
    assert (resp.content, resp.url) == (b"ok", "https://cdn.test/x")
    assert [r.headers.get("X-Token") for r in adapter.sent] == ["t", "t", None]
    assert adapter.sent[2].headers["Accept"] == "a/b"


@pytest.mark.parametrize("target", [
    "http://feed.test/x", "https://127.0.0.1/", "https://10.0.0.1/", "https://169.254.169.254/x",
    "https://[::1]/", "https://[::ffff:10.0.0.1]/", "https://240.0.0.1/", "file:///etc/passwd"])
def test_bad_targets_are_refused_directly_and_by_redirect(serve, target):
    adapter = serve({URL: (302, {"Location": target}, b"")})
    with pytest.raises(requests.RequestException):
        fetch.get(target)
    assert adapter.sent == []
    with pytest.raises(requests.RequestException):
        fetch.get(URL)
    assert len(adapter.sent) == 1


def test_redirect_loop_stops(serve):
    adapter = serve({URL: (302, {"Location": URL}, b"")})
    with pytest.raises(fetch.FetchError, match="redirects"):
        fetch.get(URL)
    assert len(adapter.sent) == fetch.MAX_REDIRECTS + 1


def test_error_status_raises_and_keeps_the_body(serve):
    serve({URL: (403, {}, b"go away"), URL + "2": (500, {"Content-Encoding": "br"}, b"?")})
    with pytest.raises(requests.HTTPError) as e:
        fetch.get(URL)
    assert (e.value.response.status_code, e.value.response.text) == (403, "go away")
    with pytest.raises(requests.HTTPError):
        fetch.get(URL + "2")


def test_name_resolving_to_a_private_address_is_refused_before_tls(monkeypatch):
    """The real session, against a local socket: nothing may be sent to it."""
    for name in ("HTTPS_PROXY", "https_proxy", "ALL_PROXY", "all_proxy"):
        monkeypatch.delenv(name, raising=False)
    server = socket.create_server(("127.0.0.1", 0))
    received = []

    def accept():
        conn, _ = server.accept()
        conn.settimeout(5)
        received.append(conn.recv(100))
        conn.close()
    t = threading.Thread(target=accept, daemon=True)
    t.start()
    with pytest.raises(requests.RequestException, match="non-public"):
        fetch.get(f"https://localhost:{server.getsockname()[1]}/", total_timeout=5)
    t.join(5)
    server.close()
    assert received == [b""]


def test_every_configured_url_is_https():
    cfg = load_config()
    urls = [f["url"] for f in cfg["feeds"]] + [cfg["cisa_kev_url"]]
    assert [u for u in urls if not u.startswith("https://")] == []
