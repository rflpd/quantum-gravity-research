from pathlib import Path
import sys
import unittest

import numpy as np
import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import quartic_response_control as response
import quartic_gr_global_control as gr
import quartic_outgoing_control as exact


class QuarticResponseTests(unittest.TestCase):
    def test_zero_coupling_coefficients(self):
        omega=.375-.09j
        np.testing.assert_allclose(response.outgoing(omega,16,0),gr.outgoing_coefficients(omega,2,16),rtol=1e-12,atol=1e-12)

    def test_nonzero_boundary_matches_exact_linear_series(self):
        omega=sp.Rational(3,8)-9*sp.I/100
        coefficients,_,_=exact.outgoing_coefficients(omega,2,9,shifted=True)
        for b in (-.001,.001):
            reference=np.array([complex(c.subs(exact.B,b)) for c in coefficients])
            np.testing.assert_allclose(response.outgoing(complex(omega),9,b),reference,rtol=1e-12,atol=1e-12)

    def test_zero_coupling_integration(self):
        settings=dict(match=3.,epsilon=1e-5,length=40.,angle=.7,order=12,rtol=1e-10,coupling=0)
        omega=.3736716844180418-.0889623156889357j
        self.assertLess(abs(response.coupled_mismatch(omega,settings)-gr.mismatch(omega,settings)),1e-7)


if __name__=='__main__':
    unittest.main()
