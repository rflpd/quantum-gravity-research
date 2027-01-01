"""Integration checks for the pinned, local Lean proof reviewer."""
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "docs/skills/lean-proof-review/scripts/replay.py"
PIN = ROOT / "formal/lean-toolchain"
VERSION = PIN.read_text().strip().split(":v")[1]
LOCAL = ROOT / f".local/einstein/tools/lean-{VERSION}-linux/bin/lean"


@unittest.skipUnless(LOCAL.is_file() or shutil.which("lean"), "requires Lean 4")
class LeanReplay(unittest.TestCase):
    def invoke(self, file, *names):
        return subprocess.run([sys.executable, HELPER, file, *names], cwd=ROOT,
                              text=True, capture_output=True, timeout=200)

    def sample(self, body, name="claim", pin=None):
        with TemporaryDirectory() as temp:
            src = Path(temp)/"Sample.lean"
            src.write_text("import Std\n" + body)
            (src.parent/"lean-toolchain").write_text(pin or PIN.read_text())
            return self.invoke(src, name)

    def test_elementary_proof(self):
        r = self.sample("theorem claim : 1 + 2 = 3 := rfl")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_unproved_dependency(self):
        r = self.sample("axiom guess : False\ntheorem claim : False := guess")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("guess", r.stderr)

    def test_unfinished(self):
        self.assertNotEqual(self.sample("theorem claim : False := by sorry").returncode, 0)

    def test_wrong_target(self):
        self.assertNotEqual(self.sample("theorem other : True := trivial").returncode, 0)

    def test_mismatched_compiler(self):
        r = self.sample("theorem claim : True := trivial",pin="leanprover/lean4:v0.0.0")
        self.assertNotEqual(r.returncode, 0)

    def test_torus_pair(self):
        r = self.invoke("formal/TorusPair.lean", "Einstein.TorusPair.excluded",
                        "Einstein.TorusPair.present", "Einstein.TorusPair.unpaired")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
