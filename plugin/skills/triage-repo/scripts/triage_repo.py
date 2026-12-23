#!/usr/bin/env python3
"""Compare a repo's lockfiles with the versions published by Zero Day Pulse.

    python3 -I triage_repo.py [REPO_FOLDER]        # default: the current folder

For defenders deciding what to patch first. Standard library only, Python 3.8+.

* Reads package-lock.json (npm), *requirements*.txt, .txt files in a requirements folder
  and the files they include with -r (pip), all inside REPO_FOLDER, and nothing else in it. Runs no package manager and writes nothing.
* Makes one request, to the fixed URL below, with nothing about the repo in it. The
  comparison happens on this machine.
* Treats lockfiles and the download as hostile: sizes are capped, links are not
  followed, and nothing is printed unless it fits a strict pattern.

Prints JSON. "check" means the installed version is inside a published affected range:
look at it. It does not mean "vulnerable" (the code may be unused, or patched by a
distributor). "could_not_compare" must be read too. No match never means safe.
"""
import argparse
import json
import os
import re
import stat
import sys
import urllib.request
from datetime import datetime, timezone

URL = "https://peleduri.github.io/zero-day-pulse/agent/v1/findings.json"
MAX_DOWNLOAD = 5_000_000
MAX_LOCKFILE = 50_000_000
MAX_FILES = 100
MAX_FOLDERS = 20_000
MAX_DEPTH = 10
MAX_NAMED = 10              # paths named in one warning
MAX_ROWS = 200              # per list in the output
STALE_AFTER_HOURS = 13
NOTE = ("A package that is not in this result was not matched. That never means it is safe: "
        "the feed holds only the latest report.")

SKIP_FOLDERS = {"node_modules", ".git", ".hg", ".svn", ".tox", ".nox", ".venv", "venv", "site-packages"}
OTHER_LOCKFILES = {"npm-shrinkwrap.json", "yarn.lock", "pnpm-lock.yaml", "bun.lock", "bun.lockb", "uv.lock",
                   "poetry.lock", "Pipfile.lock", "pdm.lock", "pylock.toml", "go.sum", "Cargo.lock", "Gemfile.lock",
                   "composer.lock", "packages.lock.json", "gradle.lockfile", "mix.lock", "pubspec.lock",
                   "Package.resolved"}
_REQUIREMENTS_RE = re.compile(r"(?=.{1,100}\Z)[^/\\]*requirements[^/\\]*\.txt", re.IGNORECASE)
_INCLUDE_RE = re.compile(r"(-r|--requirement|-c|--constraint)(?:\s*=\s*|\s+|(?<=-[rc]))(.+)")
_PLAIN_PATH_RE = re.compile(r"[A-Za-z0-9@_.-]{1,60}(?:/[A-Za-z0-9@_.-]{1,60}){0,7}")

# The same patterns as the published schema
_VERSION = r"v?[0-9][0-9A-Za-z.+_~-]{0,47}"
_BOUND = r"(?:(?:<=|>=|<|>|=) ?)?" + _VERSION
_RANGE = _BOUND + r"(?:, ?" + _BOUND + r"){0,3}"
_AFFECTED_RE = re.compile(r"all versions(?: except the fixed ones)?|" + _RANGE + r"(?:; " + _RANGE + r"){0,6}")
_FIXED_RE = re.compile(_VERSION + r"(?:; " + _VERSION + r"){0,6}")
_NAME_RE = re.compile(r"@?[A-Za-z0-9](?:[A-Za-z0-9._~-]|/(?!/)){0,127}")
_CVE_RE = re.compile(r"CVE-[0-9]{4}-[0-9]{4,19}")
_GHSA_RE = re.compile(r"GHSA(?:-[23456789cfghjmpqrvwx]{4}){3}")
_DAY_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_STAMP_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")


class Problem(Exception):
    """A message that is safe to print: always our own words."""


def fits(regex, value, limit=200):
    return value if isinstance(value, str) and len(value) <= limit and regex.fullmatch(value) else None


