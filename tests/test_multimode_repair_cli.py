"""Reject undeclared work before importing numerical libraries or creating runs."""

from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT/"scripts/sample_gw250114_multimode.py"


class RepairCommandControls(unittest.TestCase):
    def command(self, *extra):
        return subprocess.run([sys.executable,str(SCRIPT),"--model","agnostic_two",
            "--seed","2026091521","--cpus","0,1,2,3",*extra],cwd=ROOT,
            text=True,capture_output=True,timeout=5)

    def test_reject_other_model_or_start(self):
        for extra in (("--model","kerr_220_221"),("--start","8")):
            result = self.command("--repair-v1",*extra)
            self.assertEqual(result.returncode,2)
            self.assertIn("limited to the declared primary",result.stderr)

    def test_reject_undeclared_pilot_seed(self):
        result = self.command("--repair-v1","--seed","2026091522")
        self.assertEqual(result.returncode,2)
        self.assertIn("declared repair pilot seed",result.stderr)

    def test_validation_requires_completed_pilot(self):
        result = self.command("--repair-v1","--validation")
        self.assertEqual(result.returncode,2)
        self.assertIn("requires the completed pilot directory",result.stderr)

    def test_legacy_rejects_repair_pilot_argument(self):
        result = self.command("--pilot-run","missing")
        self.assertEqual(result.returncode,2)
        self.assertIn("only valid for the repair",result.stderr)


if __name__ == "__main__":
    unittest.main()
