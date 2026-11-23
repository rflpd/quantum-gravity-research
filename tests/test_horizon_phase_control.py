from pathlib import Path
import sys
import unittest

import numpy as np
import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import horizon_phase_control as control


class HorizonPhaseTests(unittest.TestCase):
    def test_linear_is_pulled_back_vacuum(self):
        row = control.vacuum_and_linear(.8, 1.1)
        self.assertLess(row['pullback_error'], 1e-11)
        self.assertGreater(abs(row['naive_difference']), .001)

    def test_vacuum(self):
        row = control.vacuum_and_linear(-.4, 0.)
        self.assertLess(row['integral_error'], 1e-11)
        kernel = control.kernels(lambda q: 0., 1.)
        self.assertEqual(kernel['A'], 0.)
        self.assertEqual(kernel['B'], 0.)

    def test_mode_occupation(self):
        for q in (.3, .8, 1.7):
            row = control.oscillator(q, .7, 24)
            self.assertLess(row['error'], 1e-11)

    def test_exact_phase_against_high_precision(self):
        with mp.workdps(60):
            for q in (.01, .74, .76, 2., 20.):
                expected = 2*mp.im(mp.loggamma(1+1j*mp.mpf(q)/5))+2*mp.euler*mp.mpf(q)/5
                self.assertLess(abs(control.string_phase(q, 5)-float(expected)), 1e-13)

    def test_reference_phase_invariance(self):
        a = control.phase_closure(1., .1, 10.)
        b = control.phase_closure(1., .1, 10., -.2, .7)
        self.assertLess(abs(a-b), 1e-12)
        self.assertGreater(np.angle(a), 1e-6)

    def test_uv_trivial_phase_is_not_fixed_background_vacuum(self):
        self.assertEqual(control.band_phase(10.), 0.)
        kernel = control.kernels(control.band_phase, 0.)
        self.assertGreater(kernel['B'], 0.)
        self.assertLess(kernel['A'], 0.)

    def test_large_k_moment(self):
        value = control.kernels(lambda q: control.string_phase(q, 40.), 0.)
        expected = float(mp.zeta(3)**2/(378*mp.pi))
        self.assertLess(abs(value['B']*40**6/expected-1), .01)


if __name__=='__main__':
    unittest.main()
