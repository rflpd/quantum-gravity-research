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


class Queue(unittest.TestCase):
    def test_pagination_and_filter(self):
        def item(i):
            return dict(number=i, title="[Spin] Example", labels=[{"name": "needs-review"}],
                        updated_at="2026-12-26T00:00:00Z", user={"login": "alex"})
        pages = {1: [item(i) for i in range(1, 101)],
                 2: [item(100), dict(item(101), pull_request={}, user=None),
                     dict(item(102), title="[spin-off] Different")]}
        rows = list(c.queue("spin", pages.__getitem__))
        self.assertEqual(len(rows), 101)
        self.assertIsNone(rows[-1]["author"])
        self.assertEqual(rows[-1]["url"], f"https://github.com/{c.REPO}/pull/101")
        self.assertEqual(rows[0]["url"], f"https://github.com/{c.REPO}/issues/1")
        self.assertEqual(rows[0]["labels"], ["needs-review"])
        self.assertEqual(len(list(c.queue(fetch=pages.__getitem__))), 102)

    def test_empty_and_error_are_distinct(self):
        self.assertEqual(list(c.queue(fetch=lambda page: [])), [])
        with self.assertRaises(ValueError):
            list(c.queue(fetch=lambda page: {"message": "rate limit"}))

    def test_entry_points(self):
        doc = (c.ROOT/"docs/WORK_QUEUE.md").read_text()
        for p in (c.ROOT/".github/ISSUE_TEMPLATE").glob("*.md"):
            self.assertIn(f"template={p.name}", doc)
            label = p.read_text().split('labels: "')[1].split('"')[0]
            self.assertIn(f"/labels/{label}", doc)
        for filename in ("AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md", "README.md", "docs/JOIN.md"):
            self.assertIn("WORK_QUEUE.md", (c.ROOT/filename).read_text())
