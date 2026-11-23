import hashlib
import json
import ast
import tarfile
import unittest

from scripts import pulsar_sep_analysis_fetch as run


class PulsarAnalysisTest(unittest.TestCase):
    def test_download_integrity(self):
        receipt = json.loads((run.OUT/'acquisition.json').read_text())
        sha, md5, count = hashlib.sha256(), hashlib.md5(), 0
        with (run.RAW/'Analysis.tar.bz2').open('rb') as stream:
            while chunk := stream.read(8*1024**2):
                count += len(chunk)
                sha.update(chunk)
                md5.update(chunk)
        self.assertEqual(receipt['status'], 'VERIFIED')
        self.assertEqual(count, receipt['source']['size'])
        self.assertEqual(count, receipt['bytes'])
        self.assertEqual(sha.hexdigest(), receipt['sha256'])
        self.assertEqual('md5:'+md5.hexdigest(), receipt['source']['checksum'])
        for path, digest in receipt['hashes'].items():
            self.assertEqual(hashlib.sha256((run.ROOT/path).read_bytes()).hexdigest(), digest)

    def test_inventory_text_integrity(self):
        receipt = json.loads((run.OUT/'inventory.json').read_text())
        copied = 0
        for item in receipt['members']:
            if 'text_copy' not in item:
                continue
            self.assertEqual(item['kind'], 'file')
            self.assertTrue(run.selected(item['name'], item['bytes']))
            path = run.ROOT/item['text_copy']
            self.assertEqual(path.parent, run.OUT/'text')
            content = path.read_bytes()
            content.decode('utf-8')
            self.assertEqual(hashlib.sha256(content).hexdigest(), item['sha256'])
            self.assertEqual(len(content), item['bytes'])
            copied += len(content)
        self.assertEqual(copied, receipt['text_copy_bytes'])
        self.assertLess(copied, 10*1024**2)
        self.assertFalse(receipt['author_code_executed'])

    def test_selection_is_text_only(self):
        for name in ('fit.pkl', 'analysis.ipynb', 'chain.npy', 'program.exe'):
            self.assertFalse(run.selected(name, 100))
        self.assertTrue(run.selected('Analysis/run/parfile-fit', 100))
        self.assertFalse(run.selected('Readme.md', 65537))

    def test_bundled_helper_gap(self):
        source = run.ROOT/'data/raw/pulsar-sep-model-v1/nutimo.tar.bz2'
        with tarfile.open(source, 'r:bz2') as archive:
            text = archive.extractfile('nutimo/src/outils.py').read().decode('utf-8')
        tree = ast.parse(text)
        names = [node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
        self.assertNotIn('fitstatistics', names)
        self.assertNotIn('fitstatistics', text)


if __name__ == '__main__':
    unittest.main()
