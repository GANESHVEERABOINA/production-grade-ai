import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import pga
import run_check


class CommandChecks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.project = self.base / "app"
        self.project.mkdir()
        self.output = self.base / "proof.json"
        for cmd in (["init", "-q"], ["-c", "user.name=Test", "-c", "user.email=test@example.test",
                                    "commit", "--allow-empty", "-qm", "fixture"]):
            subprocess.run(["git", *cmd], cwd=self.project, check=True)

    def execute(self, statement):
        return run_check.run(self.project, "tests", self.output, [sys.executable, "-c", statement], 10)

    def test_bound_to_kind_and_revision(self):
        row = self.execute("assert 1 + 1 == 2")
        self.assertEqual("PASS", row["status"])
        row["note"] = "Test fixture only"
        data = pga.initial(row["revision"])
        data["results"]["tests"] = data["results"]["lint"] = row
        results = pga.evaluate(data, self.base, row["revision"])
        self.assertEqual("PASS", results["tests"])
        self.assertEqual("NOT VERIFIED", results["lint"])
        self.assertNotIn("assert", self.output.read_text())

    def test_command_failure_is_recorded(self):
        row = self.execute("raise SystemExit(3)")
        self.assertEqual("FAIL", row["status"])
        self.assertEqual(3, json.loads(self.output.read_text())["exit_code"])
        with self.assertRaises(ValueError):
            self.execute("pass")

    def test_changed_checkout_is_blocked(self):
        row = self.execute("from pathlib import Path; Path('changed').touch()")
        self.assertEqual("NOT VERIFIED", row["status"])
        with self.assertRaises(ValueError):
            run_check.candidate(self.project)

    def test_artifact_stays_outside_project(self):
        self.output = self.project / "proof.json"
        with self.assertRaises(ValueError):
            self.execute("pass")
