"""Beat KEV rule 2: fair buckets beside the main numbers."""
import json
import shutil
import sys
import types
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import pytest

from pulse import cve_record
from pulse import scoreboard as sb
from pulse.report import generate_html_report, generate_markdown_report

NOW = datetime(2026, 12, 23, 18, 0, tzinfo=timezone.utc)
FIXTURES = Path(__file__).parent / "fixtures"
GO_LIVE = date(2026, 11, 18)
ORIGINAL_KEYS = {"cve", "kev_date_added", "vendor", "product", "cve_year", "observed_at",
                 "source", "link", "lead_days", "bucket"}


def _record(published, state="PUBLISHED"):
    return {"cveMetadata": {"state": state, "datePublished": published}}


@pytest.fixture
def fetch(monkeypatch):
    """A stand-in for pulse.fetch: ``fetch.records`` maps CVE id -> record or exception."""
    mod = types.ModuleType("pulse.fetch")
    mod.records, mod.calls = {}, []

    def get(url, *, params=None, headers=None, max_bytes=10_000_000, total_timeout=60):
        assert url.startswith("https://cveawg.mitre.org/api/cve/CVE-")
        cve = url.rsplit("/", 1)[1]
        mod.calls.append(cve)
        rec = mod.records.get(cve, RuntimeError("404"))
        if isinstance(rec, Exception):
            raise rec
        return mock.Mock(json=lambda: rec)

    mod.get = get
    monkeypatch.setitem(sys.modules, "pulse.fetch", mod)
    return mod


def _row(cve, added="2026-12-16", bucket="missed", **kw):
    return {"cve": cve, "kev_date_added": added, "vendor": "Acme", "product": "P",
            "cve_year": 2026, "observed_at": None, "source": None, "link": None,
            "lead_days": {"earlier": 3, "same_day_or_late": 0}.get(bucket), "bucket": bucket, **kw}


def _files(tmp_path):
    return {"signals_file": str(tmp_path / "first_signal.json"),
            "scoreboard_file": str(tmp_path / "kev_scoreboard.jsonl")}


def _rec(cve, added):
    return {"cveID": cve, "dateAdded": added, "vendorProject": "Acme", "product": "P"}


# ── bucket rules ──────────────────────────────────────────────────────────────

@pytest.mark.parametrize("bucket, same_run, published, expected", [
    ("missed", False, None, "missed"),
    ("missed", False, "2026-12-15", "missed"),
    ("missed", False, "2026-12-16", "not_beatable"),          # on the KEV date
    ("missed", False, "2026-12-20", "not_beatable"),
    ("missed", True, "2026-12-15", "same_run"),
    ("missed", True, "2026-12-16", "not_beatable"),
    ("same_day_or_late", False, "2026-12-15", "same_day_or_late"),
    ("same_day_or_late", False, "2026-12-16", "not_beatable"),
    ("earlier", False, "2026-12-20", "earlier"),              # a real lead is never taken away
])
def test_fair_bucket(bucket, same_run, published, expected):
    c = "CVE-2026-0001"
    row = _row(c, bucket=bucket)
    if same_run:
        row["same_run"] = True
    assert sb.fair_bucket(row, {c: {"cve_published": published}}) == expected       # annotation
    assert sb.fair_bucket({**row, "cve_published": published}, {}) == expected      # in the row


def test_main_numbers_unchanged_beside_fair_ones():
    rows = [_row(f"CVE-2026-{i:04d}") for i in range(1, 13)]
    rows += [_row("CVE-2026-0100", bucket="earlier"), _row("CVE-2026-0101", bucket="same_day_or_late")]
    notes = {f"CVE-2026-{i:04d}": {"cve_published": "2026-12-16"} for i in range(1, 5)}
    plain = sb.compute_scoreboard(rows, GO_LIVE, NOW.date())
    noted = sb.compute_scoreboard(rows, GO_LIVE, NOW.date(), notes)
    for pop in ("all", "edge", "excluded"):
        assert plain["windows"]["30"][pop] == noted["windows"]["30"][pop]
    assert noted["windows"]["30"]["all"]["missed"] == 12
    assert noted["windows"]["30"]["fair"]["all"] == {
        "counted": 14, "beatable": 10, "earlier": 1, "not_beatable": 4, "same_run": 0,
        "same_day_or_late": 1, "missed": 8, "earlier_pct": 10.0, "unknown_date": 9, "collecting": False}


