import sys
import unittest
from pathlib import Path
from flint import arb as R, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_quantile import certify, estimate, integrated


class Quantile(unittest.TestCase):
    def setUp(self):
        self.old=ctx.prec
        ctx.dps=85

    def tearDown(self):
        ctx.prec=self.old

    def test_certificate(self):
        certify()
        with self.assertRaises(AssertionError):
            integrated(36,2)
        # A much coarser compact repair estimate cannot certify this contraction.
        self.assertGreater(estimate(37,R('1e35'))[-1],1)

    def test_monotone_cost(self):
        for r in (2,R(5)/2,4):
            self.assertTrue(0<integrated(100,r)<integrated(38,r)<integrated(37,r))

    def test_moving_unit_cell(self):
        # Density k on [0,infinity), unit cell n with both endpoints moving.
        # For phi(u)=u^2 the barycenter error equals minus the variance.
        k=R(17)/4
        for n in (0,7,100):
            a,b=R(n)/k,R(n+1)/k
            m=(a+b)/2
            cost=m**2-k*(b**3-a**3)/3
            self.assertTrue(cost.overlaps(-1/(12*k**2)))
            # dH/dk = u, hence integral 2(u-m)u du over the moving cell.
            slope=2*(b**3-a**3)/3-m*(b**2-a**2)
            self.assertTrue(slope.overlaps(1/(6*k**3)))
            self.assertTrue(slope<(b-a)**2*b)

    def test_variance_bound(self):
        # Extremal measure with both masses at endpoints saturates the factor 1/8.
        width=R(3)/7
        cost=(width/2)**2-width**2/2
        self.assertTrue(abs(cost).overlaps(2*width**2/8))
