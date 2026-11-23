from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import cigar_packet_information as control


class CigarPacketTests(unittest.TestCase):
    def test_flux_and_physical_shell(self):
        for k in (4, 5, 8):
            data = control.mode(np.array([.1, .5, 1.8]), k)
            np.testing.assert_allclose(abs(data['R'])**2, data['eta'], rtol=1e-12)
            np.testing.assert_allclose(data['on_shell'], 1, atol=1e-12)
            self.assertTrue(np.all(data['eta'] <= 1))

    def test_packet_normalization(self):
        energy, probability = control.packet((.1, .5), 128)
        self.assertAlmostEqual(probability.sum(), 1)
        self.assertTrue(np.all((energy > .1) & (energy < .5)))

    def test_affine_signal_is_unidentifiable(self):
        e, p = control.packet((.1, 1), 64)
        fit = control.project_affine(e, p, .3-.7*e)
        self.assertLess(fit['information'], 1e-28)

    def test_two_frequency_degeneracy(self):
        e = np.array([.2, .8])
        fit = control.project_affine(e, np.array([.5, .5]), control.residual_phase(e, 5))
        self.assertLess(fit['information'], 1e-28)

    def test_noise_and_absorption_reduce_information(self):
        row = control.evaluate(5, (.3, 1), 128)
        self.assertGreater(row['information_per_incident'], 0)
        self.assertLess(row['information_per_incident'], row['no_loss_information'])
        self.assertLess(row['information_per_incident'], row['no_thermal_information'])

    def test_thermal_displacement_sld(self):
        for n in (0, .1, 1, 2):
            self.assertLess(control.fock_information(n, 96)['relative_error'], 1e-11)


if __name__ == '__main__':
    unittest.main()
