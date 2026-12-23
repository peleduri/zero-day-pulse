"""The dashboard's private stack: vendor and product terms a reader keeps in their own browser.

Everything happens in the page. The terms are never in the published files, never in an
address, link or title, and never in a request. The public version is ``my_stack`` in
config/feeds.yaml (``pulse.filter.stack_match``), which this does not touch.
"""
import html
from typing import Dict, List

from pulse.urls import clean_text

MAX_TERMS = 50
MAX_TERM_LEN = 60
FIELD_LEN = 200         # one vendor, product, package or tag


def _attr(name: str, values: List) -> str:
    lines = [" ".join(clean_text(v or "").split())[:FIELD_LEN] for v in values]
    # a line per value, so a term can't match across two of them
    text = "&#10;".join(html.escape(v) for v in dict.fromkeys(lines) if v)
    return f' data-{name}="{text}"' if text else ""


def card_attrs(f: Dict) -> str:
    """What the matcher needs and the card does not show as such: ``data-names`` (vendor,
    product and package names, also the suggestions) and ``data-tags``. Titles and summaries
    are read off the card, so text that was cut there is not searched."""
    pkgs, tags = f.get("packages"), f.get("tags")
    names = [f.get("kev_vendor"), f.get("kev_product")]
    names += [p.get("name") for p in pkgs if isinstance(p, dict)] if isinstance(pkgs, list) else []
    return _attr("names", names) + _attr("tags", list(tags) if isinstance(tags, (list, tuple)) else [])


def panel(public_stack: bool) -> str:
    """The collapsed panel. Hidden until the script runs, so not there without JavaScript."""
    public = (" The 🎯 My Stack section is separate: it comes from this site's public config file."
              if public_stack else "")
    return f"""<section id="ps" class="ps" aria-label="Private stack" hidden>
<details>
<summary>🔒 Private stack: highlight what you run</summary>
<div class="ps-body">
<p id="ps-privacy">Your terms are saved in this browser only and are never sent anywhere.{public}</p>
<p id="ps-blocked" class="ps-warn" hidden>This browser blocks storage, so your terms are lost when the page reloads.</p>
<label for="ps-input">Vendor, product or package</label>
<div class="ps-row">
<input id="ps-input" type="text" list="ps-names" maxlength="{MAX_TERM_LEN}" aria-describedby="ps-privacy" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false">
<datalist id="ps-names"></datalist>
<button id="ps-add" type="button">Add</button>
<button id="ps-clear" type="button">Clear all</button>
</div>
<ul id="ps-terms" class="ps-terms" aria-label="Your terms"></ul>
<p>Whole words, any case. Long summaries are cut, and the part you don't see isn't searched. No match doesn't mean you're not affected.</p>
</div>
</details>
<div class="ps-row">
<p id="ps-status" role="status"></p>
<label id="ps-toggle" class="ps-toggle" hidden><input id="ps-only" type="checkbox"> Show only my stack</label>
</div>
</section>
"""


CSS = """
/* ── private stack ── */
[hidden] { display: none !important; }
.ps { background: var(--surface); border: 1px solid var(--border); border-radius: 8px;
      padding: .35rem 1rem; font-size: .85rem; overflow-wrap: anywhere; }
.ps summary { cursor: pointer; padding: .3rem 0; font-weight: 600; }
.ps-body { display: flex; flex-direction: column; gap: .5rem; padding: .3rem 0 .6rem; color: var(--muted); }
.ps-row { display: flex; flex-wrap: wrap; align-items: center; gap: .3rem .8rem; }
.ps-row > input { flex: 1 1 12rem; min-width: 0; font: inherit; font-size: 16px; color-scheme: dark; }
.ps-row > input, .ps button { min-height: 2.5rem; padding: .3rem .7rem; border-radius: 6px;
      border: 1px solid var(--grey); background: var(--surface2); color: var(--text); }
.ps button { font: inherit; cursor: pointer; }
.ps :focus-visible { outline: 2px solid var(--blue); outline-offset: 2px; }
.ps-terms { list-style: none; display: flex; flex-wrap: wrap; gap: .4rem; }
.ps-toggle { display: flex; align-items: center; gap: .4rem; min-height: 2.5rem; cursor: pointer; }
.ps-toggle input { width: 1.1rem; height: 1.1rem; }
.ps-warn { color: var(--amber); }
.badge-private { background: var(--blue-dim); color: var(--blue); border: 1px dashed var(--blue);
      white-space: normal; overflow-wrap: anywhere; flex-shrink: 1; }
"""

# No page access in here: tests/test_private_stack.py runs it in Node against stack_match.
# No regular expression is ever built from a term.
MATCH_JS = r"""
  var MAX_TERMS = %d, MAX_LEN = %d, MAX_STORED = 20000;
  var WORD = /[\p{L}\p{N}_]/u;

  // One clean line, or "" if it can't be a term.
  function cleanTerm(value) {
    if (typeof value !== "string" || value.length > MAX_STORED) return "";
    var term = value.replace(/\s+/g, " ").replace(/[\p{Cc}\p{Cf}\p{Cs}]/gu, "").trim();
    return term.length <= MAX_LEN ? term : "";
  }

  // Anything at all may be in storage: keep what is a valid term, drop the rest.
  function readTerms(raw) {
    var list, out = [], seen = new Set();
    if (typeof raw !== "string" || raw.length > MAX_STORED) return out;
    try { list = JSON.parse(raw); } catch (e) { return out; }
    if (!Array.isArray(list)) return out;
    list.forEach(function (value) {
      var term = cleanTerm(value), key = term.toLowerCase();
      if (!term || seen.has(key) || out.length >= MAX_TERMS) return;
      seen.add(key);
      out.push(term);
    });
    return out;
  }

  // Same rule as stack_match in pulse/filter.py: whole word, any case.
  function hasTerm(lowerText, term) {
    var t = term.toLowerCase();
    for (var i = lowerText.indexOf(t); t && i >= 0; i = lowerText.indexOf(t, i + 1)) {
      var before = Array.from(lowerText.slice(Math.max(0, i - 2), i)).pop() || "";
      var after = Array.from(lowerText.slice(i + t.length, i + t.length + 2))[0] || "";
      if (!WORD.test(before) && !WORD.test(after)) return true;
    }
    return false;
  }

  function stackMatch(lowerText, terms) {
    return terms.filter(function (term) { return hasTerm(lowerText, term); });
  }
""" % (MAX_TERMS, MAX_TERM_LEN)

