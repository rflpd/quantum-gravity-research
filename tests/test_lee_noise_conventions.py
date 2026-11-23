import math
import unittest
from scripts.lee_noise_conventions import structural_psd, KB


class NoiseConventionTests(unittest.TestCase):
    def test_frequency_and_loss_scaling(self):
        args = (9.17e-6, .0184, 1000., 300.)
        self.assertAlmostEqual(structural_psd(.01, *args)/structural_psd(.02, *args), 2.)
        self.assertAlmostEqual(structural_psd(.01, *args)/structural_psd(.01, args[0], args[1], 2000., args[3]), 2.)

    def test_resonance_matches_viscous_scale_only_at_resonance(self):
        inertia, omega0, quality, temperature = 9.17e-6, .0184, 1000., 300.
        viscous = 4*KB*temperature*inertia*omega0/quality
        self.assertAlmostEqual(structural_psd(omega0/(2*math.pi), inertia, omega0, quality, temperature)/viscous, 1.)

    def test_invalid_frequency(self):
        with self.assertRaises(ValueError):
            structural_psd(0., 1., 1., 1., 1.)


if __name__ == '__main__':
    unittest.main()
