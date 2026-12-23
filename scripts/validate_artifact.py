#!/usr/bin/env python3
"""Gate between the collect job (reads untrusted feeds) and the publish job (can write).

    validate_artifact.py pack  SRC_DIR OUT_DIR  --run-id ID   # collect: copy the allowed files
    validate_artifact.py apply ZIP     DEST_DIR --run-id ID   # publish: check the zip, then write

Standard library only: the publish job installs nothing. ``apply`` never extracts the
zip. It reads each entry with a size cap, checks everything in memory, and only then
writes to paths taken from the lists below. One problem rejects the whole artifact.

A new output file is one line in FILES, a new output directory one line in DIRS.
"""
import argparse
import json
import re
import stat
import sys
import zipfile
import zlib
from pathlib import Path

KB, MB = 1024, 1024 * 1024
MAX_ZIP = 50 * MB        # compressed
MAX_TOTAL = 100 * MB     # all files, uncompressed
MAX_ENTRIES = 10_000

# path: (required, kind, max bytes)
FILES = {
    "reports/latest.json":        (True,  "object", 20 * MB),
    "reports/latest.md":          (True,  "text",   5 * MB),
    "reports/changes.json":       (True,  "object", 1 * MB),
    "reports/changes.md":         (False, "text",   1 * MB),
    "docs/index.html":            (True,  "text",   10 * MB),
    "docs/latest.json":           (True,  "object", 20 * MB),
    "docs/scoreboard.json":       (False, "object", 5 * MB),
    "docs/health.json":           (False, "json",   1 * MB),
    "docs/history.json":          (False, "object", 5 * MB),
    "docs/malware.json":          (False, "object", 3 * MB),
    "docs/sitemap.xml":           (False, "xml",    1 * MB),
    "state/last_run.json":        (True,  "object", 5 * MB),
    "state/first_signal.json":    (False, "object", 5 * MB),
    "state/kev_scoreboard.jsonl": (False, "jsonl",  10 * MB),
    "state/kev_annotations.json": (False, "json",   5 * MB),
    "state/catalogue_claims.json": (False, "object", 2 * MB),
    "state/feed_health.json":     (False, "json",   1 * MB),
    "state/history.jsonl":        (False, "jsonl",  20 * MB),
}

# directory: (file name pattern, max files, max bytes per file). Never recursive.
# The artifact holds the whole directory, so files it no longer has are removed.
DIRS = {
    "docs/feeds":    (r"[a-z0-9][a-z0-9_-]{0,99}\.xml",                50,   5 * MB),
    "docs/cve":      (r"(?:index|CVE-\d{4}-\d{4,19})\.(?:json|html)",  5000, 256 * KB),
    "docs/agent/v1": (r"[A-Za-z0-9][A-Za-z0-9_-]{0,99}\.json",         500,  5 * MB),
}

# Files that must carry this run's id, so an artifact of another run is refused
RUN_ID_FILES = ("reports/changes.json", "reports/latest.json", "docs/latest.json", "state/last_run.json")
SCOREBOARD = "state/kev_scoreboard.jsonl"
KINDS = {".json": "json", ".xml": "xml", ".html": "text"}


class Rejected(Exception):
    pass


def rule(name):
    """(kind, max bytes) for an allowed path, else None."""
    if name in FILES:
        return FILES[name][1:]
    folder, _, base = name.rpartition("/")
    if folder in DIRS and re.fullmatch(DIRS[folder][0], base, re.ASCII):
        return KINDS[Path(base).suffix], DIRS[folder][2]
    return None


# ── readers ───────────────────────────────────────────────────────────────────

def read_zip(path):
    """{name: bytes} from an artifact zip. Rejects anything not on the lists."""
    if Path(path).stat().st_size > MAX_ZIP:
        raise Rejected("zip is too large")
    files, total = {}, 0
    with zipfile.ZipFile(path) as zf:
        infos = zf.infolist()
        if len(infos) > MAX_ENTRIES:
            raise Rejected(f"{len(infos)} entries")
        for info in infos:
            name, mode = info.filename, info.external_attr >> 16
            if stat.S_IFMT(mode) not in (0, stat.S_IFREG, stat.S_IFDIR):
                raise Rejected(f"{name!r} is not a regular file")
            if name.endswith("/") and info.file_size == 0:
                continue  # directory entry: nothing is ever created from it
            limit = rule(name)
            if limit is None or info.orig_filename != name:
                raise Rejected(f"{info.orig_filename!r} is not an allowed file")
            if name in files:
                raise Rejected(f"{name} appears twice")
            with zf.open(info) as fh:
                files[name] = fh.read(limit[1] + 1)  # the size in the header is not trusted
            total += len(files[name])
            if total > MAX_TOTAL:
                raise Rejected("too much data")
    return files


def read_tree(root):
    """{name: bytes} of the allowed files under root. Names whatever is left behind,
    so a new output file missing from the lists shows up in the log."""
    files = {}
    for top in ("reports", "docs", "state"):
        for p in sorted(Path(root, top).rglob("*")):
            name = p.relative_to(root).as_posix()
            limit = rule(name)
            if limit and p.is_file() and not p.is_symlink():
                with p.open("rb") as fh:
                    files[name] = fh.read(limit[1] + 1)
            elif not p.is_dir() and p.name != ".gitkeep":
                print(f"left out: {name!r}")
    return files


