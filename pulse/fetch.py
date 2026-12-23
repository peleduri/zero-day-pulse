"""The one place this project talks to the network.

Every source is outside our control, so ``get`` bounds what a reply can cost:
https only (redirects too), public addresses only, few redirects, and hard caps on
the decompressed size and on the total time.

Callers use ``fetch.get(...)`` through the module, so a test stubs every request by
patching ``pulse.fetch.get`` alone.
"""
import ipaddress
import threading
import time
import zlib
from typing import Dict, Optional
from urllib.parse import urljoin, urlsplit

import requests
from requests.adapters import HTTPAdapter
from urllib3.connection import HTTPSConnection
from urllib3.connectionpool import HTTPSConnectionPool

USER_AGENT = "zero-day-pulse/1.0 (github.com/peleduri/zero-day-pulse)"
MAX_BYTES = 10_000_000
TOTAL_TIMEOUT = 60
SOCKET_TIMEOUT = (10, 30)   # connect, single read
MAX_REDIRECTS = 5
CHUNK = 16_384
ERROR_BODY_MAX = 65_536


class FetchError(requests.RequestException):
    """The reply or its address broke one of the limits above."""


def _is_public(address: str) -> bool:
    ip = ipaddress.ip_address(address.split("%")[0])
    ip = getattr(ip, "ipv4_mapped", None) or ip
    return ip.is_global and not ip.is_multicast


class _PublicConnection(HTTPSConnection):
    """Checks the address actually connected to, before TLS or any request bytes.
    A separate lookup beforehand could get a different DNS answer."""

    def _new_conn(self):
        sock = super()._new_conn()
        try:
            address = sock.getpeername()[0]
            if not _is_public(address):
                raise FetchError(f"{self.host} resolves to a non-public address")
        except BaseException:
            sock.close()
            raise
        return sock


class _PublicPool(HTTPSConnectionPool):
    ConnectionCls = _PublicConnection


class _PublicAdapter(HTTPAdapter):
    # Behind an HTTPS proxy requests uses a separate pool: there the proxy resolves
    # the name, so only literal addresses can be checked (in _check_url).
    def init_poolmanager(self, *args, **kwargs):
        super().init_poolmanager(*args, **kwargs)
        self.poolmanager.pool_classes_by_scheme = {"https": _PublicPool}


def _session() -> requests.Session:
    session = requests.Session()
    session.adapters.clear()    # no plain-http adapter at all
    session.mount("https://", _PublicAdapter())
    return session


def _check_url(url: str) -> None:
    parts = urlsplit(url)
    if parts.scheme.lower() != "https" or not parts.hostname:
        raise FetchError("refused a URL that is not https")
    try:
        public = _is_public(parts.hostname)
    except ValueError:
        return      # a name, checked once connected
    if not public:
        raise FetchError("refused a non-public address")


def _read(resp: requests.Response, max_bytes: int, deadline: float) -> bytes:
    """The decompressed body. Inflates here, with an output limit, because a single
    compressed chunk can expand a thousandfold."""
    encoding = resp.headers.get("Content-Encoding", "").strip().lower()
    if encoding not in ("", "identity", "gzip", "x-gzip"):
        raise FetchError("unsupported Content-Encoding")
    gz = zlib.decompressobj(31) if "gzip" in encoding else None
    out = bytearray()
    for chunk in resp.raw.stream(CHUNK, decode_content=False):
        if time.monotonic() > deadline:
            raise FetchError("total time limit reached")
        out += gz.decompress(chunk, max_bytes - len(out) + 1) if gz else chunk
        if len(out) > max_bytes:
            raise FetchError(f"reply is larger than {max_bytes} bytes")
        if gz and gz.eof:
            break       # anything after the compressed body would pile up uncounted
    if gz and out and not gz.eof:
        raise FetchError("compressed reply is cut short")
    return bytes(out)


def _get(url: str, params, headers: Dict, max_bytes: int, deadline: float) -> requests.Response:
    with _session() as session:
        for _ in range(MAX_REDIRECTS + 1):
            _check_url(url)
            with session.get(url, params=params, headers=headers, timeout=SOCKET_TIMEOUT,
                             stream=True, allow_redirects=False) as resp:
                target = session.get_redirect_target(resp)
                if not target:
                    failed = resp.status_code >= 400
                    try:
                        body = _read(resp, ERROR_BODY_MAX if failed else max_bytes, deadline)
                    except Exception:
                        if not failed:
                            raise
                        body = b""  # the status matters more than an unreadable error page
                    resp._content, resp._content_consumed = body, True
                    resp.raise_for_status()
                    return resp
            previous, url, params = url, urljoin(resp.url, target), None
            if urlsplit(url).netloc != urlsplit(previous).netloc:
                # per-feed headers were meant for the configured host
                headers = {k: v for k, v in headers.items()
                           if k.lower() in ("user-agent", "accept", "accept-encoding")}
        raise FetchError(f"more than {MAX_REDIRECTS} redirects")


def get(url: str, *, params: Optional[Dict] = None, headers: Optional[Dict] = None,
        max_bytes: int = MAX_BYTES, total_timeout: float = TOTAL_TIMEOUT) -> requests.Response:
    """GET ``url`` within the limits above. Returns a fully read response
    (``.content``, ``.text``, ``.json()``, ``.status_code``, ``.url``); raises
    ``requests.RequestException`` on any failure, including a 4xx/5xx status."""
    headers = {"User-Agent": USER_AGENT, **(headers or {}), "Accept-Encoding": "gzip"}
    deadline = time.monotonic() + total_timeout
    result: Dict = {}

    def work():
        try:
            result["response"] = _get(url, params, headers, max_bytes, deadline)
        except BaseException as e:
            result["error"] = e

    # A socket timeout restarts with every byte received, so a slow drip never trips
    # it. Waiting on a thread bounds lookup, headers and body alike.
    worker = threading.Thread(target=work, daemon=True)
    worker.start()
    worker.join(total_timeout)
    if "error" in result:
        raise result["error"]
    if "response" not in result:
        raise FetchError(f"no complete reply within {total_timeout}s")
    return result["response"]
