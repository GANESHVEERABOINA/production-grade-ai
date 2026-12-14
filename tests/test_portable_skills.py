import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("portable", ROOT / "tools/export_portable_skills.py")
portable = importlib.util.module_from_spec(spec)
spec.loader.exec_module(portable)


class PortableSkills(unittest.TestCase):
    def test_export(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "skills"
            names = portable.export(ROOT, output)
            self.assertEqual(13, len(names))
            for name in names:
                text = (output / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(text.startswith(f"---\nname: {name}\n"))
                self.assertIn("## Standalone guidance", text)
                self.assertNotIn(".production-grade-ai/", text)
            with self.assertRaises(ValueError):
                portable.export(ROOT, output)

    def test_unexpected_structure(self):
        with self.assertRaises(ValueError):
            portable.render("code-review", "invalid")