# ── checks ────────────────────────────────────────────────────────────────────

def _no_constant(value):
    raise ValueError(f"{value} is not JSON")


def _loads(text):
    return json.loads(text, parse_constant=_no_constant)


def _check_content(name, kind, data):
    text = data.decode("utf-8")
    if "\0" in text:
        raise ValueError("NUL byte")
    if kind in ("object", "json"):
        if not isinstance(_loads(text), dict if kind == "object" else (dict, list)):
            raise ValueError("wrong JSON type")
    elif kind == "jsonl":
        for line in text.split("\n"):
            if line.strip() and not isinstance(_loads(line), dict):
                raise ValueError("a line is not a JSON object")
    elif kind == "xml":
        # Not parsed here (defusedxml is not installed); a feed never needs a DTD
        if not text.startswith("<?xml") or "<!doctype" in text.lower() or "<!entity" in text.lower():
            raise ValueError("not plain XML")


def _scoreboard(text):
    """(go-live header or None, {cve: row}) using the same row rules as pulse/scoreboard.py."""
    go_live, rows = None, {}
    for n, line in enumerate(text.splitlines()):
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if not isinstance(row, dict):
            continue
        if n == 0 and "cve" not in row:
            go_live = row.get("go_live")
            continue
        cve = str(row.get("cve") or "").strip().upper()
        if (re.fullmatch(r"CVE-\d{4}-\d{4,19}", cve, re.ASCII)   # as in pulse/cve.py
                and re.match(r"\d{4}-\d{2}-\d{2}", str(row.get("kev_date_added")))
                and row.get("bucket") in ("earlier", "same_day_or_late", "missed")):
            rows.setdefault(cve, {**row, "cve": cve})
    return go_live, rows


def check(files, run_id, previous=None):
    """Raise Rejected unless this is a complete, well-formed result of run `run_id`.
    `previous` is the published tree: its write-once scoreboard rows must survive."""
    missing = [n for n, (required, *_) in FILES.items() if required and n not in files]
    if missing:
        raise Rejected(f"missing: {', '.join(missing)}")
    for folder, (_, max_files, _) in DIRS.items():
        count = sum(n.rpartition("/")[0] == folder for n in files)
        if count > max_files:
            raise Rejected(f"{folder}: {count} files, at most {max_files}")
    if sum(map(len, files.values())) > MAX_TOTAL:
        raise Rejected("too much data")
    for name, data in files.items():
        kind, cap = rule(name)
        if len(data) > cap:
            raise Rejected(f"{name} is over {cap} bytes")
        try:
            _check_content(name, kind, data)
        except (ValueError, RecursionError) as e:
            raise Rejected(f"{name}: {e}")
    for name in RUN_ID_FILES:
        if str(json.loads(files[name]).get("run_id")) != str(run_id):
            raise Rejected(f"{name} is not from run {run_id}")
    if not isinstance(json.loads(files["state/last_run.json"]).get("cves"), dict):
        raise Rejected("state/last_run.json has no watchlist")
    old = Path(previous, SCOREBOARD) if previous else None
    if old and old.is_file() and SCOREBOARD in files:
        old_live, old_rows = _scoreboard(old.read_text(encoding="utf-8", errors="replace"))
        new_live, new_rows = _scoreboard(files[SCOREBOARD].decode("utf-8"))
        if old_live and new_live != old_live:
            raise Rejected("the scoreboard go-live date changed")
        lost = [c for c, row in old_rows.items() if new_rows.get(c) != row]
        if lost:
            raise Rejected(f"write-once scoreboard rows changed or missing: {', '.join(lost[:5])}")


def write(files, dest):
    """Write to dest. A single file the artifact lacks is kept; DIRS are mirrored."""
    dest = Path(dest)
    for name in files:
        for parent in list(Path(name).parents)[:-1]:
            if (dest / parent).is_symlink():
                raise Rejected(f"{parent} is a link in the destination")
    for folder in {n.rpartition("/")[0] for n in files} & set(DIRS):
        for p in (dest / folder).glob("*"):
            if f"{folder}/{p.name}" not in files and (p.is_file() or p.is_symlink()):
                p.unlink()
    for name, data in files.items():
        p = dest / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.unlink(missing_ok=True)
        p.write_bytes(data)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("mode", choices=("pack", "apply"))
    parser.add_argument("source")
    parser.add_argument("dest")
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args(argv)
    try:
        files = read_tree(args.source) if args.mode == "pack" else read_zip(args.source)
        check(files, args.run_id, previous=args.dest)
        write(files, args.dest)
    except (Rejected, OSError, zipfile.BadZipFile, NotImplementedError, RuntimeError,
            EOFError, zlib.error) as e:
        # repr: a file name in the message must not be able to print a workflow command
        print(f"artifact rejected: {str(e)!r}", file=sys.stderr)
        return 1
    print(f"{args.mode}: {len(files)} files, {sum(map(len, files.values()))} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