def dicts(value):
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []


# ── versions ──────────────────────────────────────────────────────────────────
# parse(text) -> (sort key, sort key without its pre-release part, is a pre-release), or None

_SEMVER_RE = re.compile(r"v?([0-9]+)(?:\.([0-9]+))?(?:\.([0-9]+))?(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
                        r"(?:\+[0-9A-Za-z.-]+)?")
_PEP440_RE = re.compile(
    r"v?(?:([0-9]+)!)?([0-9]+(?:\.[0-9]+)*)"
    r"(?:[-_.]?(alpha|a|beta|b|preview|pre|rc|c)[-_.]?([0-9]*))?"
    r"(?:-([0-9]+)|[-_.]?(post|rev|r)[-_.]?([0-9]*))?"
    r"(?:[-_.]?(dev)[-_.]?([0-9]*))?"
    r"(?:\+[a-z0-9]+(?:[-_.][a-z0-9]+)*)?")
_PRE = {"alpha": "a", "beta": "b", "preview": "rc", "pre": "rc", "c": "rc"}


def parse_npm(text):
    """https://semver.org. Missing minor or patch numbers count as 0."""
    m = _SEMVER_RE.fullmatch(text)
    if not m:
        return None
    base = tuple(int(n or 0) for n in m.group(1, 2, 3))
    final = (base, (1,))
    if not m.group(4):
        return final, final, False
    pre = tuple((0, int(p), "") if p.isdigit() else (1, 0, p) for p in m.group(4).split("."))
    return (base, (0, pre)), final, True


def parse_pip(text):
    """Order from https://packaging.python.org/en/latest/specifications/version-specifiers/.
    A local part (+cu118) is ignored."""
    m = _PEP440_RE.fullmatch(text.lower())
    if not m:
        return None
    epoch, release, pre, pre_n, post_dash, post, post_n, dev, dev_n = m.groups()
    numbers = [int(n) for n in release.split(".")]
    while len(numbers) > 1 and numbers[-1] == 0:
        numbers.pop()
    head = (int(epoch or 0), tuple(numbers))
    has_post = post is not None or post_dash is not None
    if pre:
        pre_key = (1, _PRE.get(pre, pre), int(pre_n or 0))
    else:
        pre_key = (0,) if dev and not has_post else (2,)
    post_key = (1, int(post_dash or post_n or 0)) if has_post else (0,)
    dev_key = (0, int(dev_n or 0)) if dev else (1,)
    return (head, pre_key, post_key, dev_key), (head, (2,), (0,), (1,)), bool(pre or dev)


PARSERS = {"npm": parse_npm, "pip": parse_pip}


def _inside(key, bounds):
    tests = {"<": lambda b: key < b, "<=": lambda b: key <= b, ">": lambda b: key > b, ">=": lambda b: key >= b,
             "=": lambda b: key == b}
    return all(tests[op](b) for op, b in bounds)


def _same_start(installed, bound):
    """npm reads "<= 1.2" as "up to every 1.2.x", other tools as "up to 1.2.0". For a version
    that begins with such a shorter bound, the published range does not say which."""
    a, b = re.findall(r"[0-9]+", installed)[:3], re.findall(r"[0-9]+", bound.partition("-")[0])
    return len(b) < 3 and [int(n) for n in a[:len(b)]] == [int(n) for n in b]


def in_range(ecosystem, installed, affected):
    """True, False, or None when that cannot be said with confidence."""
    parse = PARSERS[ecosystem]
    version = parse(installed)
    if version is None:
        return None
    if affected == "all versions":
        return True
    key, final, is_pre = version
    unsure = False
    for part in affected.split("; "):
        bounds, short = [], False
        for bound in part.split(","):
            m = re.fullmatch(r" ?(<=|>=|<|>|=)? ?(.+)", bound)
            limit = parse(m.group(2)) if m else None
            if limit is None:
                bounds = None
                break
            op = m.group(1) or "="
            bounds.append((op, limit[0]))
            short = short or (ecosystem == "npm" and op in ("<=", "=", ">") and _same_start(installed, m.group(2)))
        if bounds is None or short:
            unsure = True
        elif _inside(key, bounds):
            return True
        elif is_pre and _inside(final, bounds):
            unsure = True       # 2.0.0-beta.1 against ">= 2.0.0": the published range does not say
    return None if unsure else False


