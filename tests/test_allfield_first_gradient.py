"""Full-matrix P extraction versus original projected scalar kernel."""
import unittest
import mpmath as mp
from scripts import allfield_first_gradient as first
from scripts import allfield_second_derivative as second


class AllFieldFirstGradientTest(unittest.TestCase):
    def test_original_kernel_variation_and_quadrature(self):
        with mp.workdps(50):
            d, variation = first.fixture()
            for scale in map(mp.mpf, ('1', '10')):
                field = second.fixture(scale)[0]
                time = mp.mpf('0.7')
                p16 = first.coefficient(field, d, time, 16)
                p24 = first.coefficient(field, d, time, 24)
                predicted = first.contract(p24, variation)
                direct = (first.original_kernel(field, d+variation, time, 24)
                          -first.original_kernel(field, d-variation, time, 24))/2
                self.assertLess(abs(predicted-direct)/max(1, abs(direct)), mp.mpf('1e-40'))
                self.assertLess(max(abs(v) for v in (p24-p16).flat)/max(1, max(abs(v) for v in p24.flat)), mp.mpf('1e-8'))
                self.assertLess(max(abs(v) for v in (p24+p24.transpose(1, 0, 2)).flat), mp.mpf('1e-40'))

    def test_weak_limit_on_closed_jets(self):
        with mp.workdps(50):
            field = second.fixture(mp.mpf('1e-6'))[0]
            d, variation = first.fixture()
            time = mp.mpf('0.7')
            response = first.contract(first.coefficient(field, d, time, 16), variation)
            weak = -time**3*first.contract(d, variation)/90
            self.assertLess(abs(response/weak-1), mp.mpf('1e-9'))

    def test_second_gradient_slot_required(self):
        with mp.workdps(50):
            field = second.fixture(mp.mpf(1))[0]
            d, variation = first.fixture()
            time = mp.mpf('0.7')
            full = first.contract(first.coefficient(field, d, time, 16), variation)
            omitted = first.contract(first.coefficient(field, d, time, 16, True), variation)
            self.assertGreater(abs(full-omitted)/max(1, abs(full)), mp.mpf('1e-6'))


if __name__ == '__main__':
    unittest.main()
