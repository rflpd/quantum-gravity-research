import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_dirac_batch1 import CONFIG, CONTRACT_HASH, MANIFEST_HASH, validate_inputs


class DiracBatch1Tests(unittest.TestCase):
    def test_frozen_scope_and_publication_version(self):
        config = validate_inputs(CONFIG.read_bytes(), 200 * 1024**3)
        self.assertEqual(len(config["sources"]), 3)
        self.assertIs(config["resources"]["science_runs"], False)
        self.assertEqual(config["resources"]["http_concurrency"], 1)
        self.assertEqual(config["resources"]["selected_papers_max"], 4)
        self.assertEqual(sum(s["maximum_bytes"] for s in config["sources"]), 16_000_000)
        self.assertEqual(config["resources"]["source_bytes_including_receipts_max"], 20_000_000)
        self.assertIsNone(config["sources"][0]["arxiv_version"])
        self.assertEqual(config["sources"][0]["doi"], "10.1007/JHEP12(2025)017")

    def test_manifest_mutations_are_rejected(self):
        config = json.loads(CONFIG.read_bytes())
        config["sources"][0]["url"] = "https://example.org/unapproved.pdf"
        with self.assertRaisesRegex(ValueError, "Frozen manifest"):
            validate_inputs(json.dumps(config).encode(), 200 * 1024**3)

    def test_disk_reserve(self):
        with self.assertRaises(ValueError):
            validate_inputs(CONFIG.read_bytes(), 100 * 1024**3)

    def test_dependency_and_contract_changes_rejected(self):
        with patch("audit_dirac_batch1.digest", side_effect=[MANIFEST_HASH, "0" * 64]):
            with self.assertRaisesRegex(ValueError, "execution contract"):
                validate_inputs(CONFIG.read_bytes(), 200 * 1024**3)
        with patch("audit_dirac_batch1.digest", side_effect=[MANIFEST_HASH, CONTRACT_HASH, "0" * 64]):
            with self.assertRaisesRegex(ValueError, "Frozen dependency"):
                validate_inputs(CONFIG.read_bytes(), 200 * 1024**3)


if __name__ == "__main__":
    unittest.main()
