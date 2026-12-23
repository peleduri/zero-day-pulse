"""Publishing to the data branch (scripts/), against a real local bare repository."""
import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "data_branch.sh"
GATE = ROOT / "scripts" / "validate_artifact.py"
ROW = {"cve": "CVE-2026-1000", "kev_date_added": "2026-12-01", "bucket": "missed"}
BOARD = json.dumps({"go_live": "2026-11-18"}) + "\n" + json.dumps(ROW) + "\n"


class Repo:
    def __init__(self, tmp):
        self.tmp, self.remote, self.n = tmp, tmp / "remote.git", 0
        self.env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "DATA_REMOTE": str(self.remote), "GIT_CONFIG_GLOBAL": "/dev/null",
                    "GIT_CONFIG_SYSTEM": "/dev/null"}
        self.env.pop("GIT_TOKEN", None)
        self.git("init", "-q", "--bare", "-b", "main", str(self.remote))
        self.main = tmp / "main"
        put(self.main, {"state/last_run.json": watchlist("1", "CVE-2026-1"), "state/kev_scoreboard.jsonl": BOARD,
                        "reports/latest.md": "old", "reports/.gitkeep": "", "docs/index.html": "old", "main.py": "x"})
        self.git("init", "-q", "-b", "main", cwd=self.main)
        self.git("add", "-A", cwd=self.main)
        self.git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "main", cwd=self.main)
        self.git("push", "-q", str(self.remote), "main", cwd=self.main)

    def git(self, *args, cwd=None):
        return subprocess.run(["git", *args], cwd=cwd or self.tmp, env=self.env, check=True,
                              capture_output=True, text=True).stdout.strip()

    def sh(self, run, *args):
        return subprocess.run(["bash", str(SCRIPT), *map(str, args)], env={**self.env, "GITHUB_RUN_ID": run},
                              cwd=self.tmp, capture_output=True, text=True)

    def restore(self, run):
        """The collect job's view: (base, restored tree)."""
        self.n += 1
        tree = self.tmp / f"collect{self.n}"
        self.git("clone", "-q", str(self.remote), str(tree))
        out = self.sh(run, "restore", tree)
        assert out.returncode == 0, out.stderr
        assert out.stdout.startswith("base=") and out.stdout.count("\n") == 1
        return out.stdout.strip()[5:], tree

    def publish(self, run, base, files):
        """The publish job. True if it got as far as a successful push."""
        self.n += 1
        work, z = self.tmp / f"work{self.n}", self.tmp / f"a{self.n}.zip"
        with zipfile.ZipFile(z, "w") as zf:
            for name, data in files.items():
                zf.writestr(name, data)
        if self.sh(run, "prepare", work, self.main, base).returncode:
            return False
        if subprocess.run([sys.executable, "-I", str(GATE), "apply", str(z), str(work), "--run-id", run],
                          capture_output=True).returncode:
            return False
        return self.sh(run, "push", work).returncode == 0

    def show(self, path, ref="data"):
        return self.git("show", f"{ref}:{path}", cwd=self.remote) + "\n"

    def log(self, ref="data"):
        return self.git("log", "--format=%H", ref, cwd=self.remote).split()

    def refs(self):
        return self.git("for-each-ref", cwd=self.remote)


def put(root, files):
    for name, data in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(data)


def watchlist(run, *cves):
    return json.dumps({"run_id": run, "cves": {c: {} for c in cves}}) + "\n"


def results(run, **extra):
    r = json.dumps({"run_id": run}) + "\n"
    return {"reports/latest.json": r, "reports/latest.md": f"run {run}\n", "reports/changes.json": r,
            "reports/changes.md": "comment\n", "docs/index.html": "new\n", "docs/latest.json": r,
            "state/last_run.json": watchlist(run, "CVE-2026-1", f"CVE-2026-{run}"),
            "state/kev_scoreboard.jsonl": BOARD, **extra}


@pytest.fixture
def repo(tmp_path):
    return Repo(tmp_path)


def test_first_run_seeds_from_main_then_publishes(repo):
    main = repo.log("main")
    base, tree = repo.restore("2")
    assert base == "none"
    assert "CVE-2026-1" in (tree / "state/last_run.json").read_text()  # main's watchlist
    files = results("2")
    del files["state/kev_scoreboard.jsonl"]
    assert repo.publish("2", base, files)
    commits = repo.log()
    assert len(commits) == 2
    assert repo.show("state/last_run.json", commits[1]) == watchlist("1", "CVE-2026-1")
    assert repo.show("state/kev_scoreboard.jsonl") == BOARD  # kept though this run had none
    assert repo.show("reports/latest.md") == "run 2\n"
    names = repo.git("ls-tree", "-r", "--name-only", "data", cwd=repo.remote).split()
    assert {n.split("/")[0] for n in names} == {"docs", "reports", "state"}
    assert "reports/changes.md" not in names
    assert repo.log("main") == main


