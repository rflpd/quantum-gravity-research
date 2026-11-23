from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import entropy_remainder_bounds as bounds


class EntropyBoundsTests(unittest.TestCase):
    def test_commuting_hessian(self):
        sigma = np.diag([.3,.7])
        delta = np.diag([.01,-.01])
        self.assertAlmostEqual(bounds.hessian(sigma,delta),.0001*(1/.3+1/.7))

    def test_degenerate_hessian(self):
        self.assertAlmostEqual(bounds.hessian(np.eye(2)/2,np.array([[0,.1j],[-.1j,0]])),.04)

    def test_invalid_reference(self):
        with self.assertRaises(ValueError):
            bounds.hessian(np.diag([1.,0.]),np.eye(2))

    def test_factor_domain(self):
        self.assertEqual(bounds.factors(0),(1.,1.))
        for epsilon in (-.1,1.,2.):
            with self.assertRaises(ValueError):
                bounds.factors(epsilon)

    def test_noncommuting_enclosure(self):
        row = bounds.matrix_case(3,.5)
        self.assertLess(row['lower'],row['D'])
        self.assertLess(row['D'],row['upper'])
        self.assertAlmostEqual(row['D'],row['hessian_integral'],places=12)
        self.assertGreater(abs(row['D2']-row['diagonal_only_D2']),1e-4)

    def test_weighted_bound_without_uniform_ratio(self):
        row = bounds.oscillator_case(.05)
        self.assertTrue(row['bound_pass'])
        self.assertEqual(float(row['absolute_third_moment']),9.95)
        self.assertGreater(float(row['occupation_ratios']['1000']),50)
        self.assertLess(float(row['tail_upper']),1e-30)


if __name__=='__main__':
    unittest.main()
