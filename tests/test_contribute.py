import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import contribute as c


class Contribution(unittest.TestCase):
    def test_export(self):
        data = json.loads(subprocess.check_output(
            [sys.executable, c.__file__, "list", "--json"], cwd=c.ROOT))
        self.assertEqual(data, c.cards())
        for name, brief in data.items():
            self.assertIn(f"challenges/{name}.md", (c.ROOT/"docs/JOIN.md").read_text())
            self.assertTrue(brief.startswith("# "))

    def test_independent_notes(self):
        with tempfile.TemporaryDirectory() as folder:
            args = (Path(folder), "limits", "al", "continuity", "1234")
            path = c.start(*args)
            template = path.read_text()
            self.assertEqual(c.missing(template), list(c.FIELDS))
            self.assertIn("1234", template)
            self.assertFalse(c.missing(template.replace("TODO", "Consider the proof.")))
            self.assertTrue(c.missing(template.replace("TODO", "<!-- hidden -->")))
            with self.assertRaises(FileExistsError):
                c.start(*args)
            self.assertEqual(path.read_text(), template)

    def test_path(self):
        for bad in ("../escape", "user/other", "", "..", "a b"):
            with self.assertRaises(ValueError):
                c.slug(bad)
