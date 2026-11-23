import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_unprojected_cut as cut


class UnprojectedCutTests(unittest.TestCase):
    def test_all_tensor_pair_shells(self):
        for p, q in cut.SHELLS:
            self.assertLess(cut.shell_control(p, q)['relative_error'], 1e-10)

    def test_weighted_recurrence(self):
        for r in (.2, .8, 5.):
            for n, v, dr, drr in cut.basis(r, 15):
                for ell in (0, len(v)-1):
                    independent = cut.single_jet(n+ell, n, r, 0., 0.)
                    self.assertLess(cut.relative([v[ell], dr[ell], drr[ell]],
                                                independent[[0, 2, 7]]), 1e-10)

    def test_chiral_index_order_and_phase(self):
        coeff = cut.chiral_moments(2048, 16, workers=1)
        for p, q in ((0, 0), (2, 0), (0, 2), (10, 3)):
            self.assertLess(cut.relative(coeff[p, q], cut.direct_moment(p, q)), 1e-7)
        self.assertGreater(cut.relative(coeff[2, 0], cut.direct_moment(0, 2)), .1)

    def test_single_spectral_mode_and_trace(self):
        for p, q in ((0, 0), (0, 2), (3, 1)):
            coeff = np.zeros((5, 5), dtype=cut.CD)
            coeff[p, q] = .7+.2j
            r, t, phi = .8, .17, .31
            expected = cut.tensor_from_jet(r, -2*np.imag((.7+.2j)*cut.single_jet(p, q, r, t, phi)))
            value = cut.spectral(r, phi, coeff, (4,), t=t)[0]
            self.assertLess(cut.relative(value, expected), 1e-12)
            h = value[4:].reshape(3, 3)
            self.assertLess(abs(-h[0, 0]/(1+r*r)+(1+r*r)*h[1, 1]+h[2, 2]/r**2), 1e-10)

    def test_fold_coordinate_and_exact_zero(self):
        for rho, y in ((1.8, .4), (1.95, .5), (2.1, .6)):
            r, phi = cut.original_fold(rho, y)
            d = np.sqrt(1+r*r)+r*np.cos(phi)
            self.assertAlmostEqual(1/d, np.exp(y)/rho, places=13)
            self.assertAlmostEqual(r*np.sin(phi)/d, np.exp(y)/rho*np.sqrt(rho*rho-1), places=13)
            self.assertGreater(np.linalg.norm(cut.exact(r, phi)[4:7]), 1e-8)
        self.assertEqual(np.max(abs(cut.exact(.2, 2.))), 0.)

    def test_invalid_input(self):
        for n in (-1, True, 1.5, 4097):
            with self.assertRaises(ValueError):
                list(cut.basis(.8, n))
        with self.assertRaises(ValueError):
            cut.chiral_moments(32, 16)
        with self.assertRaises(ValueError):
            list(cut.basis(0., 2))


if __name__ == '__main__':
    unittest.main()
