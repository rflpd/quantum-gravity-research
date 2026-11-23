"""Independent boundary stress moments and formal compensated-gauge jets."""

import sys
import unittest
from pathlib import Path

import numpy as np
import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_interior_bridge as bridge


class BridgeBoundarySupplementTests(unittest.TestCase):
    def test_direct_stress_boundary_moments(self):
        nodes,weights = np.polynomial.legendre.leggauss(96)
        nodes,weights = (nodes+1)/2,weights/2
        for x,y in ((0.,0.),(.2,0.),(.5,.1)):
            moment,derivative = np.zeros((2,2)),np.zeros((2,2))
            for u,w in zip(nodes,weights):
                t = u/(1-u)
                source = bridge.source(t,x,y,0.,0.)
                moment += w*t*source/(2*(1-u)**2)
                derivative -= w*source/(t*(1-u)**2)
            bx,by,weight = bridge.realspace.source_nodes(96,192)
            r = np.array([x-bx,y-by])
            rho2 = np.sum(r*r,axis=0)
            expected_derivative = bridge.C*np.pi/16*(
                3*np.eye(2)*np.dot(weight,rho2**-2.5)
                -15*np.einsum('in,jn,n->ij',r,r,weight/rho2**3.5))
            expected = bridge.boundary_metric(x,y)
            self.assertLess(np.linalg.norm(moment-expected)/np.linalg.norm(expected),1e-8)
            self.assertLess(np.linalg.norm(derivative-expected_derivative)/np.linalg.norm(expected_derivative),1e-8)

    def test_compensated_formal_source_jets(self):
        z,x,a,b,c = s.symbols('z x a b C',positive=True)
        j,afp,b0 = [s.Function(name)(x) for name in ('J','Afp','B0')]
        f = a*j/z+b*z*s.diff(j,x,2)
        aa = a*j/z+afp-b*z*s.diff(j,x,2)
        bb = b0-2*a*j*z-afp*z*z+2*b*z**3*s.diff(j,x,2)/3
        sigma = -c*afp/2
        epsilon = -c*s.diff(b0,x)/4
        normal = c*z*aa/2+c*z*z*s.diff(f,z)/2+z*sigma
        tangent = c*s.diff(bb,x)/4+c*z*z*s.diff(f,x)/2+epsilon-z*z*s.diff(sigma,x)/2
        self.assertEqual(s.simplify(normal),0)
        self.assertEqual(s.simplify(tangent-2*c*b*z**3*s.diff(j,x,3)/3),0)


if __name__ == '__main__':
    unittest.main()
