"""Tests for the evidence hook example in docs/examples/evidence-hook/.

Run with: python -m unittest discover -s tests
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HOOK = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "docs", "examples", "evidence-hook", "scripts", "check_evidence.py",
)

ADAPTER = """# AGENTS.md

```yaml evidence-adapter
stack: {stack}
setup: true
verify: true
runtime_evidence: {runtime}
```
"""

FOLDER = ".verification/issue-1"
ALL_EVIDENCE = ["report.md", "ledger.md", "verify.log", "screenshots/postcard.png"]


class EvidenceHookTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = self._tmp.name
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "user.name", "Test")
        self.git("config", "commit.gpgsign", "false")
        self.write("README.md", "app\n")
        self.commit("start")
        self.git("switch", "-q", "-c", "issue-1")

    def tearDown(self):
        self._tmp.cleanup()

    def git(self, *args):
        subprocess.run(["git", "-C", self.repo, *args], check=True, capture_output=True)

    def write(self, path, text="x\n"):
        full = os.path.join(self.repo, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as file:
            file.write(text)

    def commit(self, message="evidence"):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)

    def evidence(self, names=ALL_EVIDENCE, commit=True):
        for name in names:
            self.write(f"{FOLDER}/{name}")
        if commit:
            self.commit()

    def run_hook(self, **event):
        event.setdefault("cwd", self.repo)
        result = subprocess.run(
            [sys.executable, HOOK], input=json.dumps(event),
            capture_output=True, text=True,
        )
        return result.returncode, result.stderr

    def test_other_branches_pass(self):
        self.git("switch", "-q", "-c", "feature/map")
        self.write(f"{FOLDER}/report.md")
        self.assertEqual(self.run_hook()[0], 0)

    def test_no_report_yet_lets_the_agent_stop_to_ask(self):
        self.assertEqual(self.run_hook(), (0, ""))

    def test_all_evidence_committed_passes(self):
        self.evidence()
        self.assertEqual(self.run_hook(), (0, ""))

    def test_missing_files_block_and_are_listed(self):
        self.evidence(["report.md"])
        code, stderr = self.run_hook()
        self.assertEqual(code, 2)
        for missing in ["ledger.md", "verify.log", "screenshots/"]:
            self.assertIn(f"{FOLDER}/{missing}", stderr)
        self.assertNotIn(f"{FOLDER}/report.md\n", stderr)

    def test_written_but_not_committed_blocks(self):
        self.evidence(commit=False)
        self.assertEqual(self.run_hook()[0], 2)

    def test_staged_but_not_committed_blocks(self):
        self.evidence(commit=False)
        self.git("add", "-A")
        self.assertEqual(self.run_hook()[0], 2)

    def test_second_stop_warns_instead_of_blocking(self):
        self.evidence(["report.md"])
        code, stderr = self.run_hook(stop_hook_active=True)
        self.assertEqual(code, 0)
        self.assertIn("ledger.md", stderr)

    def test_runtime_evidence_folder_comes_from_the_adapter(self):
        self.write("AGENTS.md", ADAPTER.format(stack="backend", runtime="http/"))
        self.evidence()
        code, stderr = self.run_hook()
        self.assertEqual(code, 2)
        self.assertIn(f"{FOLDER}/http/", stderr)

        self.evidence(["http/get-trips.txt"])
        self.assertEqual(self.run_hook(), (0, ""))

    def test_island_hopper_adapter_expects_screenshots(self):
        self.write("AGENTS.md", ADAPTER.format(stack="frontend", runtime="screenshots/"))
        self.evidence()
        self.assertEqual(self.run_hook(), (0, ""))

    def test_bad_input_is_treated_as_an_empty_event(self):
        self.evidence()
        env = {k: v for k, v in os.environ.items() if k != "CLAUDE_PROJECT_DIR"}
        result = subprocess.run(
            [sys.executable, HOOK], input="not json", capture_output=True, text=True,
            cwd=self.repo, env=env,
        )
        self.assertEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
