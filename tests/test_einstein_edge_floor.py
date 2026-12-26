"""Quick checks for the E108–109 bound, separate from the 675-row solve."""
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
import unittest
from flint import arb as R, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_edge_floor import certify
from einstein_repair import basis
from einstein_seed_norm import upper_variation, weighted_gram


class EdgeFloor(unittest.TestCase):
    def test_limits_and_failure_controls(self):
        with ctx.workdps(50):
            self.assertLess(sum(certify(23,0)),R('.00003'))
            self.assertLess(sum(certify()),R('.00712'))
            with self.assertRaises(ArithmeticError):
                certify(36,'6e39')
            with self.assertRaises(ArithmeticError):
                certify(37,'-1')
            with self.assertRaises(ValueError):
                certify(22,0)

    def test_square_upper(self):
        self.assertLess(upper_variation(R(0,'3.24e78')),R('5.2e39'))
        with self.assertRaises(ArithmeticError):
            upper_variation(R(-1))

    def test_weight_and_multiplicity(self):
        with ctx.workdps(50):
            W=weighted_gram(4,[basis(j,R(3),4) for j in range(3)])
            self.assertEqual(W[0,0],2)
            self.assertEqual(W[0,1],1)
            self.assertTrue(W[2,3].overlaps(R(2)/9))
            self.assertTrue(W[4,4].overlaps(2*R(3).acosh()))
            self.assertTrue(W[8,8].overlaps(2*(R(3)/2).acosh()))
            self.assertEqual(W[1,4],0)

    def test_legendre_moments(self):
        for n in (1,2,5,13):
            # Explicit Legendre coefficients in positive even powers.
            a=[Fraction((-1)**(n-r)*comb(2*n,n-r)*comb(2*n+2*r,2*n),4**n)
               for r in range(n+1)]
            def moment(i):
                return sum(c/(2*(r+i)+1) for r,c in enumerate(a))
            for i in range(n):
                self.assertEqual(moment(i),0)
            self.assertGreater(moment(n),0)
            self.assertGreaterEqual(4*n*a[0]**2,1)

    def test_scalar_sign_and_cost(self):
        from einstein_anchor_cost import expand, WEIGHTS, certify as cost
        with ctx.workdps(240):
            poly=expand(WEIGHTS)
            for x in (R(0),R(1)/3,R(1)):
                value=sum(v*x**i for i,v in enumerate(poly))
                control=sum(R(v)*x**i*(1-x)**(12-i) for i,v in WEIGHTS.items())
                self.assertTrue(value.overlaps(control))
            with self.assertRaises(ValueError):
                expand({3:-1})
            intercept,cap=cost()
            self.assertGreater(-intercept/cap,R('2.58e26'))
