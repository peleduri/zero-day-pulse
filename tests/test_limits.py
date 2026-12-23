"""One source must not crowd out the others (entries, watchlist, dedup, Beat KEV)."""
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pulse.filter as pf
from pulse import scoreboard as sb, state as ps
from pulse.limits import (MAX_ENTRIES_PER_SOURCE, MAX_NEW_CVES_PER_SOURCE, MAX_NEW_SIGNALS_PER_SOURCE,
                          MAX_SIGNALS_PER_SOURCE_30D, cap_entries, fair_keep)

NOW = datetime(2026, 12, 23, 18, 0, tzinfo=timezone.utc)
FIXTURES = Path(__file__).parent / "fixtures"      # copies of the committed state files


def cve(n):
    return f"CVE-2026-{n:06d}"


def entry(title, cves, source="News", link="https://n.example/a", **kw):
    return {"id": title, "title": title, "summary": "", "source": source, "link": link,
            "published": "2026-12-23T08:00:00+00:00", "cve_ids": list(cves), **kw}


# ── entries ───────────────────────────────────────────────────────────────────

def test_cap_entries_per_source_keeps_the_rest():
    flood = [entry(str(i), [], "Flood") for i in range(MAX_ENTRIES_PER_SOURCE + 50)]
    kev = [entry(str(i), [], "CISA KEV", is_kev=True) for i in range(MAX_ENTRIES_PER_SOURCE + 1)]
    out = cap_entries(flood + [entry("real", [], "News")] + kev)
    assert sum(e["source"] == "Flood" for e in out) == MAX_ENTRIES_PER_SOURCE
    assert out[0]["title"] == "0"
    assert any(e["title"] == "real" for e in out)
    assert sum(e["source"] == "CISA KEV" for e in out) == len(kev)


def test_fair_keep_takes_from_the_biggest_source():
    src = {**{f"a{i:03d}": ["A"] for i in range(100)}, **{f"b{i}": ["B"] for i in range(5)}}
    kept = fair_keep(src, 20, src.get, lambda k: k)
    assert {k for k in kept if k[0] == "b"} == {f"b{i}" for i in range(5)}
    assert min(k for k in kept if k[0] == "a") == "a085"      # A lost its own oldest


# ── dedup ─────────────────────────────────────────────────────────────────────

def test_wide_entry_does_not_suppress_another_sources_finding():
    wide = entry("zero-day list", [cve(i) for i in range(10)], "Flood")
    real = entry("zero-day in Acme", [cve(3)], "News")
    assert [f["title"] for f in pf.filter_zero_days([wide, real])] == ["zero-day list", "zero-day in Acme"]


def test_copies_of_a_narrow_entry_still_merge_after_a_wide_one():
    out = pf.filter_zero_days([entry("zero-day list", [cve(i) for i in range(10)], "Flood"),
                               entry("zero-day A", [cve(3)], "News"),
                               entry("zero-day A again", [cve(3)], "Blog", link="https://b.example/1")])
    assert [f["title"] for f in out] == ["zero-day list", "zero-day A"]
    assert out[1]["sources"] == [
        {"source": "News", "link": "https://n.example/a", "cve_ids": [cve(3)]},
        {"source": "Blog", "link": "https://b.example/1", "cve_ids": [cve(3)]}]


def test_equally_wide_round_ups_merge():
    ids = [cve(i) for i in range(5)]
    out = pf.filter_zero_days([entry("zero-day a", ids, "A"), entry("zero-day b", ids, "B")])
    assert len(out) == 1
    assert [s["source"] for s in out[0]["sources"]] == ["A", "B"]


def test_sources_listed_once_and_links_checked():
    out = pf.filter_zero_days([entry("zero-day a", [cve(1)], "A"),
                               entry("zero-day b", [cve(1)], "B", link="javascript:alert(1)"),
                               entry("zero-day c", [cve(1)], "B")])
    assert [(s["source"], s["link"]) for s in out[0]["sources"]] == [("A", "https://n.example/a"), ("B", None)]


# ── watchlist ─────────────────────────────────────────────────────────────────

def _finding(c, source):
    return {"title": "t", "source": source, "cve_ids": [c]}


def test_flood_evicts_its_own_cves_not_the_real_watchlist():
    st = ps.load_state(str(FIXTURES / "last_run.json"))
    now = datetime.fromisoformat(st["generated_at"])
    real = set(st["cves"])
    assert len(real) == 241
    for run in range(10):
        flood = [_finding(f"CVE-2026-9{run}{i:05d}", "Flood") for i in range(1000)]
        st, _ = ps.diff_state(st, flood, {}, {}, [], now=now + timedelta(minutes=run + 1))
    assert len(st["cves"]) == ps.WATCH_CAP
    assert real <= set(st["cves"])


