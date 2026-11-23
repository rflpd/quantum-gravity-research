import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_bulk_weak_angular as weak


class WeakAngularTests(unittest.TestCase):
    def test_upper_lower_branch(self):
        from scipy.special import expi
        x, alpha, eps = .3, .7, 1e-9
        expected = np.exp(-alpha*x)*(expi(alpha*x)-1j*np.pi)
        self.assertLess(abs(weak.primitive(x+1j*eps, alpha)-expected), 1e-7)
        self.assertLess(abs(weak.primitive(x-1j*eps, alpha)-expected.conjugate()), 1e-7)

    def test_selected_route(self):
        A, b, alpha, rho = 2., np.exp(.3j), 1.3, .4
        self.assertLess(abs(weak.angular(A,b,alpha,rho,256)-weak.spatial(A,b,alpha,rho)), 1e-9)

    def test_contact_difference(self):
        A, b, alpha, rho = 2., np.exp(.3j), 1.3, .4
        a = A*rho
        g = -2*np.pi*b*a**3/(A*A*(A-b*a)**2)
        gp = -2*np.pi*b*a*a*(3*A-b*a)/(A*A*(A-b*a)**3)
        contact = weak.C/2*(gp*alpha**2+g*alpha**3)*np.exp(-alpha*a)
        observed = weak.angular(A,b,alpha,rho,256)-weak.first_extension(A,b,alpha,rho)
        self.assertLess(abs(observed-contact), 1e-9)


if __name__ == '__main__':
    unittest.main()
