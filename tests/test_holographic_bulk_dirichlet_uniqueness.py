import sys
import unittest
from pathlib import Path

from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_dirichlet_uniqueness as uniqueness


class DirichletUniquenessTests(unittest.TestCase):
    def test_exact_lie_and_constraints(self):
        checks = uniqueness.exact_checks()
        for key in ('radial_lie','tangential_lie','tt_constraint_determinant',
                    'homogeneous_normal_constraint','homogeneous_radial_evolution'):
            with self.subTest(identity=key):
                self.assertTrue(checks[key])

    def test_norm_identities_and_excluded_mode(self):
        checks = uniqueness.exact_checks()
        for key in ('complex_conformal_korn','finite_interval_hardy','nondecaying_tt_norm_diverges',
                    'killing_transport_hessian'):
            self.assertTrue(checks[key])

    def test_hardy_integrals_include_tail(self):
        for row in uniqueness.hardy_rows():
            r = row['radius']
            before = quad(lambda z: ((z*z-1)/2)**2/z**5, 1, r, epsabs=1e-12)[0]
            after = quad(lambda z: ((r*r-1)/2)**2/z**5, r, float('inf'), epsabs=1e-12)[0]
            self.assertAlmostEqual(before+after, row['integral'], delta=1e-11)


if __name__ == '__main__':
    unittest.main()
