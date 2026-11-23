"""Retained all-field Q extraction, not an integrated physical response."""
import unittest
import mpmath as mp
from scripts import allfield_second_derivative as allfield


class AllFieldSecondDerivativeTest(unittest.TestCase):
    def test_original_kernel_and_symmetry(self):
        with mp.workdps(50):
            for scale in map(mp.mpf, ('1', '10')):
                field, closed, arbitrary = allfield.fixture(scale)
                for time in map(mp.mpf, ('0.7', '1.3')):
                    q = allfield.coefficient(field, time)
                    self.assertLess(max(abs(v) for v in (q+q.transpose(1, 0, 2, 3)).flat), mp.mpf('1e-40'))
                    self.assertLess(max(abs(v) for v in (q-q.transpose(0, 1, 3, 2)).flat), mp.mpf('1e-40'))
                    for direction in (closed, arbitrary):
                        predicted = allfield.contract(q, direction)
                        actual = allfield.original_response(field, direction, time)
                        self.assertLess(abs(actual-predicted)/max(1, abs(actual)), mp.mpf('1e-40'))

    def test_weak_limit_on_consistent_potential_jet(self):
        with mp.workdps(50):
            field, closed, arbitrary = allfield.fixture(mp.mpf('1e-6'))
            for time in map(mp.mpf, ('0.7', '1.3')):
                q = allfield.coefficient(field, time)
                weak = allfield.simplified_weak_response(field, closed, time)
                self.assertLess(abs(allfield.contract(q, closed)/weak-1), mp.mpf('1e-9'))
                # The simplified coefficient is not an unconstrained tensor identity.
                weak_arbitrary = allfield.simplified_weak_response(field, arbitrary, time)
                self.assertGreater(abs(allfield.contract(q, arbitrary)/weak_arbitrary-1), mp.mpf('1e-3'))

    def test_omitted_exchange_detected(self):
        with mp.workdps(50):
            field, closed, _ = allfield.fixture(mp.mpf(1))
            time = mp.mpf('0.7')
            wrong = allfield.contract(allfield.coefficient(field, time, True), closed)
            actual = allfield.original_response(field, closed, time)
            self.assertGreater(abs(actual-wrong)/max(1, abs(actual)), mp.mpf('1e-6'))


if __name__ == '__main__':
    unittest.main()
