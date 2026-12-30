"""Local integration checks. Never download a compiler or dependency during testing."""
from pathlib import Path
import os
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/skills/lean-mathlib/scripts/replay.py"
SOURCE = ROOT / "formal/PrefixRound.lean"
MATHLIB = Path(os.environ.get("EINSTEIN_MATHLIB", ROOT / ".local/einstein/tools/mathlib4-4.37.1"))


class MathlibReplay(unittest.TestCase):
    def test_missing_checkout(self):
        with TemporaryDirectory() as empty:
            run = subprocess.run([sys.executable, SCRIPT, SOURCE, "Einstein.Prefix.sharp"],
                                 env=dict(os.environ, EINSTEIN_MATHLIB=empty),
                                 capture_output=True, text=True)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("expected a trusted Mathlib checkout", run.stderr)

    @unittest.skipUnless((MATHLIB / ".lake/build/lib/lean/Mathlib/Algebra/Order/Round.olean").is_file(),
                         "prepare the pinned Mathlib cache first")
    def test_rounding_and_tie(self):
        targets = ["Einstein.Prefix." + name for name in ("staircase", "errorBound", "sharp")]
        run = subprocess.run([sys.executable, SCRIPT, SOURCE, *targets],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
