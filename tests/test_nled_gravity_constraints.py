from itertools import product
from pathlib import Path
import sys
import unittest

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import nled_gravity_constraints as gravity


class GravityConstraintTests(unittest.TestCase):
    def setUp(self):
        context = mp.workdps(50)
        context.__enter__()
        self.addCleanup(context.__exit__, None, None, None)

    def test_background_equation_and_normalization(self):
        for chi in ('2', '-2'):
            p = gravity.restored_primitive('3/2', '1/2', chi, '7/10', gravity.empty_profiles())
            correct = gravity.field_equations(p, '1/4')
            wrong = gravity.field_equations(p, '1/2')
            self.assertLess(max(abs(v) for v in correct), mp.mpf('1e-40'))
            self.assertGreater(max(abs(v) for v in wrong), mp.mpf('.01'))

    def test_restored_angular_jets_are_coordinate_derivatives(self):
        profiles = gravity.fixture(0)
        r, theta = mp.mpf('1.5'), mp.mpf('1.1')
        p = gravity.restored_primitive(r, '.5', '2', theta, profiles)
        def polynomial(name, t, dr):
            return sum(v*t**a*dr**b/(mp.factorial(a)*mp.factorial(b)) for (a, b), v in profiles[name].items())
        def field(name, t, dr, dt, phi):
            angle = theta+dt
            C = mp.sqrt(5/(16*mp.pi))
            if name == 'G':
                return -6*C*polynomial('G', t, dr)*mp.sin(angle)**3
            return -6*C*polynomial('s', t, dr)*mp.sin(angle)*mp.cos(angle)
        for name, keys, prefix in (('G', ('g', 'g1', 'g2'), (2, 3)), ('s', ('a1', 'a2', 'a3'), (2,))):
            for key in keys:
                order = p[key].ndim-len(prefix)
                for indices in product(range(4), repeat=order):
                    counts = tuple(indices.count(k) for k in range(4))
                    expected = mp.diff(lambda *x: field(name, *x), (0, 0, 0, 0), counts)
                    self.assertLess(abs(p[key][prefix+indices]-expected), mp.mpf('1e-40'))

    def test_gauge_invariants_and_pointwise_action(self):
        profiles = gravity.fixture(1)
        gauge = gravity.gauge_profiles('3/2', '2', 1)
        invariants = gravity.invariant_profiles(gauge, '3/2', '2')
        self.assertLess(max(abs(v) for p in invariants.values() for v in p.values()), mp.mpf('1e-40'))
        shifted = {name: {k: v+gauge[name][k] for k, v in values.items()} for name, values in profiles.items()}
        a, b = (gravity.bulk_action('3/2', '.5', '2', '.25', gravity.action_coordinates(p)) for p in (profiles, shifted))
        self.assertLess(abs(a-b), mp.mpf('1e-40'))

    def test_fixed_and_restored_tensors_against_all_source_components(self):
        for restored in (False, True):
            p = gravity.fixture(0)
            if not restored:
                p['G'], p['s'] = gravity.modes.profile(3), gravity.modes.profile(3)
            actual = gravity.linearized('3/2', '.5', '2', '.7', p, '.25')
            expected = gravity.source_tensor('3/2', '.5', '2', '.7', '.25', p)
            self.assertLess(gravity.max_error(actual, expected), mp.mpf('1e-40'))

    def test_action_variation_matches_source_with_angular_constraints(self):
        for family in (0, 1):
            profiles = gravity.fixture(family)
            actual = gravity.action_euler('3/2', '.5', '2', '.25', profiles)
            expected = gravity.source_euler('3/2', '.5', '2', '.25', profiles)
            self.assertLess(gravity.max_error(actual, expected), mp.mpf('1e-40'))
            self.assertGreater(abs(actual[4]), mp.mpf('.01'))
            self.assertGreater(abs(actual[5]), mp.mpf('.01'))

    def test_all_local_jet_basis_coefficients(self):
        for name, order in gravity.FIELDS.items():
            for key in sorted(gravity.modes.derivative_keys(order)):
                profiles = gravity.empty_profiles()
                profiles[name][key] = mp.mpf(1)
                direct = gravity.linearized('7/4', '1/3', '3', '9/10', profiles, '2/27')
                source = gravity.source_tensor('7/4', '1/3', '3', '9/10', '2/27', profiles)
                self.assertLess(gravity.max_error(direct, source), mp.mpf('1e-40'), (name, key))
                action = gravity.action_euler('7/4', '1/3', '3', '2/27', profiles)
                target = gravity.source_euler('7/4', '1/3', '3', '2/27', profiles)
                self.assertLess(gravity.max_error(action, target), mp.mpf('1e-40'), (name, key))

    def test_restored_tensor_harmonic_normalization(self):
        integral = mp.mpf(0)
        for theta, weight in gravity.modes.angular_rule(8, 50):
            Y, _ = gravity.modes.harmonics(theta)
            T = -mp.sin(theta)*(Y[2]-mp.cot(theta)*Y[1])
            integral += 2*mp.pi*weight*T*T/mp.sin(theta)**2
        self.assertLess(abs(integral-24), mp.mpf('1e-40'))

    def polynomial_profiles(self, t, r):
        result = gravity.empty_profiles()
        for i, (name, order) in enumerate(gravity.FIELDS.items()):
            for nt, nr in gravity.modes.derivative_keys(order):
                result[name][nt, nr] = sum(
                    mp.mpf((-1)**(i+b)*(i+1)*(1+a+2*b))/31
                    *t**(a-nt)*(r-mp.mpf('1.5'))**(b-nr)/(mp.factorial(a-nt)*mp.factorial(b-nr))
                    for a in range(nt, 5) for b in range(nr, 5-a))
        return result

    def test_both_off_shell_noether_identities(self):
        t, r = mp.mpf('.2'), mp.mpf('1.7')
        def euler(time, radius):
            return gravity.source_euler(radius, '.5', '2', '.25', self.polynomial_profiles(time, radius))
        E = euler(t, r)
        dt = mp.diff(lambda x: euler(x, r), t)
        dr = mp.diff(lambda x: euler(t, x), r)
        self.assertLess(abs(E[5]+dt[2]+dr[3]), mp.mpf('1e-38'))
        self.assertLess(abs(E[4]+dt[0]+dr[1]+2*E[1]/r+2*E[5]/r**2), mp.mpf('1e-38'))
        self.assertGreater(max(abs(v) for v in E), mp.mpf('.1'))

    def test_pure_gauge_requires_stationary_background_and_full_EM_shift(self):
        gauge = gravity.gauge_profiles('3/2', '2')
        good = gravity.linearized('3/2', '.5', '2', '.7', gauge, '.25')
        wrong_background = gravity.linearized('3/2', '.5', '2', '.7', gauge, '.2525')
        missing = gravity.linearized('3/2', '.5', '2', '.7', gravity.gauge_profiles('3/2', '2', omit_magnetic=True), '.25')
        self.assertLess(max(abs(v) for v in good), mp.mpf('1e-40'))
        for bad in (wrong_background, missing):
            self.assertGreater(max(abs(v) for v in bad), mp.mpf('1e-8'))

    def test_full_worker_and_null_claim_scope(self):
        row = gravity.task_worker(dict(radius='3', eta='1/2', chi='-2', theta='6/5', family=1, dps=50))
        self.assertTrue(row['all_checks_pass'], row)
        self.assertGreaterEqual(row['worker']['native_threads'], 1)

    def test_bad_profiles_rejected(self):
        p = gravity.fixture(0)
        del p['G'][1, 2]
        with self.assertRaisesRegex(ValueError, 'Incomplete'):
            gravity.restored_primitive('3/2', '.5', '2', '.7', p)


if __name__ == '__main__':
    unittest.main()