def test_new_cves_per_source_capped_but_shared_ones_kept():
    flood = [_finding(cve(i), "Flood") for i in range(MAX_NEW_CVES_PER_SOURCE + 30)]
    shared = {"title": "t", "source": "Flood", "cve_ids": [cve(999)],
              "sources": [{"source": "Flood", "cve_ids": [cve(999)]}, {"source": "News", "cve_ids": [cve(999)]}]}
    new, _ = ps.diff_state(None, flood + [shared], {}, {}, [], now=NOW)
    assert len(new["cves"]) == MAX_NEW_CVES_PER_SOURCE + 1
    assert new["cves"][cve(999)]["sources"] == ["Flood", "News"]


def test_merged_source_only_counts_for_the_cves_it_cited():
    f = {"title": "t", "source": "Flood", "cve_ids": [cve(1), cve(2)],
         "sources": [{"source": "Flood", "cve_ids": [cve(1), cve(2)]}, {"source": "News", "cve_ids": [cve(1)]}]}
    new, _ = ps.diff_state(None, [f], {}, {}, [], now=NOW)
    assert new["cves"][cve(1)]["sources"] == ["Flood", "News"]
    assert new["cves"][cve(2)]["sources"] == ["Flood"]


# ── Beat KEV signals ──────────────────────────────────────────────────────────

def _signals(n, source="Flood", start=0):
    return sb.collect_signals([entry(f"zero-day {i} exploited in attacks", [cve(start + i)], source) for i in range(n)], {})[0]


def test_guessed_ids_are_limited_per_run_and_per_month():
    sig, added = sb.update_signals({}, _signals(5000), NOW)
    assert added == MAX_NEW_SIGNALS_PER_SOURCE
    for run in range(1, 30):
        sig, _ = sb.update_signals(sig, _signals(500, start=run * 1000), NOW + timedelta(hours=6 * run))
    assert len(sig) == MAX_SIGNALS_PER_SOURCE_30D
    # another source is not affected, and the limit clears as the window moves on
    assert sb.update_signals(sig, _signals(1, "News", 90000), NOW + timedelta(days=8))[1] == 1
    assert sb.update_signals(sig, _signals(1, start=91000), NOW + timedelta(days=45))[1] == 1


def test_real_source_gets_the_signal_when_the_flooding_one_is_over_its_limit():
    flood = [entry(f"zero-day {i} exploited in attacks", [cve(i)], "Flood") for i in range(100)]
    real = entry("zero-day exploited in attacks", [cve(99)], "News")
    real["published"] = "2026-12-23T09:00:00+00:00"           # later than the flood's copy
    found, _ = sb.collect_signals(flood + [real], {})
    assert [e["source"] for e in found[cve(99)]] == ["Flood", "News"]
    sig, _ = sb.update_signals({}, found, NOW)
    assert sig[cve(99)]["source"] == "News"


def test_signal_cap_evicts_the_flood_first():
    flood = {cve(i): {"observed_at": NOW.isoformat(), "source": "Flood"} for i in range(sb.SIGNAL_CAP)}
    real = {cve(900000): {"observed_at": (NOW - timedelta(days=100)).isoformat(), "source": "News"}}
    kept = sb.prune_signals({**flood, **real}, NOW)
    assert len(kept) == sb.SIGNAL_CAP and cve(900000) in kept


# ── today's committed files still load in full ────────────────────────────────

def test_real_state_files_read_without_loss(tmp_path):
    raw = json.loads((FIXTURES / "last_run.json").read_text())
    st = ps.load_state(str(FIXTURES / "last_run.json"))
    assert set(st["cves"]) == set(raw["cves"])
    for c, e in raw["cves"].items():
        assert {k: st["cves"][c][k] for k in e} == e
    ps.save_state(st, str(tmp_path / "s.json"))
    assert ps.load_state(str(tmp_path / "s.json"))["cves"] == st["cves"]

    raw = json.loads((FIXTURES / "first_signal.json").read_text())
    assert sb.load_signals(str(FIXTURES / "first_signal.json")) == raw

    lines = [json.loads(x) for x in (FIXTURES / "kev_scoreboard.jsonl").read_text().splitlines()]
    go_live, rows, dirty = sb.load_scoreboard(str(FIXTURES / "kev_scoreboard.jsonl"))
    assert (go_live, dirty) == (date(2026, 11, 18), False)
    assert rows == lines[1:]


def test_oversized_fields_are_cut_and_an_oversized_link_is_dropped():
    big = "x" * 6_000_000
    e = {"source": "S", "title": big, "id": big, "published": big, "link": "https://a.test/" + big}
    fine = {"source": "S", "title": "T", "id": "1", "published": "2026-12-23", "link": "https://a.test/1"}
    got = cap_entries([e, dict(fine)])
    assert (len(got[0]["title"]), len(got[0]["id"]), len(got[0]["published"]), got[0]["link"]) == (1000, 2000, 100, "")
    assert got[1] == fine
