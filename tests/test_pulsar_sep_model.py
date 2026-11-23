import hashlib
import json
import tarfile
import unittest

from scripts import pulsar_sep_inventory as inventory

ROOT = inventory.ROOT
ARCHIVE = ROOT/'data/raw/pulsar-sep-model-v1/nutimo.tar.bz2'


class PulsarModelTest(unittest.TestCase):
    def test_frozen_source(self):
        saved = json.loads((ROOT/'data/derived/pulsar-sep-model-v1/inventory.json').read_text())
        blob = ARCHIVE.read_bytes()
        self.assertEqual(len(blob), saved['retained_source_bytes'])
        self.assertEqual(hashlib.sha256(blob).hexdigest(), saved['sha256'])
        algorithm, expected = saved['source']['checksum'].split(':')
        self.assertEqual(hashlib.new(algorithm, blob).hexdigest(), expected)
        self.assertEqual(inventory.members(blob), saved['members'])
        for path, sha in saved['hashes'].items():
            self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(), sha)

    def test_static_map_locations(self):
        mapping = json.loads((ROOT/'data/index/pulsar_sep_model_map_v1.json').read_text())
        with tarfile.open(ARCHIVE, 'r:bz2') as archive:
            for item in mapping['locations']:
                text = archive.extractfile(item['member']).read().decode('utf-8')
                self.assertIn(item['anchor'], text)
        self.assertFalse(mapping['run_baseline_qualified'])
        self.assertFalse(mapping['novelty_established'])

    def test_runtime_products_not_bundled(self):
        with tarfile.open(ARCHIVE, 'r:bz2') as archive:
            names = archive.getnames()
        self.assertFalse(any(n.startswith(('nutimo/resources/', 'nutimo/ressources/', 'nutimo/third_party/')) for n in names))
        self.assertTrue(any('TheFakePulsar' in n for n in names))

    def test_table_denominator_check(self):
        # Published Table3 PL2 mean row, rounded values: diagnostic only.
        chi2, parameters, printed_reduced = 15531.9, 30, 1.24814
        self.assertLess(abs(chi2/(12474-parameters)-printed_reduced), 1e-5)
        self.assertGreater(abs(chi2/(13534-parameters)-printed_reduced), .09)


if __name__ == '__main__':
    unittest.main()
