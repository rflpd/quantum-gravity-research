"""E66–68 controls. Run scripts/einstein_links.py for the full exclusion."""
from pathlib import Path
import sys
import unittest
from flint import acb as C, arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_links as links
from einstein_links_sum import images
from einstein_delay import samples
from einstein_reconstruct import control, interpolation, lattice


class Links(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.prec
        ctx.dps = 85

    def tearDown(self):
        ctx.prec = self.saved

    def test_images(self):
        for off in (0, 1):
            y = links.heights(off)
            edges = list(links.edges(y))
            self.assertEqual(len(edges), 312)
            self.assertEqual(edges[298][:2], (12, 8))
            for idx, (i, k, x, z) in enumerate(edges):
                c, d = ((1, 0), (2, 1), (3, 1), (3, 2))[idx % 4]
                a = pow(d, -1, c)
                b = (a*d-1)//c
                t = C(x, y[i])
                self.assertTrue(((a*t+b)/(c*t+d)).overlaps(C(z, y[k])))

    def test_crossing_control(self):
        y = links.heights(0)
        i, k, x, z = list(links.edges(y))[298]
        self.assertTrue(lattice(x, y[i], 15).overlaps(lattice(z, y[k], 15)))
        # Forgetting the height normalization breaks even this known example.
        self.assertFalse((lattice(x, y[i], 15)/y[i].sqrt()).overlaps(
            lattice(z, y[k], 15)/y[k].sqrt()))

    def test_kernel(self):
        for j in [23, 81, 107]:
            n = 32+8*int((1 << j.bit_length())**0.5)
            for (t, coef), (d, c) in zip(reversed(list(images(j, 0, n, True))), samples(j, 0, n), strict=True):
                self.assertTrue(t.overlaps(j+d))
                self.assertTrue(coef[0].overlaps(c))
                self.assertEqual(len(coef), 8)
                if j >= 99:
                    self.assertTrue(coef[2].is_zero())
        self.assertLess(links.tail(), R('2.1e-55'))

    def test_corner(self):
        from itertools import product
        s = list(map(R, [4, 1, 2, -3, 0, 7, -5, 2]))
        a = min(s[0]+sum(x*y for x,y in zip(p,s[2:])) for p in product((0,1),repeat=6))
        self.assertEqual(links.box_floor(s), a)

    def test_low_elimination(self):
        ctx.dps = 185
        y = links.heights(0)
        links0 = links.weights(y, {0: 1})
        H = links.response(y, links0, 24)
        self.assertTrue(any(abs(r[-1]) > 0 for r in H))
        links0[-1] = links0[-1][0], R(-1)
        with self.assertRaises(ArithmeticError):
            links.response(y, links0, 24)

    def test_signed_reconstruction(self):
        x = R(17)/45
        for j in range(-22, 23):
            v = sum(a*C(0, 2*R.pi()*j*t).exp() for t, q, a in interpolation(22, x))
            self.assertTrue(v.overlaps(C(0, 2*R.pi()*j*x).exp()))
        target, got, error = control()
        self.assertLess(abs(target-got), error)
        self.assertLess(error, R('4.2e-14'))