def test_second_run_builds_on_the_first(repo):
    assert repo.publish("2", "none", results("2"))
    first = repo.log()
    base, tree = repo.restore("3")
    assert base == first[0]
    assert "CVE-2026-2" in (tree / "state/last_run.json").read_text()
    assert (tree / "main.py").exists()
    assert repo.publish("3", base, results("3"))
    assert repo.log()[1:] == first


def test_unchanged_run_succeeds_without_a_commit(repo):
    assert repo.publish("2", "none", results("2"))
    refs = repo.refs()
    assert repo.publish("2", repo.log()[0], results("2"))
    assert repo.refs() == refs


def test_rerun_of_the_publish_job_after_its_own_push(repo):
    assert repo.publish("2", "none", results("2"))
    refs = repo.refs()
    assert repo.publish("2", "none", results("2"))
    assert repo.refs() == refs


def test_old_run_cannot_overwrite_newer_data(repo):
    assert repo.publish("2", "none", results("2"))
    base = repo.log()[0]
    assert repo.publish("3", base, results("3"))
    refs = repo.refs()
    assert not repo.publish("2", "none", results("2"))
    assert not repo.publish("4", base, results("4"))
    assert repo.refs() == refs


@pytest.mark.parametrize("extra", [
    {".github/workflows/x.yml": "on: push"}, {"../main/main.py": "x"}, {".git/config": "x"},
    {"state/kev_scoreboard.jsonl": ""}, {"reports/changes.json": '{"run_id": "1"}'},
])
def test_hostile_artifact_changes_nothing(repo, extra):
    assert not repo.publish("2", "none", results("2", **extra))  # also on a first run
    assert repo.publish("2", "none", results("2"))
    refs = repo.refs()
    assert not repo.publish("3", repo.log()[0], results("3", **extra))
    assert repo.refs() == refs


def test_unreachable_remote_is_not_a_first_run(repo):
    repo.env["DATA_REMOTE"] = str(repo.tmp / "nowhere.git")
    out = repo.sh("2", "restore", repo.tmp / "x")
    assert out.returncode != 0 and "base=" not in out.stdout


def test_deleted_branch_and_bad_base_are_refused(repo):
    assert not repo.publish("3", "a" * 40, results("3"))
    assert not repo.publish("3", "$(id)", results("3"))
    assert "refs/heads/data" not in repo.refs()


def test_push_is_refused_when_the_branch_moves_in_between(repo):
    assert repo.publish("2", "none", results("2"))
    work = repo.tmp / "late"
    assert repo.sh("3", "prepare", work, repo.main, repo.log()[0]).returncode == 0
    assert repo.publish("4", repo.log()[0], results("4"))
    refs = repo.refs()
    put(work, results("3"))
    assert repo.sh("3", "push", work).returncode != 0
    assert repo.refs() == refs


def test_cve_pages_reach_pages_but_not_the_branch(repo):
    """Through the real pack step, with main's .gitignore, over two runs."""
    put(repo.main, {".gitignore": (ROOT / ".gitignore").read_text()})
    repo.git("add", "-A", cwd=repo.main)
    repo.git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "ignore", cwd=repo.main)
    repo.git("push", "-q", str(repo.remote), "main", cwd=repo.main)

    def run(run_id, *cves):
        base, tree = repo.restore(run_id)
        assert not (tree / "docs" / "cve").exists()
        pages = {f"docs/cve/{c}.{ext}": "{}" for c in cves for ext in ("html", "json")}
        put(tree, results(run_id, **{"docs/history.json": "{}", "docs/malware.json": "{}", "docs/feeds/changes.xml": "<?xml ?><feed/>", **pages}))
        out = repo.tmp / f"out{run_id}"
        subprocess.run([sys.executable, str(GATE), "pack", str(tree), str(out), "--run-id", run_id], check=True)
        files = {str(p.relative_to(out)): p.read_text() for p in out.rglob("*") if p.is_file()}
        assert set(pages) <= set(files)
        assert repo.publish(run_id, base, files)
        served = repo.tmp / f"work{repo.n}" / "docs"     # what the workflow uploads to Pages
        assert {f"docs/cve/{p.name}" for p in (served / "cve").iterdir()} == set(pages)
        names = repo.git("ls-tree", "-r", "--name-only", "data", cwd=repo.remote).split()
        assert (served / "malware.json").exists()
        assert not [n for n in names if n.startswith(("docs/cve", "docs/malware"))]
        assert {"docs/history.json", "docs/feeds/changes.xml", "docs/index.html"} <= set(names)

    run("2", "CVE-2026-1000", "CVE-2026-1001")
    run("3", "CVE-2026-1001", "CVE-2026-1002")
    workflow = (ROOT / ".github" / "workflows" / "zero-day-pulse.yml").read_text()
    assert "path: _data/docs/" in workflow
