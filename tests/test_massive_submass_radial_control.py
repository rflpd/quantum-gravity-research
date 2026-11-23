from pathlib import Path
import sys
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import massive_submass_radial_control as radial


class RadialTests(unittest.TestCase):
    def test_long_range_power(self):
        for m,w in ((.2,.1),(.4,.3)):
            q = radial.outer_series(m,w,2)
            k = np.sqrt(m*m-w*w)
            self.assertAlmostEqual(q[0],-k)
            self.assertAlmostEqual(q[1],(2*w*w-m*m)/k)

    def test_invalid_channel(self):
        for w in (0,.4,.5):
            with self.assertRaises(ValueError):
                radial.outer_series(.4,w,1)

    def test_horizon_conjugacy_and_flux(self):
        a = radial.horizon_seed(.4,.2,1,.001,1)
        b = radial.horizon_seed(.4,.2,1,.001,-1)
        np.testing.assert_allclose(a,np.conj(b),rtol=0,atol=0)
        self.assertAlmostEqual(np.imag(np.conj(a[0])*a[1]),.2,places=12)


if __name__=='__main__':
    unittest.main()
