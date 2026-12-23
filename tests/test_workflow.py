import re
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

    def test_tracker_gated_on_step_outcomes(self):
        tracker = self.steps["Update tracking issue"]
        cond = tracker["if"]
        self.assertNotIn("always()", cond)
        self.assertIn("steps.pulse.outcome == 'success'", cond)
        self.assertIn("steps.commit.outcome == 'success'", cond)
        self.assertEqual(tracker["env"]["RUN_ID"], "${{ github.run_id }}")
        script = tracker["with"]["script"]
        self.assertIn("process.env.RUN_ID", script)
        self.assertNotIn("${{", script)  # nothing interpolated into JS source
        self.assertIn("issues.update", script)
        self.assertIn("🚨 Zero Day Pulse — Active Vulnerability Tracker", script)

    def test_commit_stages_state_and_changes(self):
        run = self.steps["commit"]["run"]
        add = next(l for l in run.splitlines() if l.strip().startswith("git add"))
        self.assertIn("state/", add.split())
        self.assertIn("reports/changes.json", add.split())

    def test_tests_run_before_pipeline(self):
        names = [s.get("id") or s["name"] for s in _steps(self.wf)]
        self.assertIn("Run tests", names)
        self.assertLess(names.index("Run tests"), names.index("pulse"))
        self.assertEqual(self.steps["Run tests"]["run"].strip(), "python -m pytest tests/")
        install = self.steps["Install dependencies"]["run"]
        self.assertIn("-r requirements-dev.txt", install)
        self.assertLess(names.index("Install dependencies"), names.index("Run tests"))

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
