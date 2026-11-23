import sys
import unittest
from pathlib import Path
import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_normal_finite as finite
import holographic_bulk_normal_jet as original


class NormalFiniteTests(unittest.TestCase):
    def test_independent_jets(self):
        expected = [(1, -6, 27), (0, 2, -18), (0, 0, 6), (0, 0, 0)]
        for n, row in enumerate(expected, 1):
            self.assertEqual(tuple(finite.derivative(j, n, mp.mpf(3)) for j in (1, 2, 3)), row)

    def test_old_born_reproduction(self):
        with mp.workdps(40):
            for r in (1., 3., 100.):
                self.assertAlmostEqual(float(finite.born(mp.mpf(r), 1, mp.mpf(3), mp.mpf('.04'))),
                                       original.born(r), delta=1e-12)

    def test_log_finite_part(self):
        with mp.workdps(40):
            beta = mp.mpf(3)
            eps = mp.mpf('1e-12')
            actual = mp.e1(beta*eps)-mp.log(1/eps)
            expected = finite.power_finite_part(-1, beta, mp.mpf(1))
            self.assertLess(abs(actual-expected), mp.mpf('4e-12'))

    def test_zero_jet_contact(self):
        with mp.workdps(40):
            self.assertEqual(finite.boundary_conversion(4, mp.mpf(3), mp.mpf('.04')), 0)


if __name__ == '__main__':
    unittest.main()
