from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import superstring_probe_gate as control


class SuperstringProbeTests(unittest.TestCase):
    def test_symbolic_derivation(self):
        result = control.symbolic()
        self.assertTrue(result['all_zero'])
        self.assertEqual(result['horizon_potential'], '0')
        self.assertEqual(result['infinity_potential'], '1')

    def test_mass_gap_and_levels(self):
        for e in (-1, 0, .5, 1, np.nan, np.inf):
            with self.assertRaises(ValueError):
                control.momentum(e)
        for k in (0, 1, 2.5, np.nan, np.inf):
            with self.assertRaises(ValueError):
                control.phase(1.2, k)
        np.testing.assert_allclose(control.momentum(np.array(control.ENERGIES))**2,
                                   np.array(control.ENERGIES)**2-1)

    def test_analytic_flux(self):
        for e in control.ENERGIES:
            r, eta, transmission = control.amplitudes(e)
            self.assertAlmostEqual(abs(r)**2, eta, places=13)
            self.assertAlmostEqual(eta+transmission, 1, places=12)
            self.assertGreater(transmission, 0)
            self.assertLess(eta, 1)

    def test_future_horizon_phase(self):
        result = control.geometric_ode(1.2, 16., 3e-12, 3e-14)
        self.assertLess(result['complex_error'], 1e-9)
        self.assertLess(result['flux_error'], 1e-9)
        self.assertGreater(result['conjugate_error'], 1e-4)

    def test_three_reference_degeneracy(self):
        energies = np.array(control.ENERGIES[:3])
        fit = control.project_references(energies, np.array([.1, -.7, 2.3]))
        self.assertEqual(fit['rank'], 3)
        self.assertLess(fit['residual_norm'], 1e-13)

    def test_four_point_residual_and_reference_invariance(self):
        e = np.array(control.ENERGIES)
        theta = control.phase(e, 4)
        fit = control.project_references(e, theta)
        shifted = control.project_references(e, theta+2-.3*e+.8*control.momentum(e))
        self.assertGreater(fit['residual_norm'], 1e-6)
        np.testing.assert_allclose(fit['residual'], shifted['residual'], atol=1e-14)


if __name__ == '__main__':
    unittest.main()
