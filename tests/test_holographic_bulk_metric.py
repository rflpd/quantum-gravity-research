import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_metric as metric


class MetricTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.identities = metric.tensor_identities()

    def test_canonical_stress(self):
        self.assertTrue(self.identities['stress_normalization'])
        self.assertTrue(self.identities['canonical_einstein_source'])
        self.assertTrue(self.identities['double_vertex_rejected'])

    def test_transverse_traceless(self):
        self.assertTrue(self.identities['traceless'])
        self.assertTrue(self.identities['transverse'])

    def test_conformal_einstein_variation(self):
        self.assertTrue(self.identities['conformal_einstein'])
        self.assertTrue(self.identities['conformal_scalar_variation'])

    def test_hessian_gauge_identity(self):
        self.assertTrue(self.identities['hessian_is_lie'])
        self.assertTrue(self.identities['particular_einstein'])

    def test_scalar_identities(self):
        for name in ('busemann_unit', 'scalar_eigenvalue', 'hessian_form'):
            self.assertTrue(self.identities[name])

    def test_horizon_geometry(self):
        result = metric.horizon_geometry()
        self.assertTrue(result['horizon_null'])
        self.assertTrue(result['affine_horizon'])
        self.assertEqual(result['bifurcation_g_plus_minus'], '1/2')

    def test_hw_jet(self):
        for name, passed in metric.hw_jet_identities().items():
            with self.subTest(name=name):
                self.assertTrue(passed)

    def test_source_chart_gap(self):
        b, eta, weight = metric.source_grid(24, 48)
        self.assertTrue(np.all(weight > 0))
        self.assertTrue(np.all(eta < -np.tanh(.25)))
        self.assertTrue(np.all(np.hypot(b, eta) < 1/np.tanh(.25)))

    def test_coordinate_kernel(self):
        for y in (0., .5, 1.):
            self.assertLess(metric.coordinate_kernel_error(y), 1e-11)

    def test_direct_integral(self):
        for y in (0., .5, 1.):
            self.assertTrue(metric.agrees(metric.integrated_shift(y), metric.endpoint_shift(y)))

    def test_nontrivial_and_factor_control(self):
        endpoint = metric.endpoint_shift(0.)
        self.assertGreater(abs(endpoint), 1e-8)
        self.assertFalse(metric.agrees(2*metric.integrated_shift(0.), endpoint))

    def test_reflection(self):
        self.assertAlmostEqual(metric.endpoint_shift(.5), metric.endpoint_shift(-.5), places=10)

    def test_semicircle_symmetry(self):
        for y in (0., .5, 1.):
            self.assertLess(abs(metric.endpoint_shift(y, radius=1)), 1e-10)

    def test_source_convergence(self):
        for y in (0., .5, 1.):
            self.assertTrue(metric.agrees(metric.endpoint_shift(y, ns=40, nphi=80),
                                          metric.endpoint_shift(y)))

    def test_global_scalar(self):
        for y in (0., .5, 1.):
            self.assertTrue(metric.global_source_control(y)['scalar_agreement'])

    def test_global_shift(self):
        for y in (0., .5, 1.):
            self.assertTrue(metric.global_source_control(y)['shift_agreement'])
        self.assertEqual(metric.global_source_control(.5, radius=1)['global_shift'], 0.)

    def test_reject_invalid_inputs(self):
        metric.source_grid(24, 48)
        for bad in (0, 1, True, 2.5, -3, 24.0):
            with self.assertRaises(ValueError):
                metric.source_grid(bad, 48)
        for bad in (0., -1., np.nan, np.inf):
            with self.assertRaises(ValueError):
                metric.endpoint_shift(0., radius=bad)
        with self.assertRaises(ValueError):
            metric.endpoint_shift(np.inf)


if __name__ == '__main__':
    unittest.main()
