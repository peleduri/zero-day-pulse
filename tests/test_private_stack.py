import json
import re
import shutil
import subprocess

import pytest

from pulse import private_stack
from pulse.filter import stack_match
from pulse.report import generate_html_report

F = {"title": "Bug in Widget", "summary": "S", "cve_ids": ["CVE-2026-0001"], "source": "s", "is_zero_day": True,
     "kev_vendor": "Acme", "kev_product": 'Wid"get <b>', "tags": ["k8s", None, "linux"],
     "packages": [{"ecosystem": "npm", "name": "@acme/widget", "affected": "< 2", "fixed": "2"}, "junk"]}


def _card(**kw):
    return re.search(r"<article [^>]*>", generate_html_report([{**F, **kw}], "now"))[0]


def test_card_carries_escaped_names_and_tags():
    card = _card()
    assert 'data-names="Acme&#10;Wid&quot;get &lt;b&gt;&#10;@acme/widget"' in card
    assert 'data-tags="k8s&#10;linux"' in card
    assert "data-" not in _card(kev_vendor=None, kev_product=None, tags="junk", packages=7)
    assert len(_card(kev_vendor="V" * 5000)) < 500


def test_public_config_terms_are_not_mixed_into_the_private_panel():
    plain, public = (generate_html_report([{**F, "stack_match": ["linux"]}], "now", my_stack=s) for s in (None, ["linux"]))
    assert "public config file" in public and "public config file" not in plain
    for page in (plain, public):
        assert page.count('<section id="ps" ') == 1
        assert page.index('id="ps"') < page.index('class="card')


def test_panel_is_hidden_without_javascript_and_says_where_terms_go():
    page = generate_html_report([F], "now")
    panel = page[page.index('<section id="ps"'):page.index("</section>", page.index('id="ps"'))]
    assert re.match(r"<section [^>]* hidden>\n<details>\n", panel)       # and collapsed
    assert "saved in this browser only and are never sent anywhere." in panel
    assert '<label for="ps-input">' in panel and 'role="status"' in panel
    # nothing here may submit, name or have a browser service look at what is typed
    assert "<form" not in panel and " name=" not in panel and "href" not in panel
    assert 'spellcheck="false"' in panel and 'autocomplete="off"' in panel


def test_script_has_no_way_out_and_no_markup_sink():
    for word in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(", "new Function", "RegExp",
                 "fetch(", "XMLHttp", "sendBeacon", "WebSocket", "EventSource", "Image(", "location", "history.",
                 "cookie", ".title", ".href", ".src", ".style", "window.open", "postMessage"):
        assert word not in private_stack.JS, word
    assert "</script" not in private_stack.JS and "<!--" not in private_stack.JS
    # every touch of the storage sits in a try
    assert private_stack.JS.count("localStorage") == 3
    assert not re.search(r"localStorage", re.sub(r"(?s)try \{.*?\} catch", "", private_stack.JS))


def _node(expression, data):
    node = shutil.which("node")
    if not node:
        pytest.skip("Node is not installed")
    code = private_stack.MATCH_JS + ("\nvar data = JSON.parse(require('fs').readFileSync(0, 'utf8'));"
                                     f"\nprocess.stdout.write(JSON.stringify({expression}));")
    out = subprocess.run([node, "-e", code], input=json.dumps(data), capture_output=True, text=True, timeout=60)
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)


def test_matches_like_the_config_stack():
    texts = ["Amazon EKS escalation", "Patched within weeks", "Bug in C++ runtime", "c++17", "Microsoft .NET Framework",
             "example.network", "Node.js flaw", "Nodexjs", "nginx_ingress nginx", "nginx_ingress", "Müller", "ünginx",
             "漏洞nginx漏洞", "漏洞 nginx。", "\U0001d400nginx", "\U0001f600nginx\U0001f600", "a.*b (x) [y] $1 ^z \\d",
             "<img onerror> seen", "Kelvin K", "٣nginx", "x²", "sma\n100", "sma 100", "@acme/widget-core", "", "eks" * 3]
    terms = ["eks", "c++", ".net", "Node.js", "NGINX", "müller", ".*", "a.*b", "(x)", "[y]", "$1", "^z", "\\d", "\\", "(",
             "<img onerror>", "k", "x", "x²", "sma 100", "@acme/widget", "\U0001f600", "-", "漏洞", "eksek"]
    got = _node("data[0].map(t => stackMatch(t.toLowerCase(), data[1]))", [texts, terms])
    want = [stack_match({"title": t}, terms) for t in texts]
    assert got == want
    assert sum(map(len, want)) > 20


def test_stored_values_are_checked():
    ok = ["nginx", "<img onerror>"]
    bad = [None, "", "{", "null", "7", '{"0":"a","length":1}', '"nginx"', "[" * 15000, json.dumps(["x" * 30000])]
    good = [json.dumps(ok), json.dumps(ok + ["NGINX", 5, None, ["a"], {}, "", "  ", "x" * 61, "\u202e"]),
            json.dumps(["  ngi\u200bnx\u0000 ", "<img\n onerror>"])]
    got = _node("data.map(readTerms)", bad + good + [json.dumps([f"t{i}" for i in range(500)])])
    assert got[:len(bad)] == [[]] * len(bad)
    assert got[len(bad):-1] == [ok] * len(good)
    assert got[-1] == [f"t{i}" for i in range(private_stack.MAX_TERMS)]