# ── lockfiles ─────────────────────────────────────────────────────────────────

def pip_name(name):
    return re.sub(r"[-_.]+", "-", name).lower()


def named(paths, root):
    """"a, b and 3 more", for a warning."""
    names = sorted({shown(p, root) for p in paths})
    more = len(paths) - min(len(names), MAX_NAMED)
    return ", ".join(names[:MAX_NAMED]) + (" and %d more" % more if more > 0 else "")


def find_files(root):
    """(lockfiles, other lockfile names seen, problems). Never follows a link. Whatever is
    not searched is a problem to report, except SKIP_FOLDERS."""
    found, others, problems, folders = [], set(), [], 0
    deep, linked, closed = [], [], []
    for folder, subfolders, names in os.walk(root, followlinks=False, onerror=lambda e: closed.append(e.filename)):
        folders += 1
        rel = os.path.relpath(folder, root)
        depth = 0 if rel == "." else rel.count(os.sep) + 1
        inside = sorted(d for d in subfolders if d not in SKIP_FOLDERS)
        linked += [os.path.join(folder, d) for d in inside if os.path.islink(os.path.join(folder, d))]
        if depth >= MAX_DEPTH:
            deep += [os.path.join(folder, d) for d in inside if not os.path.islink(os.path.join(folder, d))]
            inside = []
        subfolders[:] = inside
        if folders > MAX_FOLDERS or len(found) >= MAX_FILES:
            problems.append("Too many folders or files: the rest of the repo was not searched.")
            break
        in_requirements = os.path.basename(folder).lower() == "requirements" and rel != "."
        for name in sorted(names):
            if name in OTHER_LOCKFILES:
                others.add(name)
            elif (name == "package-lock.json" or _REQUIREMENTS_RE.fullmatch(name)
                    or (in_requirements and name.lower().endswith(".txt"))):
                found.append(os.path.join(folder, name))
    if len(found) > MAX_FILES:
        problems.append("%d lockfiles over the limit of %d were not read." % (len(found) - MAX_FILES, MAX_FILES))
    if deep:
        problems.append("%d folders below level %d were not searched: %s." % (len(deep), MAX_DEPTH, named(deep, root)))
    if linked:
        problems.append("%d linked folders were not followed: %s." % (len(linked), named(linked, root)))
    if closed:
        problems.append("%d folders could not be opened: %s." % (len(closed), named(closed, root)))
    return found[:MAX_FILES], sorted(others), problems


def shown(path, root):
    rel = os.path.relpath(path, root).replace(os.sep, "/")
    return rel if _PLAIN_PATH_RE.fullmatch(rel) else "(file with an unusual path)"


def read_file(path):
    info = os.lstat(path)
    if not stat.S_ISREG(info.st_mode):
        raise Problem("is a link or not a regular file")
    if info.st_size > MAX_LOCKFILE:
        raise Problem("is too large")
    with open(path, "rb") as fh:
        data = fh.read(MAX_LOCKFILE + 1)
    if len(data) > MAX_LOCKFILE:
        raise Problem("is too large")
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return data.decode("utf-16", "replace")
    return data.decode("utf-8-sig", "replace")