def test_same_run_needs_a_signal_in_the_run_that_creates_the_row(tmp_path, fetch):
    news = {"title": "Acme bug exploited in attacks", "summary": "", "cve_ids": ["CVE-2026-0001"],
            "source": "News",
            "published": "2026-12-23T10:00:00+00:00", "link": "https://n.example/1"}
    sb.save_scoreboard(date(2026, 11, 1), [], _files(tmp_path)["scoreboard_file"])
    recs = [_rec("CVE-2026-0001", "2026-12-23"), _rec("CVE-2026-0002", "2026-12-23")]
    out = sb.run_scoreboard([news], recs, {r["cveID"]: {} for r in recs}, now=NOW, **_files(tmp_path))
    rows = {r["cve"]: r for r in out["rows"]}
    assert (rows["CVE-2026-0001"]["bucket"], rows["CVE-2026-0001"]["same_run"]) == ("missed", True)
    assert rows["CVE-2026-0002"]["same_run"] is False
    assert out["fair_buckets"] == {"CVE-2026-0001": "same_run", "CVE-2026-0002": "missed"}
    # KEV being its own early warning is still impossible
    assert sb.load_signals(_files(tmp_path)["signals_file"]) == {}


# ── CVE publication dates ─────────────────────────────────────────────────────

def test_date_learned_at_creation_goes_in_the_row_later_ones_in_annotations(tmp_path, fetch):
    f = _files(tmp_path)
    sb.save_scoreboard(date(2026, 11, 1), [], f["scoreboard_file"])
    recs = [_rec("CVE-2026-0001", "2026-12-20"), _rec("CVE-2026-0002", "2026-12-20")]
    lookup = {r["cveID"]: {} for r in recs}
    fetch.records["CVE-2026-0001"] = _record("2026-12-19T23:30:00-05:00")   # 20 Dec in UTC
    out = sb.run_scoreboard([], recs, lookup, now=NOW, **f)
    text = Path(f["scoreboard_file"]).read_text()
    rows = [json.loads(x) for x in text.splitlines()[1:]]
    assert [(r["rule_version"], r["cve_published"]) for r in rows] == [(2, "2026-12-20"), (2, None)]
    assert out["fair_buckets"] == {"CVE-2026-0001": "not_beatable", "CVE-2026-0002": "missed"}

    fetch.records["CVE-2026-0002"] = _record("2026-12-21T00:00:00.000Z")
    fetch.calls.clear()
    out = sb.run_scoreboard([], recs, lookup, now=NOW + timedelta(hours=6), **f)
    assert fetch.calls == ["CVE-2026-0002"]                  # the known one is cached
    assert Path(f["scoreboard_file"]).read_text() == text    # rows never rewritten
    assert out["fair_buckets"]["CVE-2026-0002"] == "not_beatable"

    fetch.calls.clear()
    sb.run_scoreboard([], recs, lookup, now=NOW + timedelta(hours=12), **f)
    assert fetch.calls == []


def test_lookups_are_limited_skip_rows_that_cannot_change_and_stop_when_down(fetch):
    rows = [_row(f"CVE-2026-{i:04d}") for i in range(50)]
    fetch.records = {r["cve"]: _record("2026-12-01T00:00:00Z") for r in rows}
    skipped = [_row("CVE-2026-9001", bucket="earlier"), _row("CVE-2026-9002", added="2026-11-20"),
               _row("CVE-2019-9003", cve_year=2019)]
    notes = sb.update_annotations(skipped + rows, GO_LIVE, {})
    assert len(fetch.calls) == sb.CVE_LOOKUPS_PER_RUN == len(notes)
    assert not {r["cve"] for r in skipped} & set(fetch.calls)

    fetch.records = {}
    fetch.calls.clear()
    notes2 = sb.update_annotations(rows, GO_LIVE, notes)
    assert len(fetch.calls) == cve_record.STOP_AFTER
    # failed ones go to the back of the queue, so they cannot block the others
    first = list(fetch.calls)
    fetch.calls.clear()
    sb.update_annotations(rows, GO_LIVE, notes2)
    assert not set(first) & set(fetch.calls)


