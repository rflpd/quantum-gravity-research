import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_unprojected_ward as ward


class UnprojectedWardTests(unittest.TestCase):
    def test_linear_first_jet_current(self):
        text, f = ward.current()
        self.assertNotIn('Derivative', text)
        values = [1.95, .7, .1, -.3, .4, -.2, .5, .8, -.1]
        result = f(*values)
        scaled = values.copy()
        scaled[1:4] = [2*x for x in values[1:4]]
        self.assertAlmostEqual(f(*scaled), 2*result, places=13)
        scaled[1:4] = [0., 0., 0.]
        self.assertEqual(f(*scaled), 0.)

    def test_finite_actual_pairing(self):
        result = ward.pairing(64, 512)
        self.assertLess(result['relative_error'], 1e-7)
        self.assertGreater(abs(result['source_pairing']), 1e-8)

    def test_source_refinement(self):
        low, high = ward.pairing(48, 384), ward.pairing(48, 512)
        for key in ('direct_current', 'source_pairing'):
            self.assertLess(abs(low[key]/high[key]-1), 1e-7)


if __name__ == '__main__':
    unittest.main()
