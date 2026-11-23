import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_mediation_prior_art import CONFIG, validate_config


class MediationPriorArtTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads(CONFIG.read_text())

    def test_frozen_manifest_and_legacy_versions(self):
        validate_config(self.config, 200*1024**3)
        self.assertEqual(sum("quant-ph/" in s["arxiv_version"] for s in self.config["sources"]), 2)

    def test_source_paths_versions_and_duplicates(self):
        for key, value in (("name", "../bad.pdf"), ("arxiv_version", "quant-ph/0210002"),
                           ("url", "https://example.org/paper.pdf"), ("maximum_bytes", True)):
            candidate = copy.deepcopy(self.config)
            candidate["sources"][0][key] = value
            with self.assertRaises(ValueError):
                validate_config(candidate, 200*1024**3)
        self.config["sources"][1] = copy.deepcopy(self.config["sources"][0])
        with self.assertRaises(ValueError):
            validate_config(self.config, 200*1024**3)

    def test_scope_and_allowance(self):
        for key, value in (("science_runs", True), ("paid_services", True),
                           ("automatic_deletion", True), ("http_concurrency", 2),
                           ("selected_papers_max", 8), ("new_stored_source_bytes_max", 15_000_001),
                           ("additional_metadata_reserve_bytes", 1_000_001),
                           ("previous_counted_acquisition_bytes", 0)):
            candidate = copy.deepcopy(self.config)
            candidate["resources"][key] = value
            with self.assertRaises(ValueError):
                validate_config(candidate, 200*1024**3)

    def test_disk_and_dependency_guards(self):
        with self.assertRaises(ValueError):
            validate_config(self.config, 100*1024**3)
        self.config["dependencies"]["config/discovery_mediation_calibration_v1.json"] = "0"*64
        with self.assertRaises(ValueError):
            validate_config(self.config, 200*1024**3)


if __name__ == "__main__":
    unittest.main()
