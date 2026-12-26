"""E52. Check each population certificate and its signed angular convention."""
import json
from math import comb
from pathlib import Path
import sys
import unittest
from flint import arb as R,ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_population as pop
from einstein_hierarchy import jets


# Lower bounds per signed spin. Rows with overlapping windows are separate.
CASES = [
    (0,8,10.5,10**18),(0,9,12,34*10**21),(0,11,15,76*10**26),
    (1,8,10.5,28*10**16),(1,9,12,85*10**20),(1,11,15,7*10**27),
    (2,8,11,12*10**16),(2,9,12,41*10**20),(2,11.5,15,38*10**27),
    (3,8,12,10**18),(3,9,12,99*10**19),(3,12,15,51*10**27),
    (4,8,13,12*10**19),(5,8,15,59*10**23)]


class Population(unittest.TestCase):
    def setUp(self):
        self.old = ctx.prec
        ctx.dps = 120
        self.cases = json.loads((pop.ROOT/'population.json').read_text())

    def tearDown(self):
        ctx.prec = self.old

    def test_population(self):
        for case,(j,lo,hi,bound) in zip(self.cases,CASES,strict=True):
            self.assertEqual((case['spin'],case['lower'],case['cut'],case['signed']),
                             (j,lo,hi,j!=0))
            v,n,_,_ = pop.verify(case)
            self.assertGreater(v,0)
            self.assertGreater(n,bound)

    def test_tradeoff(self):
        b = pop.first_tradeoff()
        for x,k in zip(b,[1287569235062301672230,1716521430236170956657],strict=True):
            self.assertTrue(k<100*x<k+1)

    def test_reject_changed_sign_and_spin(self):
        case = self.cases[3]
        with self.assertRaises(ArithmeticError):
            pop.verify(dict(case,spin=2))
        with self.assertRaises(ArithmeticError):
            pop.verify(dict(case,coefficients=['0']*156))
        with self.assertRaises(ValueError):
            pop.verify(dict(case,cut=8))

    def test_chiral_change_of_basis(self):
        # Degree d product basis expansion from homogeneous coefficients.
        # Reconstruct all lower terms by direct evaluation, including odd m.
        from math import factorial
        for t,j in ((R(3),-3),(R(17)/4,2),(-R(17)/4,-1)):
            norm = (-2*R.pi()*(t+R(21)/4)).exp()
            terms = iter(jets(t,j,23))
            B = pop.blocks(self.cases[3])
            expected = pop.angular(B,j,pop.T)(t)*norm
            total = R(0)
            T = pop.T
            for d in range(1,24,2):
                lead = pop.P([])
                # X=T and Y=1 extract the coefficients of X^i Y^(d-i).
                for m in range(d+1):
                    a = sum((-4)**k*comb(m,2*k)*T**k*(T-1)**(m-2*k)
                            for k in range(m//2+1))
                    # The top radial monomial for this d comes from L_(d-m).
                    idx = sum((25-h)//2 for h in range(m))+(d-m)//2
                    c = R(self.cases[3]['coefficients'][idx])
                    lead += a*(T+1)**(d-m)*(c*(-1)**(d-m)/factorial(d-m)/(4*R.pi())**m)
                for i in range(d+1):
                    total -= lead[i]*factorial(i)*factorial(d-i)*next(terms)
            self.assertTrue(total.overlaps(expected))
            self.assertLess(abs(total-expected),R('1e-70'))


if __name__=='__main__':
    unittest.main()
