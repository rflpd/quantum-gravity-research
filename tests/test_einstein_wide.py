"""Fast E31–37 checks. The full-size interval solves run separately."""
from pathlib import Path
import sys
import unittest

from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import einstein_angles as angles
import einstein_laplace as laplace
import einstein_laplace_check as checker
import einstein_negative as negative
import einstein_wide as wide


class Wide(unittest.TestCase):
    def setUp(self):
        self.previous = ctx.dps
        ctx.dps = 100

    def tearDown(self):
        ctx.dps = self.previous

    def test_moments_and_selector(self):
        lower, kernel, exterior = wide.check()
        self.assertGreater(lower, R("1e370") + 126)
        self.assertGreater(kernel * R("1e370"), R("1e17"))
        self.assertLess(exterior, R("1e-16190"))

    def test_laplace_against_incomplete_gamma(self):
        for y, obs in laplace.probes(225):
            p = 2*R.pi()*y
            for k in (0, 1, 2, 19, 224):
                s = R(k) if k else R(1)/2
                exact = (3*p).gamma_upper(s)*(3*p).exp()/p**s
                self.assertTrue(obs[k].overlaps(exact))
                self.assertGreater(obs[k], 0)

    def test_saved_response(self):
        eta, base, slopes, upper = checker.contrast()
        self.assertGreater(eta, 0)
        self.assertLess(base, -R("1.334e21"))
        for slope, bound in zip(slopes, ("-0.0276","0.844944","0.549188","0.000039")):
            self.assertLess(slope, R(bound))
        self.assertLess(upper, -R("4.66e20"))

    def test_exact_contrast_normalization(self):
        v = (-6*R.pi()).exp()
        first = v*(R(13)/12).sqrt()
        d = (first, R(-1), 1-first)
        self.assertTrue(sum(d).contains(0))
        eta = v*(R(14)/13).sqrt()-v*v*(R(14)/12).sqrt()
        for y, c, target in zip((12,13,14), d, (1,-1,eta)):
            self.assertTrue((c*(R(y)/13).sqrt()*v**(y-13)).overlaps(R(target)))

    def test_exterior_cost(self):
        for joint, high, low in ((False,559,120), (True,412,13)):
            self.assertGreater(checker.exterior_bound(6148,joint), R(10)**high)
            self.assertGreater(checker.exterior_bound(3072,joint), R(10)**low)
        with self.assertRaises(ValueError):
            wide.tail(R(1)/1000)

    def test_angle_elimination(self):
        ctx.dps = 230
        x = (R(5)/7).sqrt()
        for k,c in enumerate(angles.cosine_modes(x,16)):
            self.assertTrue(c.overlaps((2*k*x).cos_pi()))
        for denominator in (1031,9001):
            self.assertGreater(angles.eliminate(3,denominator), 1)

    def test_negative_thermal_mass(self):
        self.assertLess(negative.initial_variation(), R("1e490"))
        self.assertGreater(negative.required_negative(False), R("1e608"))
        self.assertGreater(negative.required_negative(True), R("1e502"))


if __name__ == "__main__":
    unittest.main()
