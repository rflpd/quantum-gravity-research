import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_source_pair_transport as subject


class SourcePairTransportTests(unittest.TestCase):
    def test_invalid_cutoff(self):
        for value in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                subject.pair_norm(value)
        with self.assertRaises(ValueError):
            subject.tail_bound(0)

    def test_norm_and_tail(self):
        a, b = subject.pair_norm(8), subject.pair_norm(16)
        self.assertLess(a['norm_relative_error'], 1e-10)
        self.assertLess(b['maximum_convolution_error'], 1e-10)
        self.assertLess(abs(b['physical_norm']-a['physical_norm']), a['tail']['bound'])
        self.assertGreater(b['nonzero_spin_fraction'], .01)

    def test_scale_covariance(self):
        values = subject.scale_controls()
        for key in ('weyl_residual', 'tangent_residual', 'scale_residual'):
            self.assertEqual(values[key], '0')
        self.assertNotEqual(values['omitted_logomega'], '0')


if __name__ == '__main__':
    unittest.main()
