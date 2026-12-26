import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import evidence as e

BASE = "1"*40
LINK = "https://github.com/example/evidence/blob/"+"b"*40+"/note.md"


def line(outcome="supports", base=BASE, case="edge", method="interval", link=LINK):
    return e.report(base, case, method, outcome, link)


def comment(i, body):
    return {"id": i, "body": body}


class Evidence(unittest.TestCase):
    def test_minority_report(self):
        support = line()
        other = line("counterexample", method="algebra", link=LINK+"x")
        records = [comment(i, support) for i in range(1, 10001)]
        records += [comment(10001, other), comment(10002, line(case="another"))]
        data = e.triage(4, records)
        group, second = data["groups"]
        self.assertEqual(group["priority"], "disagreement")
        self.assertEqual(second["priority"], "sample")
        self.assertEqual(len(group["evidence"]), 2)
        self.assertEqual(group["evidence"][0]["comments"], [10001])
        self.assertEqual(len(group["evidence"][1]["comments"]), 10000)
        with contextlib.redirect_stdout(io.StringIO()) as out:
            e.display(data)
        self.assertIn("#issuecomment-10001", out.getvalue())
        self.assertLess(len(out.getvalue().splitlines()), 10)

    def test_versions_cases_and_repeat_pages(self):
        a = comment(1, line()+"\n"+line("inconclusive", case="cold"))
        b = comment(2, line("counterexample", base="a"*40))
        c = comment(3, line("failed-replay", case="hot"))
        data = e.triage(8, [a, a, b, c])
        self.assertEqual([g["priority"] for g in data["groups"]],
                         ["counterexample", "failed-replay", "unresolved", "sample"])
        self.assertEqual(data, e.triage(8, [c, b, a]))

    def test_input_is_data(self):
        rows = [comment(5, "> "+line()), comment(6, "Discussion\n"+line()),
                comment(7, "einstein-v1 bad"), comment(8, line().replace(BASE, "main")),
                comment(9, line().replace("github.com", "github.com.invalid"))]
        self.assertEqual(e.triage(2, rows)["manual_check"], [7, 8, 9])
        self.assertEqual(e.triage(2, rows)["groups"], [])
        with self.assertRaises(ValueError):
            line(link="https://github.com/user/repo/blob/main/file.md")

    def test_saved_and_paginated(self):
        pages = [[comment(i, line()) for i in range(1, 101)], [comment(101, line("failed-replay"))]]
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"example.json"
            path.write_text(json.dumps(pages))
            offline = e.triage(6, e.saved(path))
        with patch.object(e, "urlopen", side_effect=[io.StringIO(json.dumps(x)) for x in pages]) as fetch:
            self.assertEqual(offline, e.triage(6, e.comments(6)))
            self.assertEqual(fetch.call_count, 2)
        self.assertEqual(offline["groups"][0]["priority"], "disagreement")
