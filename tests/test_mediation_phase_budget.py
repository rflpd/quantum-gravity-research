import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_mediation_phase_budget import CONFIG, CONTRACT_HASH, validate_inputs


class MediationPhaseBudgetTests(unittest.TestCase):
    def test_frozen_scope(self):
        config = validate_inputs(CONFIG.read_bytes(), 200 * 1024**3)
        self.assertEqual(len(config["sources"]), 5)
        self.assertIs(config["resources"]["science_runs"], False)
        self.assertEqual(config["resources"]["http_concurrency"], 1)
        self.assertEqual(sum(s["maximum_bytes"] for s in config["sources"]), 12_000_000)

    def test_manifest_mutations_are_rejected(self):
        config = json.loads(CONFIG.read_bytes())
        config["sources"][0]["url"] = "https://example.org/unapproved.pdf"
        with self.assertRaisesRegex(ValueError, "Frozen manifest"):
            validate_inputs(json.dumps(config).encode(), 200 * 1024**3)

    def test_disk_reserve(self):
        with self.assertRaises(ValueError):
            validate_inputs(CONFIG.read_bytes(), 100 * 1024**3)

    def test_dependency_and_contract_changes_rejected(self):
        from audit_mediation_phase_budget import MANIFEST_HASH
        with patch("audit_mediation_phase_budget.digest", side_effect=[MANIFEST_HASH, "0" * 64]):
            with self.assertRaisesRegex(ValueError, "execution contract"):
                validate_inputs(CONFIG.read_bytes(), 200 * 1024**3)
        with patch("audit_mediation_phase_budget.digest", side_effect=[MANIFEST_HASH, CONTRACT_HASH, "0" * 64]):
            with self.assertRaisesRegex(ValueError, "Frozen dependency"):
                validate_inputs(CONFIG.read_bytes(), 200 * 1024**3)


if __name__ == "__main__":
    unittest.main()