def test_gives_up_after_enough_tries(fetch):
    rows, notes = [_row("CVE-2026-0001")], {}
    for _ in range(sb.CVE_LOOKUP_MAX_TRIES + 5):
        notes = sb.update_annotations(rows, GO_LIVE, notes)
    assert len(fetch.calls) == sb.CVE_LOOKUP_MAX_TRIES


@pytest.mark.parametrize("record", [
    {}, [], {"cveMetadata": {"state": "RESERVED"}}, _record("soon"), _record(None), RuntimeError("timeout")])
def test_bad_records_mean_unknown(fetch, record):
    fetch.records["CVE-2026-0001"] = record
    notes = sb.update_annotations([_row("CVE-2026-0001")], GO_LIVE, {})
    assert notes == {"CVE-2026-0001": {"cve_published": None, "tries": 1}}


def test_missing_fetch_module_is_not_counted_as_a_try(monkeypatch):
    monkeypatch.setitem(sys.modules, "pulse.fetch", None)      # import raises ImportError
    assert sb.update_annotations([_row("CVE-2026-0001")], GO_LIVE, {}) == {}


def test_corrupt_annotations_are_only_a_lost_cache(tmp_path):
    p = tmp_path / sb.ANNOTATIONS_NAME
    assert sb.load_annotations(str(p)) == {}
    p.write_text("{nope")
    assert sb.load_annotations(str(p)) == {}
    p.write_text(json.dumps({"CVE-2026-0001": {"cve_published": 5, "tries": "x"}, "bad": {}}))
    assert sb.load_annotations(str(p)) == {"CVE-2026-0001": {"cve_published": None, "tries": 0}}


# ── with a copy of the committed scoreboard ───────────────────────────────────

def _real_files(tmp_path, monkeypatch):
    for name in ("first_signal.json", "kev_scoreboard.jsonl"):
        shutil.copy(FIXTURES / name, tmp_path / name)
    # a copy too, so a later hand correction does not fail this test
    monkeypatch.setattr(sb, "CORRECTIONS_PATH", FIXTURES / "scoreboard_corrections.yaml")
    return _files(tmp_path)


def test_two_runs_on_real_state_keep_the_published_numbers(tmp_path, fetch, monkeypatch):
    f = _real_files(tmp_path, monkeypatch)
    before = Path(f["scoreboard_file"]).read_text()
    old_rows = sb.load_scoreboard(f["scoreboard_file"])[1]
    assert all(set(r) == ORIGINAL_KEYS for r in old_rows)
    fetch.records = {r["cve"]: _record(r["kev_date_added"] + "T10:00:00Z") for r in old_rows}
    recs = [_rec(r["cve"], r["kev_date_added"]) for r in old_rows]
    shipped = json.loads((FIXTURES / "scoreboard_windows.json").read_text())
    for hours, looked_up in ((0, 20), (3, 40)):
        out = sb.run_scoreboard([], recs, {r["cveID"]: {} for r in recs}, now=NOW + timedelta(hours=hours), **f)
        w = out["windows"]
        assert {d: {k: w[d][k] for k in ("all", "edge", "excluded")} for d in w} == shipped
        assert w["30"]["fair"]["all"]["not_beatable"] == looked_up
        assert w["30"]["fair"]["all"]["earlier"] == w["30"]["all"]["earlier"] == 5
    assert Path(f["scoreboard_file"]).read_text() == before