def read_npm(text):
    """[(name, version or None, reason)] from lockfileVersion 1, 2 or 3."""
    try:
        lock = json.loads(text)
    except (ValueError, RecursionError):
        raise Problem("is not valid JSON")
    if not isinstance(lock, dict) or not isinstance(lock.get("packages", lock.get("dependencies")), dict):
        raise Problem("has no package list")
    out = []

    def add(name, version, resolved):
        if isinstance(version, str) and version.startswith("npm:"):       # alias in version 1
            name, _, version = version[4:].rpartition("@")
        if not isinstance(name, str) or not name:
            return
        source = resolved if isinstance(resolved, str) else ""
        if (source and not source.startswith(("https://", "http://"))) or (
                isinstance(version, str) and re.match(r"(?:git|file|github|https?)[+:]", version)):
            out.append((name, None, "not installed from a registry"))
        elif fits(re.compile(_VERSION), version):
            out.append((name, version, ""))
        else:
            out.append((name, None, "no readable version in the lockfile"))

    if not isinstance(lock.get("packages", {}), dict):
        raise Problem("has no package list")
    # Some tools leave "packages" empty and fill "dependencies"
    if any("node_modules/" in place for place in lock.get("packages", {})) or not lock.get("dependencies"):
        for place, p in lock.get("packages", {}).items():
            # Paths outside node_modules are the repo's own packages; a link points to one
            if isinstance(p, dict) and "node_modules/" in place and not p.get("link"):
                add(p.get("name") or place.rpartition("node_modules/")[2], p.get("version"), p.get("resolved"))
        return out
    if not isinstance(lock["dependencies"], dict):
        raise Problem("has no package list")
    todo = [lock["dependencies"]]
    while todo:
        for name, p in todo.pop().items():
            if isinstance(p, dict):
                add(name, p.get("version"), p.get("resolved"))
                if isinstance(p.get("dependencies"), dict):
                    todo.append(p["dependencies"])
    return out


_REQUIREMENT_RE = re.compile(r"([A-Za-z0-9][A-Za-z0-9._-]{0,127})\s*(?:\[[^\]]*\])?\s*(.*)", re.DOTALL)
_PINNED_RE = re.compile(r"={2,3}\s*(" + _VERSION + r")")


def read_pip(text):
    """[(name, version or None, reason)] from the format at
    https://pip.pypa.io/en/stable/reference/requirements-file-format/"""
    out = []
    for line in re.sub(r"\\\r?\n", "", text).splitlines():
        line = re.sub(r"(?:^|\s)#.*", "", line[:20_000]).strip()
        if not line:
            continue
        if line.startswith("-"):
            if re.match(r"(?:-e|--editable)", line):      # -r and -c: see included()
                out.append(("", None, "line that points elsewhere"))
            continue
        m = None if re.match(r"[A-Za-z+]+:", line) else _REQUIREMENT_RE.fullmatch(line)
        if not m:
            out.append(("", None, "a URL, a path or an unreadable line"))
            continue
        rest = re.split(r";|\s--", m.group(2), maxsplit=1)[0].strip()
        pinned = _PINNED_RE.fullmatch(rest)
        if pinned:
            out.append((pip_name(m.group(1)), pinned.group(1), ""))
        else:
            reason = "installed from a URL" if rest.startswith("@") else "not pinned to one version with =="
            out.append((pip_name(m.group(1)), None, reason))
    return out


# ── published findings ────────────────────────────────────────────────────────

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def download():
    request = urllib.request.Request(URL, headers={"User-Agent": "zero-day-pulse-triage", "Accept": "application/json"})
    with urllib.request.build_opener(_NoRedirect).open(request, timeout=20) as reply:
        return reply.read(MAX_DOWNLOAD + 1)


