import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_discovery_sources import CONFIG, retained_bytes, validate_config


class DiscoverySourceAuditTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads(CONFIG.read_text())

    def test_frozen_manifest_valid(self):
        validate_config(self.config, 200 * 1024**3)

    def test_count_path_version_and_duplicates(self):
        variants = []
        config = copy.deepcopy(self.config)
        config["sources"].append(copy.deepcopy(config["sources"][0]))
        variants.append(config)
        for key, value in (("name", "../bad.pdf"), ("arxiv_version", "2608.16517"),
                           ("url", "https://arxiv.org/pdf/2608.16517"), ("maximum_bytes", -1)):
            config = copy.deepcopy(self.config)
            config["sources"][0][key] = value
            variants.append(config)
        config = copy.deepcopy(self.config)
        config["sources"][1] = copy.deepcopy(config["sources"][0])
        variants.append(config)
        for config in variants:
            with self.subTest(config=config["sources"][0]):
                with self.assertRaises(ValueError):
                    validate_config(config, 200 * 1024**3)

    def test_budget_and_reserve_guards(self):
        with self.assertRaises(ValueError):
            validate_config(self.config, 0)
        for key, value in (("new_stored_source_bytes_max", 40_000_001),
                           ("additional_metadata_reserve_bytes", 2_000_000),
                           ("previous_counted_acquisition_bytes", 1)):
            config = copy.deepcopy(self.config)
            config["resources"][key] = value
            with self.assertRaises(ValueError):
                validate_config(config, 200 * 1024**3)

    def test_dependencies_and_scope(self):
        config = copy.deepcopy(self.config)
        config["dependencies"]["scripts/geometry_bridge_benchmark.py"] = "0" * 64
        with self.assertRaises(ValueError):
            validate_config(config, 200 * 1024**3)
        for key in ("science_runs", "paid_services", "automatic_deletion"):
            config = copy.deepcopy(self.config)
            config["resources"][key] = True
            with self.assertRaises(ValueError):
                validate_config(config, 200 * 1024**3)

    def test_retained_bytes_include_receipts(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            name = self.config["sources"][0]["name"]
            (root / name).write_bytes(b"%PDF-1.4\n")
            (root / (name + ".receipt.json")).write_text("{}\n")
            self.assertEqual(retained_bytes(self.config, root), (9, 3))
            self.config["resources"]["additional_metadata_reserve_bytes"] = 2
            with self.assertRaises(ValueError):
                retained_bytes(self.config, root)

    def test_unexpected_cache_member_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "untracked.txt").write_text("keep me")
            with self.assertRaises(ValueError):
                retained_bytes(self.config, directory)


if __name__ == "__main__":
    unittest.main()
