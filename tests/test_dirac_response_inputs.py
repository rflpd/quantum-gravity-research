import io
import json
from pathlib import Path
import stat
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_dirac_response_inputs import (
    CONFIG, CONTRACT_HASH, MANIFEST_HASH, acquire, inventory_zip, lexical_inventory,
    matching_checks, retained_bytes, validate_inputs,
)


class DiracResponseInputTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads(CONFIG.read_bytes())
        self.limits = self.config["resources"]

    def archive(self, name="equations.wl", payload=b"a = 1;", mode=None):
        out = io.BytesIO()
        with zipfile.ZipFile(out, "w") as archive:
            info = zipfile.ZipInfo(name)
            if mode is not None:
                info.create_system = 3
                info.external_attr = mode << 16
            archive.writestr(info, payload)
        return out.getvalue()

    def test_scope_and_reserve(self):
        config = validate_inputs(CONFIG.read_bytes(), 200 * 1024**3)
        self.assertEqual(len(config["sources"]), 2)
        self.assertIs(config["resources"]["author_code_execution"], False)
        self.assertEqual(config["resources"]["source_bytes_including_receipts_max"], 7_000_000)
        with self.assertRaises(ValueError):
            validate_inputs(CONFIG.read_bytes(), 100 * 1024**3)

    def test_frozen_inputs(self):
        with self.assertRaisesRegex(ValueError, "Frozen manifest"):
            validate_inputs(CONFIG.read_bytes() + b" ", 200 * 1024**3)
        with patch("audit_dirac_response_inputs.digest", side_effect=[MANIFEST_HASH, "0" * 64]):
            with self.assertRaisesRegex(ValueError, "execution contract"):
                validate_inputs(CONFIG.read_bytes(), 200 * 1024**3)
        with patch("audit_dirac_response_inputs.digest", side_effect=[MANIFEST_HASH, CONTRACT_HASH, "0" * 64]):
            with self.assertRaisesRegex(ValueError, "Frozen dependency"):
                validate_inputs(CONFIG.read_bytes(), 200 * 1024**3)

    def test_inventory_without_execution(self):
        members = inventory_zip(self.archive(payload=b'Run["unapproved"];'), self.limits)
        self.assertEqual(members[0]["name"], "equations.wl")
        self.assertEqual(members[0]["bytes"], 18)
        self.assertEqual(len(members[0]["sha256"]), 64)

    def test_unsafe_paths_and_symlinks(self):
        for name in ("../escape", "/absolute", "a\\b", "C:drive"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                inventory_zip(self.archive(name), self.limits)
        with self.assertRaisesRegex(ValueError, "symlink"):
            inventory_zip(self.archive(mode=stat.S_IFLNK | 0o777), self.limits)

    def test_member_and_total_limits(self):
        for key in ("archive_members_max", "archive_uncompressed_bytes_max", "archive_member_bytes_max"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                inventory_zip(self.archive(), {**self.limits, key: 0})

    def test_crc_and_duplicate_normalized_paths(self):
        archive = self.archive(payload=b"unique-payload")
        with self.assertRaises(zipfile.BadZipFile):
            inventory_zip(archive.replace(b"unique-payload", b"unique-payloae", 1), self.limits)
        out = io.BytesIO()
        with zipfile.ZipFile(out, "w") as archive:
            archive.writestr("a/b", b"1")
            archive.writestr("a/./b", b"2")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            inventory_zip(out.getvalue(), self.limits)

    def test_offline_missing_and_receipt_tampering(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch("audit_dirac_response_inputs.urlopen", side_effect=AssertionError("No network")):
                with self.assertRaises(FileNotFoundError):
                    acquire(self.config, raw=directory)
                item = self.config["sources"][0]
                path = Path(directory) / item["name"]
                path.write_bytes(b"%PDF-1.4\n")
                path.with_suffix(".pdf.receipt.json").write_text(json.dumps({
                    "url": item["url"], "version": item["version"], "bytes": 9, "sha256": "0" * 64}))
                with self.assertRaisesRegex(ValueError, "receipt mismatch"):
                    acquire(self.config, raw=directory)

    def test_unexpected_cache_members_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "untracked.txt"
            path.write_text("keep")
            with self.assertRaises(ValueError):
                retained_bytes(self.config, directory)
            self.assertEqual(path.read_text(), "keep")

    def test_lexical_inventory_is_case_sensitive_and_handles_named_symbols(self):
        result = lexical_inventory(b"(* Q is not q *)\na\\[Omega]2plus[y_] = I*Sqrt[1-Q^2]*\\[Omega]0\n")
        self.assertEqual(result["definitions"], [{"name": r"a\[Omega]2plus", "line": 2}])
        self.assertEqual(result["exact_case_token_counts"]["q"], 0)
        self.assertIn(r"\[Omega]0", result["rhs_symbols_lexical"])
        self.assertNotIn("is", result["rhs_symbols_lexical"])

    def test_matching_bookkeeping(self):
        result = matching_checks()
        self.assertTrue(result["all_pass"])
        self.assertEqual(result["models"]["dirac"]["d0A_d0B_d6A_d9A_d9B"],
                         ["-24", "16", "2", "-22", "28"])
        self.assertEqual(result["models"]["scalar"]["c4_c5_c6_c7_c8"][2], "-1/2880")


if __name__ == "__main__":
    unittest.main()