def load_findings(data):
    """(generated_at, findings), with only the fields we use and only values that fit."""
    if len(data) > MAX_DOWNLOAD:
        raise Problem("The published file is too large.")
    try:
        doc = json.loads(data.decode("utf-8"))
    except (ValueError, RecursionError):
        raise Problem("The published file is not valid JSON.")
    if not isinstance(doc, dict) or doc.get("schema_version") != 1 or not isinstance(doc.get("findings"), list):
        raise Problem("The published file is not in the format this script knows (schema_version 1).")
    stamp = fits(_STAMP_RE, doc.get("generated_at"))
    try:
        generated = datetime.strptime(stamp or "", "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        raise Problem("The published file does not say when it was made.")
    findings = []
    for f in dicts(doc["findings"]):
        cves = []
        for c in dicts(f.get("cves")):
            if fits(_CVE_RE, c.get("id")):
                epss, due = c.get("epss"), fits(_DAY_RE, c.get("kev_due_date"))
                cve = {"id": c["id"], "in_kev": c["in_kev"] if isinstance(c.get("in_kev"), bool) else None,
                       "epss": epss if type(epss) in (int, float) and 0 <= epss <= 1 else None}
                if due:
                    cve["kev_due_date"] = due
                cves.append(cve)
        packages = [{"ecosystem": p["ecosystem"], "name": p["name"],
                     "affected": fits(_AFFECTED_RE, p.get("affected")), "fixed": fits(_FIXED_RE, p.get("fixed")),
                     "cve": fits(_CVE_RE, p.get("cve"))}
                    for p in dicts(f.get("packages"))
                    if p.get("ecosystem") in tuple(PARSERS) and fits(_NAME_RE, p.get("name"))]
        left = f.get("packages_left_out")
        findings.append({"cves": cves, "ghsa": fits(_GHSA_RE, f.get("ghsa")), "packages": packages,
                         "left_out": left if type(left) is int and 0 < left < 10 ** 6 else 0})
    return generated, findings


# ── compare ───────────────────────────────────────────────────────────────────

def compare(findings, installed):
    """(check, could_not_compare, matches outside every range). ``installed`` maps
    (ecosystem, name) -> {(version or None, reason): {files}}."""
    check, unsure, outside = [], [], 0
    for f in findings:
        by_package = {}
        for p in f["packages"]:
            name = pip_name(p["name"]) if p["ecosystem"] == "pip" else p["name"]
            by_package.setdefault((p["ecosystem"], name, p["cve"]), []).append(p)
        for (ecosystem, name, cve), published in by_package.items():
            key = (ecosystem, name)
            # The versions belong to this CVE. Without one, to the finding as a whole
            cves = [c for c in f["cves"] if c["id"] == cve] or f["cves"]
            for (version, reason), files in sorted(installed.get(key, {}).items(), key=str):
                row = {"ecosystem": key[0], "name": published[0]["name"], "installed": version,
                       "affected": [p["affected"] for p in published if p["affected"]],
                       "fixed": [p["fixed"] for p in published if p["fixed"]],
                       "cves": cves, "ghsa": f["ghsa"], "files": sorted(files)}
                results = [None if version is None or not p["affected"] else in_range(key[0], version, p["affected"])
                           for p in published]
                if True in results:
                    check.append(row)
                elif None in results:
                    if version is not None:
                        reason = ("no usable affected range was published" if len(row["affected"]) < len(published)
                                  else "the versions cannot be ordered with confidence")
                    unsure.append({**row, "reason": reason})
                else:
                    outside += 1

    def urgency(row):
        return (-any(c["in_kev"] is True for c in row["cves"]),
                -max([c["epss"] or 0 for c in row["cves"]] or [0]), row["name"])
    return sorted(check, key=urgency), sorted(unsure, key=urgency), outside


def included(text, path, root):
    """[(kind, file inside the repo or None)] for every -r and -c line."""
    out = []
    for line in re.sub(r"\\\r?\n", "", text).splitlines():
        m = _INCLUDE_RE.match(re.sub(r"(?:^|\s)#.*", "", line[:20_000]).strip())
        if not m:
            continue
        kind, name = ("-r" if m.group(1) in ("-r", "--requirement") else "-c"), m.group(2).strip().strip("\"'")
        target = None
        if "\0" not in name and len(name) < 1000 and not re.match(r"[A-Za-z][A-Za-z0-9+.-]+:", name):
            place = os.path.normpath(os.path.join(os.path.dirname(path), name))
            rel = os.path.relpath(place, root) if os.path.splitdrive(place)[0] == os.path.splitdrive(root)[0] else ".."
            if rel.split(os.sep)[0] != os.pardir and os.path.realpath(place) == os.path.join(os.path.realpath(root), rel):
                target = place
        out.append((kind, target))
    return out


def triage(root, data, now=None):
    now = now or datetime.now(timezone.utc)
    if not os.path.isdir(root):
        raise Problem("The repo folder does not exist.")
    root = os.path.abspath(root)
    generated, findings = load_findings(data)
    todo, others, warnings = find_files(root)
    installed, read, count, loose = {}, [], 0, 0
    done, includes = set(), []
    while todo:
        path = todo.pop(0)
        if path in done:
            continue
        done.add(path)
        if len(done) > MAX_FILES:
            warnings.append("Too many included files: %s and others were not read." % shown(path, root))
            break
        npm = os.path.basename(path) == "package-lock.json"
        try:
            text = read_file(path)
            entries = (read_npm if npm else read_pip)(text)
        except Problem as e:
            warnings.append("%s %s: not checked." % (shown(path, root), e))
            continue
        except OSError:
            warnings.append("%s could not be opened: not checked." % shown(path, root))
            continue
        read.append(shown(path, root))
        if not npm:
            for kind, target in included(text, path, root):
                includes.append((read[-1], kind, target))
                if kind == "-r" and target:
                    todo.append(target)
            if not entries and text.strip() and not any(source == read[-1] for source, _, _ in includes):
                warnings.append("%s names no package." % read[-1])
        elif not entries:
            warnings.append("%s lists no installed package." % read[-1])
        for name, version, reason in entries:
            count += 1
            loose += version is None
            installed.setdefault(("npm" if npm else "pip", name), {}).setdefault((version, reason), set()).add(read[-1])
    unread = {}
    for source, kind, target in includes:
        if target is None or shown(target, root) not in read:
            name = "a file or address outside the repo" if target is None else shown(target, root)
            unread.setdefault("%s (%s in %s)" % (name, kind, source), None)
    if unread:
        lines = list(unread)
        warnings.append("Included but not read: %s%s." % (
            ", ".join(lines[:MAX_NAMED]), " and %d more" % (len(lines) - MAX_NAMED) if len(lines) > MAX_NAMED else ""))
    if not read:
        warnings.append("No package-lock.json or requirements .txt file was read, so nothing was compared.")
    if others:
        warnings.append("Not supported, so not checked: %s." % ", ".join(others))
    left_out = sum(f["left_out"] for f in findings)
    if left_out:
        warnings.append("The feed left out %d packages of long or unusual advisories, so they were not compared." % left_out)
    age = round((now - generated).total_seconds() / 3600, 1)
    if age > STALE_AFTER_HOURS:
        warnings.append("The published data is %s hours old. Newer findings may be missing." % age)
    elif age < -1:
        warnings.append("The published data is dated in the future. Check this computer's clock.")
    check, unsure, outside = compare(findings, installed)
    if len(check) > MAX_ROWS or len(unsure) > MAX_ROWS:
        warnings.append("Only the first %d rows of a list are shown." % MAX_ROWS)
    return {
        "note": NOTE, "data_generated_at": generated.strftime("%Y-%m-%dT%H:%M:%SZ"), "data_age_hours": age,
        "warnings": warnings, "files_read": read, "folders_never_searched": sorted(SKIP_FOLDERS),
        "counts": {"check": len(check), "could_not_compare": len(unsure),
                   "matched_outside_the_affected_range": outside,
                   "locked_packages": count, "locked_packages_without_exact_version": loose,
                   "findings": len(findings), "packages_left_out_by_the_feed": left_out,
                   "findings_without_npm_or_pip_package": sum(1 for f in findings if not f["packages"])},
        "check": check[:MAX_ROWS], "could_not_compare": unsure[:MAX_ROWS],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("repo", nargs="?", default=".", help="repo folder (default: the current folder)")
    args = parser.parse_args(argv)
    try:
        try:
            data = download()
        except Exception as e:
            raise Problem("Could not download the published findings (%s)." % type(e).__name__)
        result = triage(args.repo, data)
    except Problem as e:
        print(json.dumps({"error": str(e), "note": NOTE}))
        return 2
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