def test_new_row_is_added_below_untouched_old_ones(tmp_path, fetch, monkeypatch):
    f = _real_files(tmp_path, monkeypatch)
    before = Path(f["scoreboard_file"]).read_text()
    recs = [_rec("CVE-2026-0001", "2026-12-23")]
    sb.run_scoreboard([], recs, {"CVE-2026-0001": {}}, now=NOW, **f)
    after = Path(f["scoreboard_file"]).read_text()
    assert after.startswith(before)
    assert json.loads(after[len(before):])["rule_version"] == 2


# ── hand corrections ──────────────────────────────────────────────────────────

VOID = {"cve": "CVE-2026-0001", "action": "void", "link": "https://n.example/1", "reason": "other bug"}
CREDIT = {"cve": "CVE-2026-0002", "action": "credit", "link": "https://n.example/2",
          "observed_at": "2026-12-10T10:00:00+00:00", "source": "News", "reason": "missed wording"}


def _corrected(tmp_path, monkeypatch, rows, run_entries=(), records=()):
    p = tmp_path / "corrections.yaml"
    p.write_text(json.dumps({"corrections": [VOID, CREDIT]}))
    monkeypatch.setattr(sb, "CORRECTIONS_PATH", p)
    f = _files(tmp_path)
    sb.save_scoreboard(date(2026, 11, 1), rows, f["scoreboard_file"])
    return sb.run_scoreboard(list(run_entries), list(records), {r["cveID"]: {} for r in records}, now=NOW, **f)


def test_corrections_apply_to_the_fair_count(tmp_path, fetch, monkeypatch):
    fetch.records["CVE-2026-0001"] = _record("2026-12-16T09:00:00Z")
    out = _corrected(tmp_path, monkeypatch, [_row("CVE-2026-0001", bucket="earlier", link=VOID["link"]),
                                             _row("CVE-2026-0002")])
    assert out["fair_buckets"] == {"CVE-2026-0001": "not_beatable", "CVE-2026-0002": "earlier"}
    assert fetch.calls == ["CVE-2026-0001"]      # the voided win is looked up, the credited one need not be
    w = out["windows"]["30"]
    assert (w["all"]["earlier"], w["all"]["missed"]) == (1, 1)
    assert (w["fair"]["all"]["earlier"], w["fair"]["all"]["not_beatable"]) == (1, 1)


def test_a_voided_report_does_not_make_a_row_same_run(tmp_path, fetch, monkeypatch):
    news = {"title": "Acme bug exploited in attacks", "summary": "", "cve_ids": ["CVE-2026-0001"],
            "source": "News", "published": "", "link": VOID["link"]}
    recs = [_rec("CVE-2026-0001", "2026-12-23")]
    assert _corrected(tmp_path, monkeypatch, [], [news], recs)["rows"][0]["same_run"] is False
    real = {**news, "link": "https://n.example/real"}
    assert _corrected(tmp_path, monkeypatch, [], [news, {**real, "source": "Blog"}], recs)["rows"][0]["same_run"] is True


# ── rendering ─────────────────────────────────────────────────────────────────

def test_panel_shows_main_and_fair_lines():
    rows = [_row(f"CVE-2026-{i:04d}") for i in range(1, 15)] + [_row("CVE-2026-0100", bucket="earlier")]
    notes = {f"CVE-2026-{i:04d}": {"cve_published": "2026-12-16"} for i in range(1, 5)}
    board = sb.compute_scoreboard(rows, GO_LIVE, NOW.date(), notes)
    md = generate_markdown_report([], "now", scoreboard=board)
    html = generate_html_report([], "now", scoreboard=board)
    for out in (md, html):
        assert "All: Counted 15 · Earlier 1 (7%)" in out
        assert ("All, fairer count: Beatable 11 · Earlier 1 (9%) · Same run as KEV 0 · Same day/late 0"
                " · Missed 10 · Not beatable 4 · CVE date unknown 10") in out
        assert "Fairer count: leaves out" in out
    # a scoreboard without rule 2 numbers still renders
    for w in board["windows"].values():
        del w["fair"]
    del board["fair_buckets"]
    assert "airer count" not in generate_markdown_report([], "now", scoreboard=board)
