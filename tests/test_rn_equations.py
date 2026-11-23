from pathlib import Path
import sys
import unittest

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from rn_equations import Arithmetic, chebyshev, environment, interpolated, refine, sampled


class RNKernelTests(unittest.TestCase):
    def test_fraction_precision_and_operator_precedence(self):
        with mp.workdps(55):
            expr = Arithmetic("-1/5 + 2^9")
            self.assertEqual(expr(environment(0,0,0)), mp.mpf(512)-mp.mpf(1)/5)
            self.assertEqual(Arithmetic('-2^2')(environment(0,0,0)),-4)

    def test_named_symbols_sqrt_and_vector_evaluation(self):
        with mp.workdps(35):
            expr = Arithmetic(r"Sqrt[1-Q^2]+I*\[Omega]0*y+\[Mu]^2")
            result = sampled(expr,environment('0.6',2,None),list(map(mp.mpf,('0','0.5','1'))))
            self.assertLess(abs(result[1]-(mp.mpf('4.8')+mp.j)), mp.mpf('1e-33'))

    def test_reject_non_arithmetic_syntax(self):
        for expr in ('Run[1]', '__import__(1)', 'Q.real', '[1,2]', 'True', '1.0',
                     'Sqrt', 'y^Q', 'y^129', '2^3^2', 'lambda: 1', 'Q;1', 'Sqrt[1,2]'):
            with self.subTest(expr=expr), self.assertRaises((ValueError,SyntaxError)):
                Arithmetic(expr)

    def test_sqrt_calls_not_general_names(self):
        self.assertEqual(Arithmetic('Sqrt[4]')(environment(0,0,0)),2)
        with self.assertRaises(ValueError):
            Arithmetic('M(2)')

    def test_polynomial_differentiation(self):
        with mp.workdps(40):
            y,D,D2 = chebyshev(12)
            for k in range(1,9):
                v = mp.matrix([s**k for s in y])
                self.assertLess(mp.norm(D*v-mp.matrix([k*s**(k-1) for s in y]),mp.inf),mp.mpf('1e-33'))
                expected = [k*(k-1)*s**(k-2) for s in y] if k>1 else [0]*len(y)
                self.assertLess(mp.norm(D2*v-mp.matrix(expected),mp.inf),mp.mpf('1e-31'))

    def test_offgrid_polynomial_derivatives(self):
        with mp.workdps(40):
            y,_,_ = chebyshev(8)
            points = list(map(mp.mpf,('0.13','0.57','0.91')))
            for point,(v,d,s) in zip(points,interpolated(y,[t**5 for t in y],points)):
                self.assertLess(abs(v-point**5),mp.mpf('1e-35'))
                self.assertLess(abs(d-5*point**4),mp.mpf('1e-34'))
                self.assertLess(abs(s-20*point**3),mp.mpf('1e-33'))

    def test_bordered_newton_known_pencil(self):
        with mp.workdps(40):
            K = [mp.matrix([[-2,0],[0,1]]),mp.zeros(2),mp.eye(2)]
            w,Y,residual,_ = refine(K,mp.mpf('1.4'),mp.matrix([1,mp.mpf('.01')]),mp.mpf('1e-30'),12)
            self.assertLess(abs(w-mp.sqrt(2)),mp.mpf('1e-28'))
            self.assertLess(residual,mp.mpf('1e-30'))
            self.assertEqual(Y[0],1)

    def test_invalid_grid(self):
        for n in (True,1,3.5):
            with self.assertRaises(ValueError):
                chebyshev(n)


if __name__ == '__main__':
    unittest.main()
