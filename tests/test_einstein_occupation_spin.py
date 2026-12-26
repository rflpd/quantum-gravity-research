import sys
from pathlib import Path
import unittest
from flint import arb as R, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_occupation_spin import verify,blocks,MODES
from einstein_occupation_controls import angular,challenge
from einstein_first_check import polynomials


class SpinWindow(unittest.TestCase):
    def setUp(self):
        self.prev=ctx.prec
        ctx.dps=340

    def tearDown(self):
        ctx.prec=self.prev

    def test_spin_bound(self):
        self.assertEqual(sum(map(len,polynomials(MODES).values())),134)
        V,caps=verify(blocks())
        self.assertGreater(V/max(caps),R('5.132e22'))
        self.assertGreater(V/caps[2],R('8.01e22'))

    def test_new_angles(self):
        d=R(19)/2
        for j in range(5):
            self.assertTrue(all(x.overlaps(y) for x,y in
                            zip(angular(d,j,1,False),angular(d,-j,1,False))))
            # Last height is 1/2, first angle there maps to -1+i.
            p=2*R.pi()
            a=R(21)/4
            term=(-1)**j*(-p*((d-a)/2+a)).exp()/R(2).sqrt()-(-p*d).exp()
            self.assertTrue(angular(d,j,1,False)[8].overlaps(term))

    def test_tail_cut(self):
        vacuum=[(R(i+k),i-k,(-1)**(i+k)) for i in (0,1) for k in (0,1)]
        self.assertFalse(challenge(vacuum,[],8))
        self.assertTrue(challenge(vacuum,[],60))
        with self.assertRaises(AssertionError):
            challenge(vacuum,[(R(32,'1e-12'),1,2)],32)

    def test_joint_support(self):
        from einstein_occupation_joint import domain
        pts = [[376,2],[474,3]]+[[400,1]]*168
        domain(pts,'1')
        for invalid in ([400,0],[275,3],[274,1],[400,-1],[400,1.0]):
            with self.assertRaises(AssertionError):
                domain([invalid]+pts[1:],'1')
