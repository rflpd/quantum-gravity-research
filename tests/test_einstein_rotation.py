"""E41–43 support, failed proposal, angular rows and oscillator checks."""
import json
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import sys
import unittest

from flint import arb as R, ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_rotation as a
from einstein_rotation_replay import replay
from modular_bootstrap_controls import coeff, binom


class Rotation(unittest.TestCase):
    def setUp(self):
        self.old = ctx.dps
        ctx.dps = 110

    def tearDown(self):
        ctx.dps = self.old

    def test_crossing_parity_exactly(self):
        # Re-expand every angular row in the two chiral Laguerre families.
        c = [[coeff(i,k) for k in range(i+1)] for i in range(22)]
        for m in range(0,9,2):
            def angular(n,k):
                return sum((-1)**i*comb(2*m,2*i)*binom(n,k-m+i)
                           for i in range(m+1))
            for n in range(1,22-2*m,2):
                d = n+m
                self.assertEqual(d%2,1)
                weights = [Fraction(angular(n,i)*factorial(i)*factorial(d-i),factorial(n))
                           for i in range(d+1)]
                for j in range(d+1):
                    for k in range(d-j+1):
                        r = j+k-m
                        expected = 0 if r<0 else Fraction(
                            (-1)**r*comb(n+2*m,n-r)*angular(r,j),factorial(r))
                        got = sum(weights[i]*c[i][j]*c[d-i][k] for i in range(j,d-k+1))
                        self.assertEqual(got,expected)

    def test_certificates(self):
        for key,cut,ratio,stop,start,sign in (
            ('interior',1,'0.82',20,20,0),
            ('classical',R(1)/12,'0.94',R(39)/4,20,0),
            ('lower',1,'0.839',20,25,1),
            ('upper',1,'-0.853',20,20,-1)):
            x,_ = a.verify(a.packet(key),R(cut),R(ratio),stop,start,sign)
            y,_ = replay(key)
            self.assertTrue(x.overlaps(y))
            self.assertLess(x,0)

    def test_unseen_spin_25(self):
        data = json.loads((a.ROOT/'rotation-lower.json').read_text())
        coeffs = list(map(R,data['coefficients']))
        coeffs[10] -= R('5e-25')
        trial = a.basis(21,coeffs,data['modes'])
        self.assertGreater(a.row(trial,25)(R(25)),25**2)
        with self.assertRaises(ArithmeticError):
            a.verify(trial,R(1),R('0.839'),20,25,1)
        self.assertLess(a.row(a.packet('lower'),25)(R(25)),25**2-1)

    def test_alternative_recurrence(self):
        data = json.loads((a.ROOT/'rotation-classical.json').read_text())
        for j,t in [(1,-R(17)/4),(0,R(11)/4),(3,R(3)),(4,R(49)/12),(9,R(39)/4)]:
            coeff = iter(map(R,data['coefficients']))
            value = R(0)
            for m in range(0,9,2):
                h = sum((-1)**k*comb(m,2*k)*j**(m-2*k)*(t*t-j*j)**k
                        for k in range(m//2+1))
                x,y = R(0),R(1)
                for n in range(1,22-2*m):
                    x,y = y,((2*n-1+2*m-4*R.pi()*t)*y-(n-1+2*m)*x)/n
                    if n%2:
                        value += next(coeff)*h*y
            self.assertTrue(value.overlaps(a.row(a.packet('classical'),j)(t)))

    def test_fourth_harmonic(self):
        p = 2*R.pi()
        def column(d,j):
            t = d-R(21)/4
            return (-p*d).exp()*(2*p*t-9)*(t**4-8*j*j*(t*t-j*j))
        vac = column(R(0),0)-2*column(R(1),1)+column(R(2),0)
        for name in ('paired','joint','shared-integer-15'):
            packet = json.loads((a.ROOT/(name+'.json')).read_text())
            err = R(0,R(packet['radius']))
            value = vac+sum(n*column(R(x)+err,j) for x,j,n in packet['points'])
            if name=='shared-integer-15':
                self.assertTrue(-9<value<-8)
            else:
                self.assertTrue(9179<value<9180)
        # Every nonzero-spin endpoint of the E16 S-only control misses the interior.
        packet = json.loads((a.ROOT/'clear-s.json').read_text())
        for d,j in packet['support']:
            self.assertTrue(j==0 or 4*(d-j)<25*packet['den'])

    def test_descendants(self):
        q = (-2*R.pi()).exp()
        osc = a.descendants()
        # Direct enumeration of two chiral partition sequences through level 10.
        counts = [1,1,2,3,5,7,11,15,22,30,42]
        for vacuum in (False,True):
            ns = ([x-y for x,y in zip(counts,[0]+counts)] if vacuum else counts)
            mass = sum(x*q**k for k,x in enumerate(ns))
            second = sum((k-l)**2*x*y*q**(k+l)
                         for k,x in enumerate(ns) for l,y in enumerate(ns))
            expected = osc-(2*q/(1-q)**2 if vacuum else 0)
            self.assertLess(abs(second/mass**2-expected),R('1e-24'))
        self.assertGreater(R('.94')*R('.839')/(R('.839')+osc),R('.9357'))
        self.assertTrue(R('.8427')<R('.839')+osc<R('.853')+osc<R('.8568'))


if __name__=='__main__':
    unittest.main()
