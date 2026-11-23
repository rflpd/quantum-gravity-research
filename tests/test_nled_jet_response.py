from itertools import product
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import nled_jet_response as jets


class NLEDJetResponseTests(unittest.TestCase):
    def setUp(self):
        self.context = mp.workdps(50)
        self.context.__enter__()
        self.addCleanup(self.context.__exit__, None, None, None)

    def test_frozen_inputs(self):
        self.assertEqual(jets.load_config()['resources']['workers'], 24)
        with patch.object(jets, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                jets.load_config()

    def test_generic_geometry_matches_independent_frame_jet(self):
        a = jets.covariant_jet(jets.rn_primitive('7/4', '1/3', '13'), '17')
        b = jets.magnetic.frame_jet('7/4', '1/3', '13', '17')
        for key in ('F', 'H', 'R', 'Ricci'):
            target = jets.zeros(a[key].ndim)
            for index, value in b[key].items():
                target[index] = jets.N(value)
            self.assertLess(max(abs(v) for v in (a[key]-target).flat), mp.mpf('1e-45'), key)
        factor = mp.sqrt(jets.N(b['D_prefactor_squared']))
        for index in np.ndindex(a['D'].shape):
            self.assertLess(abs(a['D'][index]-factor*b['M'].get(index, 0)), mp.mpf('1e-45'))

    def test_magnetic_full_kernel_reduction(self):
        for chi in ('1/100', '100'):
            j = jets.covariant_jet(jets.rn_primitive('3/2', '1/2', chi), '1000')
            actual = jets.renormalized_kernel(j, jets.coefficients(j), jets.N('7/10'), 24)[0]
            old = jets.magnetic.frame_jet('3/2', '1/2', chi, '1000')
            pieces, det = jets.magnetic.kernel(old, jets.magnetic.projected_terms(old), jets.N('7/10'), 24)
            target = j['sqrtg']*det*sum(pieces.values())
            self.assertLess(abs(actual-target), mp.mpf('1e-40'))

    def test_full_matrix_green_functions_against_exponentials(self):
        F = mp.matrix([[0, '.3', '.2', '.1'], ['-.3', 0, '0.14', '-.22'],
                       ['-.2', '-.14', 0, 3], ['-.1', '.22', -3, 0]])
        for equal in (False, True):
            if equal:
                F = mp.matrix([[0, 2, 0, 0], [-2, 0, 0, 0], [0, 0, 0, 2], [0, 0, -2, 0]])
            t, I = jets.N('7/10'), mp.eye(4)
            Z = t*F
            sinZ, cosZ = (mp.expm(1j*Z)-mp.expm(-1j*Z))/(2j), (mp.expm(1j*Z)+mp.expm(-1j*Z))/2
            cotZ, tanZ = cosZ*sinZ**-1, sinZ*cosZ**-1
            frequencies, basis = jets.field_blocks(jets.array(F))
            expected = ((Z**-2)*(Z*cotZ-I)/2, 1j*(cotZ-Z**-1), -1j*tanZ, -2*Z*cotZ, 2*Z*tanZ)
            actual = jets.green_vectors(frequencies, t)
            for coefficients, target in zip(actual, expected):
                array = sum((basis[i]*v for i, v in enumerate(coefficients)), jets.zeros(2))
                self.assertLess(max(abs(v) for v in (array-jets.array(target)).flat), mp.mpf('1e-40'))
            u = jets.N('31/100')
            d = 1-2*u
            exponential = mp.expm(-1j*Z*d)
            expected = ((Z**-2)*(Z*sinZ**-1*exponential+1j*Z*d-I)/2,
                        1j*Z**-1*(Z*sinZ**-1*exponential-I), exponential*cosZ**-1)
            for coefficients, target in zip(jets.green_vectors(frequencies, t, u), expected):
                array = sum((basis[i]*v for i, v in enumerate(coefficients)), jets.zeros(2))
                self.assertLess(max(abs(v) for v in (array-jets.array(target)).flat), mp.mpf('1e-40'))

    def test_removable_zero_frequency_and_second_derivative(self):
        t, u = jets.N('7/10'), jets.N('31/100')
        for position in (None, u):
            zero = jets.scalar_block(t, mp.mpf(0), position)
            tiny = jets.scalar_block(t, mp.mpf('1e-70'), position)
            for a, b in zip(zero, tiny):
                self.assertLess(max(abs(x-y) for x, y in zip(a, b)), mp.mpf('1e-45'))
        second = mp.diff(lambda f: jets.scalar_block(t, f)[0][0], 0, 2)
        self.assertLess(abs(second-t*t/45), mp.mpf('1e-45'))

    def test_consistent_perturbed_jets_and_weak_full_action(self):
        base = jets.rn_primitive('3/2', '1/2', '1')
        p = jets.combine(base, jets.perturbations('3/2', '1/2'), list(map(jets.N, ('.02', '.03', '.01'))))
        for key in ('a1', 'a2', 'a3'):
            p[key] *= mp.mpf('1e-5')
        j = jets.covariant_jet(p, '1000')
        self.assertGreater(abs(j['scalar_R']), mp.mpf('1e-12'))
        for a, b, c in product(range(4), repeat=3):
            D = j['D']
            self.assertLess(abs(D[a, b, c]+D[b, c, a]+D[c, a, b]), mp.mpf('1e-45'))
        inv = jets.weak_invariants(j)
        self.assertLess(abs(inv['A9_error']), mp.mpf('1e-40'))
        self.assertLess(abs(inv['SI_DH_error']), mp.mpf('1e-40'))
        prep = jets.coefficients(j)
        for t in map(jets.N, ('7/10', '13/10')):
            actual = jets.renormalized_kernel(j, prep, t, 24)[0]
            target = j['sqrtg']*t**3*inv['SI']
            self.assertLess(abs(actual-target)/abs(target), mp.mpf('1e-8'))

    def test_pure_gradient_gauge_invariance(self):
        p = jets.rn_primitive('3/2', '1/2', '7')
        changed = {k: v.copy() for k, v in p.items()}
        k = list(map(jets.N, ('1/2', '1/3', '1/5', '1/7')))
        for key in ('a1', 'a2', 'a3'):
            for index in np.ndindex(changed[key].shape):
                changed[key][index] += mp.fprod(k[i] for i in sorted(index))
        original, other = (jets.covariant_jet(v, '1000') for v in (p, changed))
        for key in ('F', 'D', 'H', 'R'):
            self.assertLess(max(abs(v) for v in (original[key]-other[key]).flat), mp.mpf('1e-40'))
        a, b = (jets.renormalized_kernel(v, jets.coefficients(v), jets.N('7/10'), 24)[0] for v in (original, other))
        self.assertLess(abs(a-b), mp.mpf('1e-40'))

    def test_coordinate_shear_of_all_jets_leaves_density_invariant(self):
        p = jets.combine(jets.rn_primitive('3/2', '1/2', '7'), jets.perturbations('3/2', '1/2'),
                         list(map(jets.N, ('.02', '.03', '.01'))))
        J = np.eye(4, dtype=object)
        J[2, 0] = jets.N('17/100')
        transformed = {key: jets.transform(value, J) for key, value in p.items()}
        a, b = (jets.covariant_jet(value, '1000') for value in (p, transformed))
        self.assertLess(abs(a['sqrtg']-b['sqrtg']), mp.mpf('1e-40'))
        original, transformed = (jets.renormalized_kernel(value, jets.coefficients(value), jets.N('7/10'), 24)[0] for value in (a, b))
        self.assertLess(abs(original-transformed), mp.mpf('1e-35'))

    def test_no_field_Newton_subtraction(self):
        p = jets.combine(jets.rn_primitive('3/2', '1/2', '0'), jets.perturbations('3/2', '1/2'), [0, 0, jets.N('.01')])
        j = jets.covariant_jet(p, '1000')
        value = jets.renormalized_kernel(j, jets.coefficients(j), jets.N('.7'), 8)[0]
        self.assertLess(abs(value), mp.mpf('1e-45'))

    def test_positive_metric_required(self):
        p = jets.rn_primitive('3/2', '1/2', '1')
        p['g'][0, 0] = -1
        with self.assertRaises(ValueError):
            jets.covariant_jet(p, '1000')

    def test_field_matrix_orthogonal_covariance(self):
        O = np.array([[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]], dtype=object)/2
        F = jets.zeros(2)
        for a, b, value in ((0, 1, '0.2'), (0, 3, '0.3'), (2, 3, '17')):
            F[a, b], F[b, a] = jets.N(value), -jets.N(value)
        f1, b1 = jets.field_blocks(F)
        f2, b2 = jets.field_blocks(O.T@F@O)
        for position in (None, jets.N('.31')):
            for v1, v2 in zip(jets.green_vectors(f1, jets.N('.7'), position), jets.green_vectors(f2, jets.N('.7'), position)):
                A = sum((v1[i]*b1[i] for i in range(4)), jets.zeros(2))
                B = sum((v2[i]*b2[i] for i in range(4)), jets.zeros(2))
                self.assertLess(max(abs(v) for v in (O.T@A@O-B).flat), mp.mpf('1e-40'))

    def test_primitive_perturbations_are_actual_coordinate_derivatives(self):
        r, eta, chi = jets.N('3/2'), jets.N('1/2'), jets.N('7')
        amplitudes = list(map(jets.N, ('.02', '.03', '.01')))
        primitive = jets.combine(jets.rn_primitive('3/2', '1/2', '7'), jets.perturbations('3/2', '1/2'), amplitudes)
        f0 = 1-(1+eta)/r+eta/r**2
        k = [mp.sqrt(f0)/2, 1/(3*mp.sqrt(f0)), 2*r/5, mp.mpf(0)]
        def wave(*x):
            phase = sum(a*b for a, b in zip(k, x))
            return jets.N('4/5')*mp.cos(phase)+jets.N('3/5')*mp.sin(phase)
        funcs = {
            'a0': lambda *x: amplitudes[0]*r*r/(r+x[1]),
            'a3': lambda *x: chi*mp.sin(x[2])+amplitudes[1]*r*wave(*x),
            'g02': lambda *x: amplitudes[2]*mp.sqrt(f0)*r*wave(*x),
            'g33': lambda *x: (r+x[1])**2*mp.cos(x[2])**2}
        for name, key, index in (('a0', 'a3', (0, 1, 1, 1)), ('a3', 'a3', (3, 2, 2, 2)),
                                 ('a3', 'a3', (3, 0, 1, 2)), ('a3', 'a2', (3, 0, 1)),
                                 ('g02', 'g2', (0, 2, 0, 2)), ('g33', 'g2', (3, 3, 2, 2))):
            derivatives = index[2:] if key.startswith('g') else index[1:]
            counts = tuple(derivatives.count(i) for i in range(4))
            actual = mp.diff(funcs[name], (0, 0, 0, 0), counts)
            self.assertLess(abs(actual-primitive[key][index]), mp.mpf('1e-40'))

    def test_accepted_local_hessian_not_promoted_to_scattering(self):
        path = jets.OUTPUT/'jet_20260918T230824243805Z.json'
        self.assertEqual(jets.digest(path.read_bytes()), 'cd81fc92f4371879c4ca6d6e70d519b15d6d6a00cbcad73c6ad23598bf051415')
        data = json.loads(path.read_text())
        r = data['result']
        self.assertTrue(r['all_calculation_checks_pass'])
        self.assertEqual(len(r['entries']), 24)
        self.assertEqual(len({x['pid'] for x in data['worker_timings']}), 24)
        self.assertTrue(all(x['native_threads'] == 1 for x in data['worker_timings']))
        self.assertEqual(sum(x['resolved'] for x in r['entries']), 16)
        for key in ('full_mode_projected_quadratic_action', 'integrated_retarded_response',
                    'scattering_correction_bound', 'full_EFT_remainder_bound', 'lifetime', 'quantum_distinguishability'):
            self.assertIsNone(r[key])
        self.assertFalse(r['novelty_claim'])


if __name__ == '__main__':
    unittest.main()
