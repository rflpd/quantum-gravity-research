import unittest
import numpy as np
from scripts.generator_effect_check import leakage_bound, rotation, witness


class EffectTests(unittest.TestCase):
    def test_exact_fixing(self):
        self.assertEqual(leakage_bound(0.,0.),0.)
        for pair in ((.1,0.),(0.,.1),(.1,.1)):
            self.assertTrue(witness(*pair)['passed'])

    def test_leakage_scope(self):
        for theta in (0.,.001,.1):
            self.assertTrue(rotation(theta)['passed'])

    def test_invalid(self):
        for pair in ((-1,0),(0,2),(np.nan,0)):
            with self.assertRaises(ValueError):
                leakage_bound(*pair)
