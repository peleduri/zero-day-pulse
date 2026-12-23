import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github" / "workflows" / "zero-day-pulse.yml"


def _steps(wf):
    for job in wf["jobs"].values():
        yield from job.get("steps", [])


class WorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.wf = yaml.safe_load(WORKFLOW.read_text())
        cls.steps = {s.get("id") or s["name"]: s for s in _steps(cls.wf)}

    def test_concurrency_group(self):
        self.assertEqual(self.wf["concurrency"],
                         {"group": "zero-day-pulse", "cancel-in-progress": False})

    def test_no_secrets_used(self):
        self.assertNotIn("secrets.", WORKFLOW.read_text())

    def test_every_action_pinned_to_sha(self):
        uses = [s["uses"] for s in _steps(self.wf) if "uses" in s]
        self.assertTrue(uses)
        for u in uses:
            self.assertRegex(u, r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}$", u)

    def test_every_job_has_a_timeout(self):
        for name, job in self.wf["jobs"].items():
            self.assertLessEqual(job["timeout-minutes"], 15, name)
        self.assertEqual(self.wf["jobs"]["collect"]["timeout-minutes"], 15)

    def test_least_privilege_per_job(self):
        self.assertEqual(self.wf["permissions"], {})
        self.assertEqual({n: j["permissions"] for n, j in self.wf["jobs"].items()}, {
            "guard": {"contents": "read"},
            "test": {"contents": "read"},
            "collect": {"contents": "read"},
            "publish": {"contents": "write", "actions": "read"},
            "tracker": {"issues": "write", "actions": "read"},
            "deploy-pages": {"pages": "write", "id-token": "write"},
        })

    def test_checkouts_store_no_credentials(self):
        checkouts = [s for s in _steps(self.wf) if s.get("uses", "").startswith("actions/checkout@")]
        self.assertTrue(checkouts)
        for s in checkouts:
            self.assertIs(s["with"]["persist-credentials"], False)

    def test_writing_jobs_run_no_third_party_code(self):
        for name in ("publish", "tracker", "deploy-pages"):
            text = yaml.safe_dump(self.wf["jobs"][name])
            for bad in ("pip", "setup-python", "main.py", "pytest"):
                self.assertNotIn(bad, text, name)

    def test_expressions_never_reach_a_shell(self):
        for s in _steps(self.wf):
            self.assertNotIn("${{", s.get("run", ""), s["name"])

    def test_publish_validates_before_it_writes(self):
        runs = [s.get("run", "") for s in self.wf["jobs"]["publish"]["steps"]]
        order = [next(i for i, r in enumerate(runs) if text in r) for text in
                 ("sha256sum --check --strict", "data_branch.sh prepare",
                  "python3 -I scripts/validate_artifact.py apply", "data_branch.sh push")]
        self.assertEqual(order, sorted(set(order)))

    def test_no_job_pushes_to_main(self):
        text = WORKFLOW.read_text()
        self.assertNotIn("git push", text)
        self.assertNotIn("blob/main", text)
        script = (ROOT / "scripts" / "data_branch.sh").read_text()
        pushes = [l.strip() for l in script.splitlines() if re.search(r"\bpush -|\bpush origin", l)]
        self.assertEqual(pushes, ['git -C "$1" push -q origin "HEAD:refs/heads/$BRANCH"'])
        self.assertIn("BRANCH=${DATA_BRANCH:-data}", script)
        self.assertNotIn("DATA_BRANCH", text)

    def test_only_the_default_branch_publishes(self):
        cond = self.wf["jobs"]["publish"]["if"]
        self.assertIn("github.event_name == 'schedule'", cond)
        self.assertIn("github.ref_name == github.event.repository.default_branch", cond)

    def test_the_job_that_reads_feeds_only_ever_gets_a_read_only_token(self):
        collect = self.wf["jobs"]["collect"]
        self.assertEqual(collect["permissions"], {"contents": "read"})
        holders = [s["name"] for s in collect["steps"] if "github.token" in str(s)]
        self.assertEqual(holders, ["Restore state from the data branch", "Run Zero Day Pulse"])

    def test_state_is_restored_before_collecting(self):
        names = [s["name"] for s in self.wf["jobs"]["collect"]["steps"]]
        self.assertLess(names.index("Restore state from the data branch"), names.index("Run Zero Day Pulse"))
        self.assertEqual(self.wf["jobs"]["collect"]["outputs"]["base"], "${{ steps.restore.outputs.base }}")

    def test_tracker_gated_on_publish(self):
        job = self.wf["jobs"]["tracker"]
        self.assertEqual(job["needs"], "publish")
        self.assertEqual(job["if"], "${{ !cancelled() && needs.publish.outputs.published == 'true' }}")
        # `published` needs every step up to the tracker upload, so it implies the push worked
        publish = self.wf["jobs"]["publish"]
        self.assertEqual(publish["outputs"]["published"], "${{ steps.reports.outcome == 'success' }}")
        ids = [s.get("id") for s in publish["steps"]]
        self.assertLess(ids.index("commit"), ids.index("reports"))
        self.assertFalse([s for s in publish["steps"] if "if" in s or "continue-on-error" in s])
        tracker = self.steps["Update tracking issue"]
        self.assertEqual(tracker["env"]["RUN_ID"], "${{ github.run_id }}")
        script = tracker["with"]["script"]
        self.assertIn("process.env.RUN_ID", script)
        self.assertNotIn("${{", script)  # nothing interpolated into JS source
        self.assertIn("issues.update", script)
        self.assertIn("🚨 Zero Day Pulse — Active Vulnerability Tracker", script)

    def test_schedule_and_guard(self):
        on = self.wf[True]  # YAML 1.1 reads the key `on` as a boolean
        self.assertEqual(on["schedule"], [{"cron": "17 */3 * * *"}])
        self.assertEqual(self.wf["jobs"]["test"]["needs"], "guard")
        self.assertEqual(self.wf["jobs"]["test"]["if"], "${{ needs.guard.outputs.run == 'true' }}")

    def _bash(self, step, env, **stubs):
        """Run a step's script with python stubbed out: (exit code, output, $GITHUB_OUTPUT)."""
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp, "out")
            out.touch()
            funcs = "".join(f"{name}() {{ {body}; }}\n" for name, body in stubs.items())
            r = subprocess.run(["bash", "-eo", "pipefail", "-c", funcs + self.steps[step]["run"]], cwd=tmp,
                               env={"PATH": os.environ["PATH"], "GITHUB_OUTPUT": str(out), **env},
                               capture_output=True, text=True)
            return r.returncode, r.stdout, out.read_text()

    def test_guard_step_only_checks_scheduled_runs(self):
        stub = {"python3": 'echo run=false'}
        self.assertEqual(self._bash("guard", {"EVENT": "workflow_dispatch"}, **stub)[2], "run=true\n")
        # The branch script does not exist in the temp dir, like a failed restore
        code, _, out = self._bash("guard", {"EVENT": "schedule"}, **stub)
        self.assertEqual((code, out), (0, "run=false\n"))

    def test_lookback_passed_only_when_set(self):
        self.assertEqual(self.wf[True]["workflow_dispatch"]["inputs"]["lookback_hours"]["default"], "")
        stub = {"python": 'echo "$*"'}
        run = lambda v: self._bash("pulse", {"LOOKBACK_HOURS": v}, **stub)[:2]
        self.assertEqual(run(""), (0, "main.py --output-dir reports\n"))
        self.assertEqual(run("48"), (0, "main.py --output-dir reports --lookback-hours 48\n"))
        for bad in ("-1", "0", "1.5", "24 --state-file x", "$(id)", "1\n2", "99999", "x"):
            self.assertEqual(run(bad), (1, ""), bad)

    def test_tests_run_before_pipeline(self):
        self.assertEqual(self.wf["jobs"]["collect"]["needs"], "test")
        self.assertEqual(self.steps["Run tests"]["run"].strip(), "python -m pytest tests/")

    def test_lock_files_pinned_and_hashed(self):
        for name in ("requirements", "requirements-dev", "requirements-zizmor"):
            text = (ROOT / f"{name}.txt").read_text().replace("\\\n", " ")
            reqs = [l.split() for l in text.splitlines() if l.strip() and not l.strip().startswith("#")]
            self.assertTrue(reqs)
            locked = set()
            for spec, *hashes in reqs:
                self.assertRegex(spec, r"^[a-z0-9_.-]+==[\w.]+$")
                self.assertTrue(hashes, f"{spec} has no hash")
                for h in hashes:
                    self.assertRegex(h, r"^--hash=sha256:[0-9a-f]{64}$")
                locked.add(spec)
            # The lock must be rebuilt whenever the .in file changes
            direct = [l.strip() for l in (ROOT / f"{name}.in").read_text().splitlines()
                      if l.strip() and l[0] not in "#-"]
            self.assertTrue(direct)
            self.assertLessEqual(set(direct), locked)

    def test_requests_is_a_fixed_release(self):
        ver = re.search(r"^requests==(\d+)\.(\d+)\.(\d+)", (ROOT / "requirements.txt").read_text(), re.M)
        self.assertGreaterEqual(tuple(map(int, ver.groups())), (2, 33, 0))

    def test_installs_only_hashed_wheels_and_no_cache(self):
        for s in _steps(self.wf):
            for line in s.get("run", "").splitlines():
                if "pip install" in line:
                    self.assertIn("--require-hashes --only-binary :all:", line)
            self.assertNotIn("cache", s.get("with", {}))

    def test_state_not_gitignored(self):
        ignore = (ROOT / ".gitignore").read_text().splitlines()
        rules = [l.strip() for l in ignore if l.strip() and not l.startswith("#")]
        self.assertFalse(any(re.match(r"^/?state/?$", r) or r in ("state/last_run.json", "reports/changes.json")
                             for r in rules))


class CiWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = (WORKFLOW.parent / "ci.yml").read_text()
        cls.wf = yaml.safe_load(cls.text)

    def test_triggers(self):
        on = self.wf[True]  # YAML 1.1 reads the key `on` as a boolean
        self.assertEqual(set(on), {"pull_request", "push"})
        self.assertEqual(on["push"], {"branches": ["main"]})

    def test_read_only_and_no_secrets(self):
        self.assertNotIn("secrets.", self.text)
        self.assertNotIn("github.token", self.text)
        self.assertEqual(self.wf["permissions"], {})
        for job in self.wf["jobs"].values():
            self.assertEqual(job["permissions"], {"contents": "read"})
            self.assertIn("timeout-minutes", job)

    def test_steps_pinned_hashed_and_without_stored_credentials(self):
        for s in _steps(self.wf):
            if "uses" in s:
                self.assertRegex(s["uses"], r"@[0-9a-f]{40}$")
            if s.get("uses", "").startswith("actions/checkout@"):
                self.assertIs(s["with"]["persist-credentials"], False)
            if "pip install" in s.get("run", ""):
                self.assertIn("--require-hashes --only-binary :all:", s["run"])

    def test_required_check_names(self):
        self.assertEqual({j["name"] for j in self.wf["jobs"].values()}, {"tests", "zizmor"})

    def test_dependabot_cooldown_and_groups(self):
        cfg = yaml.safe_load((WORKFLOW.parent.parent / "dependabot.yml").read_text())
        self.assertEqual({u["package-ecosystem"] for u in cfg["updates"]}, {"pip", "github-actions"})
        for u in cfg["updates"]:
            self.assertEqual(u["schedule"]["interval"], "monthly")
            self.assertEqual(u["cooldown"]["default-days"], 7)
            self.assertTrue(u["groups"])


if __name__ == "__main__":
    unittest.main()
