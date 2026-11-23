from itertools import product
from pathlib import Path
import sys
import unittest

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import nled_mode_projection as modes


class ModeProjectionTests(unittest.TestCase):
    def setUp(self):
        context = mp.workdps(50)
        context.__enter__()
        self.addCleanup(context.__exit__, None, None, None)

    def profiles(self):
        return {name: modes.profile(order, {(a, b): mp.mpf((i+1)*(1+a+2*b))/100
                                          for a, b in modes.derivative_keys(order)})
                for i, (name, order) in enumerate(modes.FIELDS.items())}

    def test_harmonic_normalization_and_derivatives(self):
        rule = modes.angular_rule(12, 50)
        norm = 2*mp.pi*sum(w*modes.harmonics(t)[0][0]**2 for t, w in rule)
        gradient = 2*mp.pi*sum(w*modes.harmonics(t)[0][1]**2 for t, w in rule)
        self.assertLess(abs(norm-1), mp.mpf('1e-45'))
        self.assertLess(abs(gradient-6), mp.mpf('1e-45'))
        for theta in map(mp.mpf, ('.4', '1.1', '2.6')):
            Y, S = modes.harmonics(theta)
            self.assertLess(abs(mp.cot(theta)*Y[1]+Y[2]+6*Y[0]), mp.mpf('1e-45'))
            for n in range(5):
                independent = mp.diff(lambda t: mp.sqrt(5/(16*mp.pi))*(3*mp.cos(t)**2-1), theta, n)
                self.assertLess(abs(Y[n]-independent), mp.mpf('1e-45'))
            for n in range(3):
                self.assertLess(abs(S[n]-mp.diff(lambda t: mp.sin(t)*modes.harmonics(t)[0][1], theta, n)), mp.mpf('1e-45'))

    def test_background_reduction_at_all_angles(self):
        reference = modes.jets.covariant_jet(modes.jets.rn_primitive('3/2', '1/2', '7'), '1000')
        for theta in map(mp.mpf, ('.4', '1.1', '2.6')):
            actual = modes.jets.covariant_jet(modes.rn_primitive('3/2', '1/2', '7', theta), '1000')
            for key in ('F', 'D', 'H', 'R'):
                self.assertLess(max(abs(v) for v in (actual[key]-reference[key]).flat), mp.mpf('1e-40'), key)
            self.assertLess(abs(actual['sqrtg']-mp.mpf('2.25')*mp.sin(theta)), mp.mpf('1e-45'))

    def test_all_coordinate_derivatives_from_independent_polynomials(self):
        r, theta, eta, chi = map(mp.mpf, ('1.5', '1.1', '.5', '7'))
        profiles = self.profiles()
        primitive = modes.mode_primitive(r, eta, chi, theta, profiles)
        def polynomial(name, t, x):
            return sum(v*t**a*x**b/(mp.factorial(a)*mp.factorial(b)) for (a, b), v in profiles[name].items())
        def value(kind, component, *x):
            t, dx, angle, _ = x
            R, T = r+dx, theta+angle
            f = 1-(1+eta)/R+eta/R**2
            Y = mp.sqrt(5/(16*mp.pi))*(3*mp.cos(T)**2-1)
            S = -6*mp.sqrt(5/(16*mp.pi))*mp.sin(T)**2*mp.cos(T)
            if kind == 'a':
                return {-1: mp.mpf(0), 0: -polynomial('p0', t, dx)*Y,
                        1: -polynomial('p1', t, dx)*Y, 3: -chi*mp.cos(T)}.get(component, mp.mpf(0))
            i, j = component
            if i == j:
                return (f, 1/f, R*R, R*R*mp.sin(T)**2)[i]
            indices = set(component)
            return polynomial('h0' if 0 in indices else 'h1', t, dx)*S if indices in ({0, 3}, {1, 3}) else mp.mpf(0)
        for key in ('g', 'g1', 'g2', 'a1', 'a2', 'a3'):
            lead = 2 if key.startswith('g') else 1
            for index in np.ndindex(primitive[key].shape):
                component = index[:2] if lead == 2 else index[0]
                derivative = index[lead:]
                # Include zeros and all distinct derivatives, without repeating permutations.
                if tuple(sorted(derivative)) != derivative:
                    self.assertEqual(primitive[key][index], primitive[key][index[:lead]+tuple(sorted(derivative))])
                    continue
                counts = tuple(derivative.count(i) for i in range(4))
                expected = mp.diff(lambda *x: value(key[0], component, *x), (0, 0, 0, 0), counts)
                self.assertLess(abs(primitive[key][index]-expected), mp.mpf('1e-40'), (key, index))

    def test_general_physical_jet_bianchi_and_gauge(self):
        theta = mp.mpf('1.1')
        p = modes.mode_primitive('3/2', '1/2', '7', theta, self.profiles())
        gauge = modes.profile(4, {key: mp.mpf(1+key[0]+key[1])/17 for key in modes.derivative_keys(4)})
        other = modes.add_gauge(p, theta, gauge)
        a, b = (modes.jets.covariant_jet(v, '1000') for v in (p, other))
        for key in ('F', 'D', 'H', 'R'):
            self.assertLess(max(abs(v) for v in (a[key]-b[key]).flat), mp.mpf('1e-40'))
        for i, j, k in product(range(4), repeat=3):
            self.assertLess(abs(a['D'][i, j, k]+a['D'][j, k, i]+a['D'][k, i, j]), mp.mpf('1e-40'))
        self.assertLess(abs(modes.maxwell_density(p)-modes.maxwell_density(other)), mp.mpf('1e-40'))
        ka, kb = (modes.jets.renormalized_kernel(v, modes.jets.coefficients(v), mp.mpf('.7'), 24)[0] for v in (a, b))
        self.assertLess(abs(ka-kb), mp.mpf('1e-35'))

    def test_off_equator_curvature_weak_limit(self):
        p = modes.mode_primitive('3/2', '1/2', '1', mp.mpf('1.1'), self.profiles())
        for key in ('a1', 'a2', 'a3'):
            p[key] *= mp.mpf('1e-5')
        j = modes.jets.covariant_jet(p, '1000')
        invariants = modes.jets.weak_invariants(j)
        self.assertLess(abs(invariants['SI_DH_error']), mp.mpf('1e-40'))
        t = mp.mpf('.7')
        kernel = modes.jets.renormalized_kernel(j, modes.jets.coefficients(j), t, 24)[0]
        reference = j['sqrtg']*t**3*invariants['SI']
        self.assertLess(abs(kernel-reference)/abs(reference), mp.mpf('1e-8'))

    def test_independent_hessian_and_volume_term(self):
        for signature in ('euclidean', 'lorentzian'):
            actual = modes.direct_hessian('3/2', '1/2', '7', signature, 4)
            expected = modes.reference_hessian('3/2', '1/2', '7', signature)
            self.assertLess(max(abs(a-b)/max(1, abs(b)) for a, b in zip(actual, expected)), mp.mpf('1e-40'))
            f = mp.mpf(2)/9
            self.assertLess(abs(actual[0, 0]-3*49/(mp.mpf('1.5')**4*f)), mp.mpf('1e-40'))

    def test_charge_reversal_and_zero_decoupling(self):
        a, b, zero = (modes.reference_hessian('3/2', '1/2', chi, 'euclidean') for chi in ('7', '-7', '0'))
        for i in range(5):
            self.assertEqual(a[i, i], b[i, i])
        self.assertEqual(a[0, 2], -b[0, 2])
        self.assertEqual(a[1, 3], -b[1, 3])
        self.assertEqual(zero[0, 2], 0)
        self.assertEqual(zero[1, 3], 0)
        self.assertEqual(zero[0, 0], 0)
        self.assertEqual(zero[1, 1], 0)

    def test_wick_rotation_maxwell_only(self):
        x = tuple(map(mp.mpf, ('.1', '.2', '.3', '.4', '.5')))
        continued = tuple(v*(-1j if i in (0, 2, 4) else 1) for i, v in enumerate(x))
        a = modes.reference_quadratic('3/2', '1/2', '7', continued, 'euclidean')
        b = modes.reference_quadratic('3/2', '1/2', '7', x, 'lorentzian')
        self.assertLess(abs(a+b), mp.mpf('1e-45'))

    def test_worker_uses_available_environment_and_records_resources(self):
        task = {'radius': '3/2', 'eta': '1/2', 'chi': '0',
                'signature': 'euclidean', 'order': 4, 'dps': 50}
        result = modes.worker(task)
        self.assertTrue(result['all_entries_pass'])
        self.assertGreaterEqual(result['worker']['native_threads'], 1)
        self.assertEqual(result['task'], task)

    def test_guards_and_equator_is_not_whole_mode(self):
        with self.assertRaises(ValueError):
            modes.harmonics(0)
        p = self.profiles()
        del p['h0'][(0, 2)]
        with self.assertRaisesRegex(ValueError, 'Incomplete'):
            modes.mode_primitive('3/2', '1/2', '7', '1.1', p)
        p = modes.rn_primitive('3/2', '1/2', '7', '1.1', 'lorentzian')
        with self.assertRaises(ValueError):
            modes.maxwell_density(p, 'euclidean')
        Y, S = modes.harmonics(mp.pi/2)
        self.assertLess(abs(S[0]), mp.mpf('1e-45'))
        self.assertGreater(abs(S[1]), mp.mpf('.1'))


if __name__ == '__main__':
    unittest.main()
