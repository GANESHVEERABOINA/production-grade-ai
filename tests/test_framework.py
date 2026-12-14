import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import pga
import project


class Workspace(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name).resolve()

    def cli(self, *args, code=0, script=None):
        target = script or ROOT / "scripts/pga.py"
        proc = subprocess.run([sys.executable, str(target), *map(str, args)],
                              text=True, capture_output=True, timeout=15)
        self.assertEqual(code, proc.returncode, proc.stderr or proc.stdout)
        return json.loads(proc.stdout) if proc.stdout else proc.stderr


class Installation(Workspace):
    def test_dry_run_and_repeat(self):
        files = project.install(self.path)
        self.assertIn("AGENTS.md", files)
        self.assertFalse(list(self.path.iterdir()))
        self.assertEqual(files, project.install(self.path, True))
        self.assertEqual([], project.install(self.path, True))
        self.assertEqual(13, len(list(self.path.glob(".agents/skills/*/SKILL.md"))))
        self.assertFalse((self.path / ".github").exists())
        self.assertEqual([], self.cli("inspect", self.path,
                                     script=self.path / project.HOME / "scripts/pga.py"))

    def test_preserve_user_files_and_instructions(self):
        guide = self.path / "AGENTS.md"
        guide.write_bytes(b"Keep our rules.\r\n")
        app = self.path / "app.py"
        app.write_bytes(b"print('test')\n")
        self.cli("init", self.path, "--apply")
        self.assertTrue(guide.read_bytes().startswith(b"Keep our rules.\r\n"))
        self.assertEqual(app.read_bytes(), b"print('test')\n")
        self.assertEqual([], self.cli("init", self.path)["changes"])

    def test_collision_is_preflighted(self):
        file = self.path / ".agents/skills/security-engineering/SKILL.md"
        file.parent.mkdir(parents=True)
        file.write_text("existing")
        with self.assertRaises(ValueError):
            project.install(self.path, True)
        self.assertFalse((self.path / project.HOME).exists())
        self.assertEqual("existing", file.read_text())

    def test_modified_installed_file_stops_update(self):
        project.install(self.path, True)
        file = self.path / project.HOME / "DESIGN.md"
        file.write_text("private edits")
        with self.assertRaises(ValueError):
            project.install(self.path, True)
        self.assertEqual("private edits", file.read_text())

    def test_reject_symlink(self):
        outside = self.path / "outside"
        outside.mkdir()
        (self.path / ".agents").symlink_to(outside, target_is_directory=True)
        with self.assertRaises(ValueError):
            project.install(self.path, True)
        self.assertFalse(list(outside.iterdir()))

    def test_changed_instruction_block(self):
        (self.path / "AGENTS.md").write_text("<!-- production-grade-ai:begin -->")
        self.cli("init", self.path, "--apply", code=2)
        self.assertFalse((self.path / project.HOME).exists())

    def test_monorepo_inventory_never_runs_scripts(self):
        for folder in ("web", "api", "node_modules/pkg"):
            (self.path / folder).mkdir(parents=True)
        (self.path / "web/package.json").write_text(json.dumps({
            "scripts": {"test": "SHOULD_NEVER_APPEAR_OR_RUN"}, "dependencies": {"vue": "*"}}))
        (self.path / "web/pnpm-lock.yaml").touch()
        (self.path / "api/pyproject.toml").touch()
        (self.path / "node_modules/pkg/go.mod").touch()
        result = self.cli("inspect", self.path)
        self.assertEqual([x["directory"] for x in result], ["api", "web"])
        self.assertIn("vue", result[1]["stack"])
        self.assertEqual(["test"], result[1]["script_names"])
        self.assertNotIn("SHOULD_NEVER", str(result))

    def test_unknown_manifest_requires_review(self):
        (self.path / "package.json").write_text("{")
        self.assertIn("manifest needs manual review", project.inventory(self.path)[0]["stack"])


