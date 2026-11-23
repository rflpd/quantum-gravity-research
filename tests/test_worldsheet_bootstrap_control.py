from pathlib import Path
import sys
import unittest

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import worldsheet_bootstrap_control as control


class BootstrapControlTests(unittest.TestCase):
    def test_center_and_invalid_domain(self):
        with mp.workdps(30):
            b = mp.mpf('.8')
            self.assertEqual(control.upsilon((b + 1/b)/2, b), 1)
            with self.assertRaises(ValueError):
                control.upsilon(1, -b)

    def test_continuation_is_independent_of_removed_lattice(self):
        with mp.workdps(30):
            b, x = mp.mpf('.8'), mp.mpc('2.8', '.11')
            a = control.upsilon(x, b, mp.mpf('.5'))
            c = control.upsilon(x, b, mp.mpf('1'))
            self.assertLess(abs(a/c-1), mp.mpf('1e-16'))

    def test_direct_integral_shift(self):
        with mp.workdps(30):
            b, x = mp.mpf('.8'), mp.mpc('.4', '.13')
            a = control.upsilon(x, b)
            shifted = control.upsilon(x+b, b)
            rhs = control.gamma_ratio(b*x) * b**(1-2*b*x) * a
            self.assertLess(abs(shifted/rhs-1), mp.mpf('1e-16'))

    def test_second_shift_rejects_periodic_modification(self):
        with mp.workdps(30):
            b = mp.power(2, -mp.mpf(1)/4)
            alphas = control.fixtures(b)[0]
            base = control.ambiguity(alphas, b)
            first = control.ambiguity((alphas[0]+b, *alphas[1:]), b)
            second = control.ambiguity((alphas[0]+1/b, *alphas[1:]), b)
            self.assertLess(abs(first/base-1), mp.mpf('1e-16'))
            self.assertGreater(abs(second/base-1), mp.mpf('1e-4'))

    def test_commensurate_shift_exception(self):
        with mp.workdps(30):
            b = 1/mp.sqrt(3)
            alphas = control.fixtures(b)[0]
            base = control.ambiguity(alphas, b)
            second = control.ambiguity((alphas[0]+1/b, *alphas[1:]), b)
            self.assertLess(abs(second/base-1), mp.mpf('1e-16'))


if __name__ == '__main__':
    unittest.main()
