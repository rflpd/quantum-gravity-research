from pathlib import Path
import sys
import unittest

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import worldsheet_reconstruction_gate as gate


class ReconstructionGateTests(unittest.TestCase):
    def test_integer_data_unchanged(self):
        with mp.workdps(60):
            for n in range(-6, 7):
                self.assertLess(abs(gate.factor(n, mp.mpf('.1')) - 1), mp.mpf('1e-50'))

    def test_recurrence_and_reflection(self):
        with mp.workdps(60):
            z = mp.mpc('.23', '.17')
            e = mp.mpf('.1')
            self.assertLess(abs(gate.reflection(z, e) * gate.reflection(-z, e) - 1), mp.mpf('1e-50'))
            self.assertLess(abs(gate.reflection(z + 1, e) * z * (z + 1) /
                                gate.reflection(z, e) + 1), mp.mpf('1e-50'))

    def test_continuum_phase_not_fixed_by_magnitude(self):
        with mp.workdps(60):
            z = mp.mpc(0, '.1')
            ratio = gate.reflection(z, mp.mpf('.1')) / gate.reflection(z)
            self.assertLess(abs(abs(ratio) - 1), mp.mpf('1e-50'))
            self.assertGreater(abs(ratio - 1), mp.mpf('.01'))

    def test_simple_pole_residue(self):
        with mp.workdps(60):
            for e in (mp.mpf(0), mp.mpf('.1')):
                self.assertLess(abs(gate.residue(1, mp.mpf('1e-9'), e) + 1), mp.mpf('1e-14'))

    def test_additional_shift_not_automatically_satisfied(self):
        with mp.workdps(60):
            z = mp.mpc('.2', '.15')
            e = mp.mpf('.1')
            self.assertGreater(abs(gate.factor(z + mp.sqrt(2), e) / gate.factor(z, e) - 1),
                               mp.mpf('.01'))


if __name__ == '__main__':
    unittest.main()