JS = r"""
(function () {
  "use strict";
""" + MATCH_JS + r"""
  var KEY = "zero-day-pulse:private-stack";
  function $(id) { return document.getElementById(id); }
  function text(el) { return el ? el.textContent : ""; }
  function all(selector, root) { return Array.from((root || document).querySelectorAll(selector)); }

  var input = $("ps-input"), only = $("ps-only");
  var terms = [], blocked = false;

  var cards = all("article.card").map(function (el) {
    var words = [text(el.querySelector(".card-title")), text(el.querySelector(".summary")),
                 el.dataset.names || "", el.dataset.tags || ""];
    // The section for the public config repeats cards from below: count each finding once.
    return { el: el, text: words.join("\n").toLowerCase(), copy: !!el.parentNode.querySelector(".stack-head") };
  });
  var total = cards.filter(function (c) { return !c.copy; }).length;
  var sections = all("section.section").filter(function (s) { return s.querySelector("article.card"); })
    .map(function (s) {
      var count = s.querySelector(".section-count");
      return { el: s, count: count, was: text(count) };
    });

  function load() {
    try { terms = readTerms(localStorage.getItem(KEY)); } catch (e) { blocked = true; }
  }

  function save() {
    try {
      if (terms.length) localStorage.setItem(KEY, JSON.stringify(terms));
      else localStorage.removeItem(KEY);
    } catch (e) { blocked = true; }
  }

  function render(message) {
    var hits = 0;
    if (!terms.length) only.checked = false;
    cards.forEach(function (card) {
      all(".badge-private", card.el).forEach(function (b) { b.remove(); });
      var found = stackMatch(card.text, terms);
      found.forEach(function (term) {
        var badge = document.createElement("span");
        badge.className = "badge badge-private";
        badge.textContent = "🔒 " + term;
        card.el.querySelector(".badges").append(badge);
      });
      if (found.length && !card.copy) hits += 1;
      card.el.hidden = only.checked && !found.length;
    });
    sections.forEach(function (s) {
      var inside = all("article.card", s.el);
      var left = inside.filter(function (el) { return !el.hidden; }).length;
      s.el.hidden = !left;
      if (s.count) s.count.textContent = left < inside.length ? left + " of " + inside.length : s.was;
    });

    $("ps-terms").replaceChildren.apply($("ps-terms"), terms.map(function (term) {
      var item = document.createElement("li"), button = document.createElement("button");
      button.type = "button";
      button.textContent = term + " ✕";
      button.setAttribute("aria-label", "Remove " + term);
      button.addEventListener("click", function () { remove(term); });
      item.append(button);
      return item;
    }));
    $("ps-clear").hidden = $("ps-toggle").hidden = !terms.length;
    $("ps-blocked").hidden = !blocked;
    var state = terms.length ? hits + " of " + total + " findings match your private stack." : "";
    $("ps-status").textContent = [message, state].filter(Boolean).join(" ");
  }

  // Start from what is stored now: another tab may have changed it.
  function change(edit) {
    if (!blocked) load();
    var message = edit();
    save();
    render(message);
  }

  function add() {
    var typed = input.value, term = cleanTerm(typed);
    input.focus();
    if (!term) {
      render(typed.trim() ? "That can't be used as a term." : "Type a term first.");
      return;
    }
    change(function () {
      var key = term.toLowerCase();
      if (terms.some(function (t) { return t.toLowerCase() === key; })) return "Already in your list.";
      if (terms.length >= MAX_TERMS) return "The list is full (" + MAX_TERMS + " terms).";
      terms.push(term);
      input.value = "";
      return "Added.";
    });
  }

  function remove(term) {
    var at = terms.indexOf(term);
    change(function () {
      terms = terms.filter(function (t) { return t !== term; });
      return "Removed.";
    });
    var buttons = all("button", $("ps-terms"));
    (buttons[Math.min(at, buttons.length - 1)] || input).focus();
  }

  $("ps-add").addEventListener("click", add);
  input.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); add(); }
  });
  $("ps-clear").addEventListener("click", function () {
    change(function () { terms = []; return "Cleared."; });
    input.focus();
  });
  only.addEventListener("change", function () { render(""); });
  window.addEventListener("storage", function (e) {
    if (e.key === KEY || e.key === null) { load(); render(""); }
  });

  var names = new Map();
  cards.forEach(function (card) {
    (card.el.dataset.names || "").split("\n").forEach(function (name) {
      if (cleanTerm(name) && !names.has(name.toLowerCase())) names.set(name.toLowerCase(), name);
    });
  });
  Array.from(names.values()).sort().slice(0, 300).forEach(function (name) {
    var option = document.createElement("option");
    option.value = name;
    $("ps-names").append(option);
  });

  only.checked = false;
  load();
  render("");
  $("ps").hidden = false;
})();
"""
