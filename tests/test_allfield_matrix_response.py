"""Field-direction derivative checks, including coincident frequencies."""
import unittest
import mpmath as mp
from scripts import allfield_matrix_response as response


class MatrixFieldResponseTest(unittest.TestCase):
    def test_field_direction_derivatives(self):
        for equal in (False, True):
            result = response.audit(equal)
            with self.subTest(equal=equal):
                self.assertLess(mp.mpf(result['base_error']), mp.mpf('1e-10'))
                self.assertLess(mp.mpf(result['matrix_projected_error']), mp.mpf('1e-10'))
                self.assertLess(mp.mpf(result['step_error']), mp.mpf('1e-7'))
                self.assertLess(mp.mpf(result['order_error']), mp.mpf('1e-7'))


if __name__ == '__main__':
    unittest.main()
