"""Controls for the normalized half-height transport bound."""
from pathlib import Path
import sys
import unittest
from flint import arb as R, acb as Z, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_thermal_transport as tt
from einstein_thermal_fit import fitted_tests


class Transport(unittest.TestCase):
    def test_hermitian_dual(self):
        with ctx.workdps(70):
            # Eigenvalues +5 and -5. The proposed witness need not be exact.
            v = tt.trace_lower([[Z(3),Z(0,4)],[Z(0,-4),Z(-3)]])
            self.assertGreater(v,R('9.9999999'))
            self.assertLess(v.upper(),R('10.0000001'))
            self.assertTrue(tt.trace_lower([[Z(0)]]).is_zero())

    def test_mass_normalization(self):
        with ctx.workdps(80):
            v, e = tt.reference(0)
            self.assertTrue(abs(sum(v)-1) < e)
            self.assertLess(e,R('2e-14'))

    def test_stability(self):
        for digits in (80,120):
            with ctx.workdps(digits):
                tv, gain, error, drift, lower = tt.transport(tt.read())
                self.assertTrue(0 < tv < R('8.4e-15'))
                self.assertGreater(gain,R('.47024'))
                self.assertTrue(0 < error < R('.000667'))
                self.assertTrue(0 < drift < R('.07182'))
                self.assertGreater(lower, R('.42853'))

    def test_grid_and_representatives(self):
        with ctx.workdps(130):
            rows = tt.read()
            self.assertEqual(len(rows),457)
            fitted_tests(rows)


if __name__ == '__main__':
    unittest.main()
