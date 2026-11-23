import unittest
import numpy as np
try:
    import mpmath as mp
    from scripts.sparc_ddo154_gp_precision import reference
except ImportError:
    mp = None


@unittest.skipIf(mp is None, 'mpmath available in primary research environment')
class PrecisionReferenceTests(unittest.TestCase):
    def test_two_by_two_closed_form(self):
        r, d, x = np.array([2., -1.]), np.array([1., 3.]), np.array([0., 2.])
        with mp.workdps(70):
            a, length = mp.mpf(4), mp.mpf(3)
            cross = a*mp.exp(-2/length**2)
            det = 5*7-cross**2
            quad = (7*4+5+4*cross)/det
            expected = -(quad+mp.log(det)+2*mp.log(2*mp.pi))/2
            computed = mp.mpf(reference(r, d, x, 4., 3., 65))
            self.assertLess(abs(computed-expected), mp.mpf('1e-60'))

    def test_diagonal_independent_of_length(self):
        args = (np.array([2., -1.]), np.array([1., 3.]), np.array([0., 2.]))
        self.assertEqual(reference(*args, 0., 3., 60), reference(*args, 0., None, 60))
