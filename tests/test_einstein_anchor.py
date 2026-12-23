"""Projected repairs. Full matrix solves are separate from these checks."""
from pathlib import Path
import sys
import unittest

from flint import arb as R, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_anchor as a


class Anchor(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.dps
        ctx.dps = 240

    def tearDown(self):
        ctx.dps = self.saved

    def test_raw_and_modular_positive_controls(self):
        v = (-6*R.pi()).exp()
        for k in range(1,7):
            c = a.difference(12,k)
            end = max(map(int,c))
            self.assertTrue(sum(w*v**(end-int(y))*(R(end)/int(y)).sqrt()
                                for y,w in c.items()).contains(0))
            for x in (R(1)/2,R(3)/4):
                value = sum(w*x**int(y) for y,w in c.items())
                self.assertGreater(value,0)
                if k%2:
                    expected = x**12*((1-x)**k+c[str(end)]*x**(k+1))
                    self.assertTrue(value.overlaps(expected))
                    self.assertFalse(value.overlaps(x**12*((1-x)**k+c[str(end)])))
        # Positive raw first difference lacks the common-image cancellation.
        self.assertFalse((v*(R(13)/12).sqrt()-1).contains(0))

    def test_projected_direction_and_competing_probe(self):
        needed,D,norm = a.verify()
        self.assertGreater(needed,R('1.24e26'))
        self.assertGreater(D[0,0],0)
        self.assertLess(D[2,0],0)
        self.assertLess(norm,R("2.6e-5"))


if __name__ == "__main__":
    unittest.main()
