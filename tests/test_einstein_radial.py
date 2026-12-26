"""E92–93. Exact Gaussian controls and the discrete-to-continuous step."""
from fractions import Fraction as Q
from math import comb, factorial
import unittest


def transformed(poly):
    # With x=πr² the Fourier transform sends x^k exp(-x) to
    # k! L_k(x) exp(-x) in dimension two.
    return [sum(poly[k]*factorial(k)*comb(k,j)*(-1)**j for k in range(j,len(poly)))
            / Q(factorial(j)) for j in range(len(poly))]


def integrated(poly):
    # k(u) for exp(-sπr²) = exp(-z sqrt(s))/sqrt(s), z=2πu.
    # Apply (-d/ds)^n at s=1, keeping the polynomial in z.
    out = [Q(0)]*len(poly)
    moment = [Q(1)]
    for n,a in enumerate(poly):
        following = [Q(0)]*(len(moment)+1)
        for j,v in enumerate(moment):
            out[j] += a*v
            following[j] += (2*n+1-j)*v/2
            following[j+1] += v/2
        moment = following
    return out


def mellin(poly, s):
    # Normalized Mellin transform of exp(-z) times polynomial.
    v = 0
    for j in reversed(range(len(poly))):
        v = poly[j]+(s+j)*v
    return v


class Radial(unittest.TestCase):
    def test_sharp_gaussians(self):
        for profile, expected in (([1,-2], [0,-1]), ([0,-24,36,-8], [0,0,3,-1])):
            self.assertEqual(transformed(profile), [-v for v in profile])
            self.assertEqual(integrated(profile), expected)
            for s in (Q(0),Q(1,3),Q(5,4),Q(7)):
                self.assertEqual(mellin(expected,s), -mellin(expected,-s))

    def test_origin_and_sign_failures(self):
        self.assertEqual(transformed([1]), [1])
        self.assertNotEqual(transformed([0,1])[0], 0)
        self.assertNotEqual(transformed([0,-24,36,8]), [0,24,-36,-8])

    def test_discrete_mean_requires_real_reduction(self):
        # A full phase turn can average to zero without a small modulus.
        values = [1,1j,-1,-1j]
        self.assertEqual(sum(values), 0)
        self.assertEqual(min(map(abs,values)), 1)

    def test_nonuniform_interpolation(self):
        # Extreme sample choices in alternating closed unit intervals.
        for n in (2,3,8,17):
            nodes = [2*j+1-j%2 for j in range(n)]
            weights = []
            for x in nodes:
                w = Q(1)
                for y in nodes:
                    if x != y:
                        w *= Q(-y,x-y)
                weights.append(w)
            self.assertEqual(sum(weights), 1)
            self.assertLessEqual(sum(map(abs,weights)), Q((4*n)**(n-1),factorial(n-1)))
            self.assertEqual(sum(w*x**(n-1) for w,x in zip(weights,nodes,strict=True)), 0)
