import sys
from pathlib import Path
import unittest
import json
import numpy as np
from scipy.integrate import quad
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_weyl_normal_transport as transport


class WeylNormalTransportTests(unittest.TestCase):
    def test_report_serialization(self):
        report = transport.make_report()
        self.assertEqual(json.loads(json.dumps(report)), report)

    def test_radial_amplitudes(self):
        for p, epsilon in ((.7, .08), (12., .04)):
            B, A, D = transport.amplitudes(p, epsilon)
            def integrate(function):
                return quad(lambda s: np.exp(-s)*function(epsilon*s), 0., np.inf,
                            epsabs=1e-11)[0]
            measured_B = 2*integrate(lambda z: p*np.cos(p*z))
            measured_A = 2*integrate(lambda z: -1.5*p*np.cos(p*z)+z*p*p*np.sin(p*z))
            measured_D = 2*integrate(lambda z: z*np.sin(p*z)+.5*z*z*p*np.cos(p*z))
            np.testing.assert_allclose([measured_B, measured_A, measured_D], [B, A, D], rtol=1e-9)

    def test_gradient_integral(self):
        k, epsilon = .8, .04
        def integrand(t):
            p = t/epsilon
            B, _, D = transport.amplitudes(p, epsilon)
            return B*D/(p*p+k*k)/epsilon
        measured = quad(integrand, 0., np.inf, epsabs=1e-12)[0]
        self.assertAlmostEqual(measured, transport.gradient_integral(k, epsilon), places=10)

    def test_fg_collar_metric(self):
        z, x, y = coords = sp.symbols('z x y', positive=True)
        sigma = x*x+x*y+2*y*y
        g = sp.eye(3)/z**2
        xi = [-z*sigma, z*z*sp.diff(sigma, x)/2, z*z*sp.diff(sigma, y)/2]
        lie = sp.Matrix(3, 3, lambda a, b: sum(
            xi[c]*sp.diff(g[a, b], coords[c])+g[c, b]*sp.diff(xi[c], coords[a])+
            g[a, c]*sp.diff(xi[c], coords[b]) for c in range(3)))
        for a in range(3):
            self.assertEqual(sp.simplify(lie[0, a]), 0)
        for a in (1, 2):
            for b in (1, 2):
                expected = 2*sigma*g[a, b]+sp.diff(sigma, coords[a], coords[b])
                self.assertEqual(sp.simplify(lie[a, b]-expected), 0)
