from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import quartic_gr_global_control as control


class QuarticGlobalTests(unittest.TestCase):
    def test_outgoing_first_coefficient(self):
        omega=.38-.09j
        coefficients=control.outgoing_coefficients(omega,2,12)
        self.assertAlmostEqual(abs(coefficients[1]-3j/omega),0,places=12)

    def test_reference_and_detuned_frequency(self):
        settings=dict(match=3.,epsilon=1e-5,length=60.,angle=.7,order=16,rtol=1e-10)
        reference=.3736716844180418-.0889623156889357j
        good=abs(control.mismatch(reference,settings))
        bad=abs(control.mismatch(reference+1e-4,settings))
        self.assertLess(good,1e-7)
        self.assertGreater(bad,1e-4)

    def test_root_recovery(self):
        settings=dict(match=3.,epsilon=1e-5,length=40.,angle=.7,order=12,rtol=1e-10)
        result=control.solve_case(settings)
        self.assertTrue(result['root_success'])
        self.assertLess(abs(complex(*result['omega'])-(.3736716844180418-.0889623156889357j)),1e-6)

    def test_symbolic_recurrence_agreement(self):
        try:
            import sympy as sp
        except ImportError:
            self.skipTest('Exact crosscheck requires system Python with SymPy')
        import quartic_outgoing_control as exact
        omega=sp.Rational(3,8)-sp.I*sp.Rational(9,100)
        coefficients,_,_=exact.outgoing_coefficients(omega,2,9,shifted=False)
        reference=np.array([complex(c.subs(exact.B,0)) for c in coefficients])
        np.testing.assert_allclose(control.outgoing_coefficients(complex(omega),2,9),reference,rtol=1e-12,atol=1e-12)


if __name__=='__main__':
    unittest.main()
