"""The gate between the collect job and the publish job (scripts/validate_artifact.py)."""
import importlib.util
import json
import stat
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("validate_artifact", ROOT / "scripts" / "validate_artifact.py")
va = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(va)

HEADER = {"go_live": "2026-11-18"}


def row(n, **kw):
    return {"cve": f"CVE-2026-{n}", "kev_date_added": "2026-12-01", "bucket": "missed", **kw}


def jsonl(*rows):
    return "\n".join(json.dumps(r) for r in rows) + "\n"


def good(run_id="7", **extra):
    run = json.dumps({"run_id": run_id})
    files = {
        "reports/latest.json": run, "reports/latest.md": "# r", "reports/changes.json": run,
        "reports/changes.md": "", "docs/index.html": "<html></html>", "docs/latest.json": run,
        "state/last_run.json": json.dumps({"run_id": run_id, "cves": {}}),
        "state/kev_scoreboard.jsonl": jsonl(HEADER, row(1000)),
    }
    files.update(extra)
    return {k: v for k, v in files.items() if v is not None}


def make_zip(path, files):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, data in (files.items() if isinstance(files, dict) else files):
            zf.writestr(name, data)
    return path


def apply(tmp_path, files, run_id="7"):
    z = make_zip(tmp_path / "a.zip", files)
    return va.main(["apply", str(z), str(tmp_path / "dest"), "--run-id", run_id])


def written(tmp_path):
    d = tmp_path / "dest"
    return sorted(str(p.relative_to(d)) for p in d.rglob("*") if p.is_file())


def test_good_artifact_is_written(tmp_path):
    files = good(**{"docs/health.json": "{}", "state/feed_health.json": "{}", "state/kev_annotations.json": "{}",
                    "state/catalogue_claims.json": "{}", "docs/history.json": "{}", "docs/malware.json": "{}",
                    "state/history.jsonl": '{"a": 1}\n', "docs/feeds/all.xml": "<?xml version='1.0'?><rss/>",
                    "docs/cve/CVE-2026-1000.json": "{}", "docs/agent/v1/index.json": "[]"})
    assert apply(tmp_path, files) == 0
    assert written(tmp_path) == sorted(files)


def test_pack_leaves_other_files_behind_and_round_trips(tmp_path, capsys):
    src = tmp_path / "src"
    for name, data in good(**{"docs/cve/CVE-2026-1000.json": "{}"}).items():
        (src / name).parent.mkdir(parents=True, exist_ok=True)
        (src / name).write_text(data)
    (src / "reports" / "pulse_x.json").write_text("{}")
    (src / "main.py").write_text("x")
    (src / "docs" / "cve" / "evil.sh").write_text("x")
    (src / "docs" / "health.json").symlink_to(src / "main.py")
    out = tmp_path / "out"
    assert va.main(["pack", str(src), str(out), "--run-id", "7"]) == 0
    names = {str(p.relative_to(out)): p.read_text() for p in out.rglob("*") if p.is_file()}
    assert names == good(**{"docs/cve/CVE-2026-1000.json": "{}"})
    log = capsys.readouterr().out
    for left in ("reports/pulse_x.json", "docs/cve/evil.sh", "docs/health.json"):
        assert f"left out: '{left}'" in log
    assert apply(tmp_path, names) == 0


@pytest.mark.parametrize("name", [
    "main.py", ".github/workflows/x.yml", "../reports/latest.md", "/etc/passwd", "reports/../main.py",
    "reports//latest.md", "./reports/latest.md", "reports\\latest.md", "REPORTS/latest.md", ".git/config",
    "docs/feeds/a/b.xml", "docs/feeds/../x.xml", "docs/feeds/.xml", "docs/cve/CVE-2026-1.json",
    "docs/cve/CVE-2026-1000.json\n", "docs/cve/CVE-2026-1000.js", "docs/agent/v1/a.html", "state/x.tmp",
    "scripts/validate_artifact.py",
])
def test_file_off_the_list_is_refused(tmp_path, name):
    assert apply(tmp_path, good(**{name: "{}"})) == 1
    assert written(tmp_path) == []


def test_link_is_refused(tmp_path):
    info = zipfile.ZipInfo("docs/health.json")
    info.external_attr = (stat.S_IFLNK | 0o777) << 16
    assert apply(tmp_path, [*good().items(), (info, "/etc/passwd")]) == 1
    assert written(tmp_path) == []


@pytest.mark.filterwarnings("ignore:Duplicate name")
def test_duplicate_entry_is_refused(tmp_path):
    assert apply(tmp_path, [*good().items(), ("reports/latest.md", "other")]) == 1


