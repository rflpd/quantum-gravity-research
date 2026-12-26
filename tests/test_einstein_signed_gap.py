"""E104-107 constants, edge normalization, failed packet and parity controls."""
import sys
import unittest
from pathlib import Path
from flint import arb as R, ctx
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_signed_gap as gap


class SignedGap(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.prec
        ctx.dps = 75

    def tearDown(self):
        ctx.prec = self.saved

    def test_packet_and_underresolved_control(self):
        outside,ceiling = gap.packet()
        self.assertLess(outside, R('.03'))
        self.assertLess(ceiling, R('.8'))
        with self.assertRaises(ArithmeticError):
            gap.packet(500)

    def test_cosine_interval(self):
        self.assertLess((R(11)/8).acosh(),R('.85'))
        self.assertLess(R('.1').exp()-1,R('.11'))

    def test_both_parities_and_edge(self):
        b = 1/(2*R.pi()*R(2).sqrt())
        for j in (400,401):
            for k in (0,1,2):
                val = gap.edge(j,k*b)
                target = k*k+(-1)**j
                self.assertLess(abs(val-target),R('1e-8'))

    def test_finite_control(self):
        self.assertLess(gap.edge(25,R(0)),R('-.99'))
        self.assertGreater(gap.edge(26,R(0)),R('.99'))

    def test_direct_moments(self):
        from fractions import Fraction
        # Integrals of b^k times the packet polynomial, before prefactors.
        def moment(k):
            return Fraction(2,k+1)-Fraction(6,k+3)
        self.assertEqual(moment(0),0)
        self.assertEqual(4*moment(2),Fraction(-32,15))

    def test_transport_normalization_and_support(self):
        for b in [R(0),R(1)/2,R(1)]:
            val=gap.edge(401,b)+gap.transport(401,b)
            self.assertLess(abs(val-(1+(8*R.pi()**2-6)*b**2)),R('1e-8'))
            self.assertGreater(val,R('.99'))
            self.assertEqual(gap.transport(400,b),0)
            self.assertEqual(gap.transport(21,b),0)
        self.assertEqual(gap.transport(401,R(2)),0)
        with self.assertRaises(ValueError):
            gap.transport(401,R(1,0.1))
