"""Raw all-field Z and combined consistent-jet weak limit."""
import unittest
import mpmath as mp
from scripts import allfield_curvature as curvature
from scripts import allfield_second_derivative as second
from scripts import allfield_first_gradient as first


class AllFieldCurvatureTest(unittest.TestCase):
    def test_original_kernel_response_and_symmetries(self):
        with mp.workdps(50):
            r = curvature.curvature_fixture()
            for scale in map(mp.mpf, ('1', '10')):
                field = second.fixture(scale)[0]
                for time in map(mp.mpf, ('0.7', '1.3')):
                    z = curvature.coefficient(field, time)
                    direct = curvature.original_response(field, r, time)
                    self.assertLess(abs(curvature.contract(z, r)-direct)/max(1, abs(direct)), mp.mpf('1e-40'))
                    self.assertLess(max(abs(v) for v in (z+z.transpose(1, 0, 2, 3)).flat), mp.mpf('1e-40'))
                    self.assertLess(max(abs(v) for v in (z-z.transpose(2, 3, 0, 1)).flat), mp.mpf('1e-40'))
                    self.assertLess(max(abs(v) for v in (z+z.transpose(1, 2, 0, 3)+z.transpose(2, 0, 1, 3)).flat), mp.mpf('1e-40'))

    def test_zero_field_subtraction(self):
        with mp.workdps(50):
            zero, time = curvature.jets.zeros(2), mp.mpf('0.7')
            self.assertLess(max(abs(v) for v in curvature.coefficient(zero, time).flat), mp.mpf('1e-40'))
            wrong = curvature.coefficient(zero, time, True)
            self.assertGreater(abs(curvature.contract(wrong, curvature.curvature_fixture())), mp.mpf('1e-6'))

    def test_combined_weak_response_on_consistent_curved_jet(self):
        with mp.workdps(50):
            jets = curvature.jets
            base = jets.rn_primitive('3/2', '1/2', '1')
            modes = jets.perturbations('3/2', '1/2')
            primitive = jets.combine(base, modes, list(map(mp.mpf, ('.02', '.03', '.01'))))
            for key in ('a1', 'a2', 'a3'):
                primitive[key] *= mp.mpf('1e-6')
            jet = jets.covariant_jet(primitive, '1')
            self.assertGreater(abs(jet['scalar_R']), mp.mpf('1e-6'))
            time = mp.mpf('0.7')
            z = curvature.coefficient(jet['F'], time)
            q = second.coefficient(jet['F'], time)
            p = first.coefficient(jet['F'], jet['D'], time, 16)
            result = (curvature.contract(z, jet['R'])+second.contract(q, jet['H'])
                      +first.contract(p, jet['D'])/2)
            expected = time**3*jets.weak_invariants(jet)['SI']
            self.assertLess(abs(result/expected-1), mp.mpf('1e-9'))


if __name__ == '__main__':
    unittest.main()
