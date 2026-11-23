import hashlib
import io
import json
import tarfile
import unittest

import numpy as np

from scripts import pulsar_sep_residuals as run
from scripts import pulsar_sep_rows as rows


class ResidualReplayTest(unittest.TestCase):
    def test_saved_replay(self):
        saved = json.loads((run.OUT/'checks.json').read_text())
        for model in run.MODELS:
            entry = saved['results'][model]
            blob = (run.OUT/f'{model}.npz').read_bytes()
            self.assertEqual(hashlib.sha256(blob).hexdigest(), entry['sha256'])
            computed = run.statistics(run.arrays(blob))
            # BLAS reduction may differ by a few ulps across thread settings.
            for key in computed:
                if isinstance(computed[key], float):
                    self.assertAlmostEqual(computed[key], entry['statistics'][key], delta=1e-9)
                else:
                    self.assertEqual(computed[key], entry['statistics'][key])
        self.assertEqual(run.comparison(saved['results']), saved['published_checks'])
        self.assertTrue(all(c['pass'] for c in saved['published_checks']))
        for path, sha in saved['hashes'].items():
            self.assertEqual(hashlib.sha256((run.ROOT/path).read_bytes()).hexdigest(), sha)

    def test_statistics_and_invalid_errors(self):
        data = {'res': np.array([1., 2., 3.]), 'errs': np.ones(3), 'npar': np.array([1])}
        result = run.statistics(data)
        self.assertEqual(result['chi2'], 14)
        self.assertEqual(result['centered_chi2_diagnostic'], 2)
        for error in (0, -1, float('nan')):
            with self.assertRaises(ValueError):
                run.statistics(dict(data, errs=np.array([error, 1., 1.])))

    def test_no_object_loading(self):
        for data in (np.array([{'unsafe': 'object'}], dtype=object), np.array(['text'])):
            buf = io.BytesIO()
            np.savez(buf, res=data)
            with self.assertRaises(ValueError):
                run.arrays(buf.getvalue())

    def test_uncertainty_order_and_float32_roundtrip(self):
        with tarfile.open(rows.ARCHIVE, 'r:bz2') as archive:
            member = next(m for m in archive if m.name.endswith('_clipped.tim'))
            raw, _ = rows.parse(archive.extractfile(member).read().decode('ascii'))
        errors = np.array([float(r['error_us']) for r in raw])
        rounded = errors.astype(np.float32).astype(np.float64)
        base = run.arrays((run.OUT/f'{run.MODELS[0]}.npz').read_bytes())
        for model in run.MODELS:
            data = run.arrays((run.OUT/f'{model}.npz').read_bytes())
            np.testing.assert_array_equal(data['errs'], rounded)
            np.testing.assert_array_equal(data['toas'], base['toas'])
        self.assertGreater(np.max(np.abs(errors-rounded)), 0)

    def test_alignment_receipt(self):
        saved = json.loads((run.OUT/'alignment.json').read_text())
        self.assertFalse(saved['full_row_identity_proven'])
        for path, sha in saved['hashes'].items():
            self.assertEqual(hashlib.sha256((run.ROOT/path).read_bytes()).hexdigest(), sha)


if __name__ == '__main__':
    unittest.main()
