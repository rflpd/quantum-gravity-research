import unittest
import numpy as np
from scripts.asymmetric_phase_audit import check, phase, direct_phase, rates, K


class PhaseTests(unittest.TestCase):
    def test_fixed_checks(self):
        for gap in (.001, .003):
            self.assertTrue(check(gap)['passed'])

    def test_symmetric_null(self):
        p = np.array([.02, .02, .06, .06])
        self.assertEqual(phase(p), 0)
        self.assertEqual(direct_phase(p)[0], 0)

    def test_source_exchange(self):
        p = np.array([.02, .04, .06, .09])
        self.assertAlmostEqual(phase(p), -phase(p[[1, 0, 3, 2]]))
        self.assertAlmostEqual(phase(p), direct_phase(p)[0], places=12)

    def test_small_arm_expansion(self):
        p = [.02, .04, .06, .09]
        length = 1e-4
        c, q = rates(p, length)
        cubic = K*length**3/4*(p[0]/p[2]**4-p[1]/p[3]**4)
        self.assertLess(abs((q-c)/cubic-1), 2e-6)
