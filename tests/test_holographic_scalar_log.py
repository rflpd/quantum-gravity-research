from fractions import Fraction
import json
from pathlib import Path
import sys
import unittest

import mpmath as mp
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_scalar_log as scalar


class ScalarLogTests(unittest.TestCase):
    def test_rational_target_and_decomposition(self):
        c = scalar.coefficients()
        self.assertEqual(c['composite_shift_1c'], Fraction(-81, 4))
        self.assertEqual(c['composite_shift_G'], Fraction(-27, 2))
        self.assertEqual(c['entropy_G_theta6_log_theta'], Fraction(27, 140))
        self.assertEqual(c['self_energy_theta6_log_theta'], Fraction(9, 140))
        self.assertEqual(c['binding_theta6_log_theta'], Fraction(9, 70))
        self.assertEqual(c['self_energy_theta6_log_theta']+c['binding_theta6_log_theta'], c['entropy_G_theta6_log_theta'])

    def test_symbolic_pole_expansion(self):
        b, h = sp.symbols('b h', positive=True)
        Q = b+1/b
        alpha = (Q-sp.sqrt(Q**2-4*h))/2
        binding = sp.series(-4*alpha**2, b, 0, 4).removeO().expand()
        self.assertEqual(binding, -4*h**2*b**2)
        self.assertEqual(sp.limit((1+6*Q**2)*binding, b, 0), -24*h**2)

    def test_integer_replica_sum_and_continuation_normalization(self):
        n = sp.Symbol('n')
        polynomial = (n**2-1)*(2*n**4+23*n**2+191)/945
        self.assertEqual(sp.diff(n*polynomial, n).subs(n, 1), sp.Rational(16, 35))
        with mp.workdps(70):
            for count in range(2, 13):
                direct = mp.fsum(mp.sin(mp.pi*k/count)**(-6) for k in range(1, count))
                exact = polynomial.subs(n, count)
                self.assertLess(abs(direct-mp.mpf(str(exact.p))/int(exact.q)), mp.mpf('1e-55'))

    def test_chiral_versus_paired_limits(self):
        with mp.workdps(80):
            for h in ('0.6', '0.75', '1.25'):
                data = scalar.chiral_data(10**8, h)
                square = mp.mpf(h)**2
                self.assertLess(abs(10**8*(data['residue']-1)+24*square), mp.mpf('1e-5'))
                self.assertLess(abs(10**8*(data['literal_coefficient_squared']-2)+48*square), mp.mpf('2e-5'))
                self.assertLess(abs(10**8*(data['paired_coefficient_squared']-2)+96*square), mp.mpf('4e-5'))
                self.assertLess(abs(10**8*data['binding_dimension']+24*square), mp.mpf('1e-5'))

    def test_surrogate_derivative_at_two_steps(self):
        with mp.workdps(80):
            for amplitude in (-54, -27, 7):
                target = scalar.scalar_G_coefficient('0.5', '0.2', amplitude)
                errors = []
                for step in (mp.mpf('1e-7'), mp.mpf('5e-8')):
                    upper = scalar.scalar_exchange_surrogate(step, '0.5', '0.2', amplitude)
                    lower = scalar.scalar_exchange_surrogate(-step, '0.5', '0.2', amplitude)
                    errors.append(abs((upper-lower)/(3*step)-target))
                self.assertLess(errors[1], errors[0]/3.9)
                self.assertLess(errors[1], mp.mpf('1e-13'))

    def test_log_coefficient_independent_of_amplitude(self):
        with mp.workdps(80):
            for amplitude in (-54, -27, 7):
                epsilon = mp.mpf('0.5')
                values = []
                for theta in (mp.mpf('0.2'), mp.mpf('0.1')):
                    s = mp.sin(theta/2)
                    derivative = mp.mpf(2)/3*mp.diff(lambda x: scalar.scalar_exchange_surrogate(x, epsilon, theta, amplitude), 0)
                    values.append((s, derivative/(epsilon**2*s**6)))
                slope = (values[0][1]-values[1][1])/mp.log(values[0][0]/values[1][0])
                self.assertLess(abs(slope-mp.mpf(432)/35), mp.mpf('1e-60'))

    def test_mixture_and_sign(self):
        with mp.workdps(60):
            for amplitude in (-54, -27, 7):
                pure = scalar.scalar_G_coefficient(1, '0.1', amplitude)
                half = scalar.scalar_G_coefficient('0.5', '0.1', amplitude)
                self.assertEqual(half, pure/4)
                self.assertEqual(scalar.scalar_G_coefficient(0, '0.1', amplitude), 0)
            log_term = mp.mpf(27)/140*mp.mpf('0.1')**6*mp.log(mp.mpf('0.1'))
            self.assertLess(log_term, 0)

    def test_invalid_domains(self):
        for c, h in ((25, 1), (100, 4), (100, 0), ('nan', 1), (100, 'inf')):
            with self.assertRaises(ValueError):
                scalar.chiral_data(c, h)
        for epsilon, theta in ((-0.1, 0.1), (1.1, 0.1), (0.5, 0), ('nan', 0.1), (0.5, 4)):
            with self.assertRaises(ValueError):
                scalar.scalar_G_coefficient(epsilon, theta, -54)

    def test_report_scope_and_replay(self):
        result = scalar.build()
        scalar.verify(json.loads(scalar.OUT.read_text()), result)
        for key in ('full_entropy_evaluated', 'bulk_log_reproduced',
                    'physical_spin_zero_completion_established', 'scalar_nonlog_theta6_complete',
                    'uniform_finite_G_error_bound', 'novelty_established'):
            self.assertFalse(result[key], key)


if __name__ == '__main__':
    unittest.main()