@pytest.mark.parametrize("change", [
    {"reports/latest.json": None}, {"state/last_run.json": None}, {"reports/latest.json": "{"},
    {"reports/latest.json": "[]"}, {"docs/health.json": '{"a": NaN}'}, {"docs/health.json": "[" * 200_000},
    {"docs/index.html": b"\xff\xfe"}, {"reports/latest.md": "a\0b"}, {"state/history.jsonl": "[1]\n"},
    {"state/last_run.json": '{"run_id": "7"}'}, {"state/last_run.json": '{"run_id": "6", "cves": {}}'},
    {"docs/feeds/a.xml": '<?xml version="1.0"?><!DOCTYPE a><a/>'}, {"docs/feeds/a.xml": "<html/>"},
])
def test_bad_content_is_refused(tmp_path, change):
    assert apply(tmp_path, good(**change)) == 1
    assert written(tmp_path) == []


def test_other_run_is_refused(tmp_path):
    assert apply(tmp_path, good(run_id="6")) == 1


def test_not_a_zip_is_refused(tmp_path):
    (tmp_path / "a.zip").write_bytes(b"nope")
    assert va.main(["apply", str(tmp_path / "a.zip"), str(tmp_path / "dest"), "--run-id", "7"]) == 1


def test_size_and_count_caps(tmp_path, monkeypatch):
    assert apply(tmp_path, good(**{"reports/changes.md": "a" * (va.MB + 1)})) == 1
    many = {f"docs/feeds/f{i}.xml": "<?xml version='1.0'?><a/>" for i in range(51)}
    assert apply(tmp_path, good(**many)) == 1
    monkeypatch.setattr(va, "MAX_TOTAL", 100)
    assert apply(tmp_path, good()) == 1
    assert written(tmp_path) == []


def test_size_in_the_header_is_not_trusted(tmp_path):
    z = make_zip(tmp_path / "a.zip", good(**{"reports/changes.md": "a" * (3 * va.MB)}))
    raw = z.read_bytes().replace((3 * va.MB).to_bytes(4, "little"), (5).to_bytes(4, "little"))
    z.write_bytes(raw)
    assert va.main(["apply", str(z), str(tmp_path / "dest"), "--run-id", "7"]) == 1


def test_missing_optional_file_is_kept_and_directories_are_mirrored(tmp_path):
    xml = "<?xml version='1.0'?><a/>"
    assert apply(tmp_path, good(**{"docs/health.json": "{}", "docs/feeds/a.xml": xml, "docs/feeds/b.xml": xml})) == 0
    assert apply(tmp_path, good(**{"docs/feeds/b.xml": xml, "state/kev_scoreboard.jsonl": None})) == 0
    names = written(tmp_path)
    assert "docs/health.json" in names and "state/kev_scoreboard.jsonl" in names
    assert [n for n in names if n.startswith("docs/feeds/")] == ["docs/feeds/b.xml"]


@pytest.mark.parametrize("board,code", [
    (jsonl(HEADER, row(1000), row(1001)), 0),             # a new row
    (jsonl(HEADER, row(1000)), 0),                        # unchanged; the bad old line may go
    (jsonl(HEADER), 1), ("", 1),                          # history lost
    (jsonl(HEADER, row(1000, bucket="earlier")), 1),      # history rewritten
    (jsonl({"go_live": "2026-12-20"}, row(1000)), 1),     # go-live moved
])
def test_scoreboard_is_write_once(tmp_path, board, code):
    old = tmp_path / "dest" / "state" / "kev_scoreboard.jsonl"
    old.parent.mkdir(parents=True)
    old.write_text(jsonl(HEADER, row(1000)) + "broken\n")
    assert apply(tmp_path, good(**{"state/kev_scoreboard.jsonl": board})) == code


def test_link_in_the_destination_is_not_followed(tmp_path):
    (tmp_path / "away").mkdir()
    (tmp_path / "dest").mkdir()
    (tmp_path / "dest" / "docs").symlink_to(tmp_path / "away")
    assert apply(tmp_path, good()) == 1
    assert not list((tmp_path / "away").iterdir())


def test_rejection_message_cannot_forge_a_workflow_command(tmp_path, capsys):
    assert apply(tmp_path, good(**{"x\n::error::boo": "x"})) == 1
    assert all(not l.startswith("::") for l in capsys.readouterr().err.splitlines())


def test_malware_list_has_its_own_size_cap(tmp_path):
    assert va.FILES["docs/malware.json"] == (False, "object", 3 * va.MB)
    assert apply(tmp_path, good(**{"docs/malware.json": json.dumps({"a": "x" * 3 * va.MB})})) == 1
    assert apply(tmp_path, good(**{"docs/malware.json": "[]"})) == 1