class Gates(Workspace):
    def setUp(self):
        super().setUp()
        self.rev = "sample-revision"
        self.result = self.path / "report.json"
        self.data = pga.initial(self.rev)
        self.log = self.path / "synthetic.txt"
        self.log.write_text("Synthetic proof for testing the checker only")
        self.item = self.cli("evidence", self.log, "--revision", self.rev)
        self.item.update(status="PASS", note="synthetic fixture for structural tests")

    def evaluate(self):
        return pga.evaluate(self.data, self.path, self.rev)

    def test_missing_evidence_blocks(self):
        self.data["results"]["lint"] = {"status": "PASS", "note": "claimed"}
        self.result.write_text(json.dumps(self.data))
        report = self.cli("check", self.result, "--revision", self.rev, code=1)
        self.assertEqual(set(report.values()), {"NOT VERIFIED"})

    def test_complete_synthetic_report(self):
        self.data["scope"] = dict.fromkeys(pga.SCOPE, True)
        self.data["results"] = {key: self.item for key in self.data["results"]}
        self.result.write_text(json.dumps(self.data))
        self.assertEqual({"PASS"}, set(self.cli("check", self.result, "--revision", self.rev).values()))

    def test_changed_file_and_stale_revision(self):
        self.data["results"]["tests"] = self.item
        self.assertEqual("PASS", self.evaluate()["tests"])
        self.item["revision"] = "other"
        self.assertEqual("NOT VERIFIED", self.evaluate()["tests"])
        self.item["revision"] = self.rev
        self.log.write_text("changed")
        self.assertEqual("NOT VERIFIED", self.evaluate()["tests"])
        with self.assertRaises(ValueError):
            pga.evaluate(self.data, self.path, "new-commit")

    def test_traversal_is_rejected(self):
        self.data["results"]["tests"] = dict(self.item, file="../outside")
        with self.assertRaises(ValueError):
            self.evaluate()

    def test_exclusions_and_failures(self):
        self.data["scope"]["web"] = False
        for key in ["responsive", "navigation", "tests"]:
            self.data["results"][key] = {"status": "NOT APPLICABLE", "note": "CLI only"}
        self.data["results"]["navigation"]["note"] = ""
        self.data["results"]["browser"]["status"] = "FAIL"
        report = self.evaluate()
        self.assertEqual("NOT APPLICABLE", report["responsive"])
        self.assertEqual("NOT VERIFIED", report["navigation"])
        self.assertEqual("NOT VERIFIED", report["tests"])
        self.assertEqual("FAIL", report["browser"])

    def test_duplicate_and_unknown_keys(self):
        self.result.write_text('{"scope": {}, "scope": {}}')
        self.cli("check", self.result, "--revision", self.rev, code=2)
        self.data["results"]["unexpected"] = self.item
        with self.assertRaises(ValueError):
            self.evaluate()

    def test_measurement_boundaries(self):
        values = {"cls_p75": .1, "lcp_p75_ms": 2501}
        report = pga.measure(values)
        self.assertEqual("PASS", report["cls_p75"])
        self.assertEqual("FAIL", report["lcp_p75_ms"])
        self.assertEqual("NOT VERIFIED", report["inp_p75_ms"])
        for invalid in (-1, True, "1", float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                pga.measure({"cls_p75": invalid})

    def test_scanner_redacts_and_blocks(self):
        subprocess.run(["git", "init", "-q", str(self.path)], check=True)
        sample = "gh" + "p_" + "z" * 30
        (self.path / "example.txt").write_text(sample)
        subprocess.run(["git", "-C", str(self.path), "add", "example.txt"], check=True)
        result = self.cli("scan", self.path, code=1)
        self.assertNotIn(sample, str(result))
        self.assertEqual(["example.txt"], result["findings"])


class Distribution(unittest.TestCase):
    def test_skills_and_gate_catalog(self):
        master = (ROOT / "AGENTS.md").read_text()
        skills = list(ROOT.glob(".agents/skills/*/SKILL.md"))
        self.assertEqual(13, len(skills))
        for path in skills:
            content = path.read_text()
            self.assertIn(path.parent.name, master)
            self.assertTrue(content.startswith("---\nname: " + path.parent.name + "\ndescription: "))
            for title in ("Activation", "Implementation standards", "Verification", "Acceptance criteria"):
                self.assertIn("## " + title, content)
        self.assertEqual(23, len({g["id"] for g in pga.GATES}))

    def test_links(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for href in re.findall(r"\]\(([^)#\s]+)", path.read_text()):
                if "://" not in href:
                    self.assertTrue((path.parent / href).exists(), f"{path}: {href}")

    def test_token_contrast(self):
        css = (ROOT / "design-system/tokens.css").read_text()

        def luminance(value):
            rgb = [int(value[i:i+2], 16) / 255 for i in (0, 2, 4)]
            channels = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb]
            return sum(a * b for a, b in zip(channels, (.2126, .7152, .0722)))

        themes = css.split(':root[data-theme="dark"]')
        self.assertEqual(len(themes), 2)
        for theme in themes:
            colors = dict(re.findall(r"--([\w-]+): #([a-f0-9]{6});", theme))
            pairs = [("primary", "on-primary"), ("secondary", "on-secondary")]
            pairs.extend((bg, fg) for bg in ("background", "surface") for fg in
                         ("text", "muted", "accent", "error", "warning", "success", "info", "focus", "border"))
            for bg, fg in pairs:
                low, high = sorted([luminance(colors[bg]), luminance(colors[fg])])
                self.assertGreaterEqual((high + .05) / (low + .05),
                                        3 if fg in ("focus", "border") else 4.5, (bg, fg))


if __name__ == "__main__":
    unittest.main()
