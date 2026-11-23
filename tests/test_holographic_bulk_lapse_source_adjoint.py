"""Independent finite-matrix check of the explicit two-heat-leg response."""
import sys
from pathlib import Path
import unittest

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh,expm,expm_frechet

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_heat_wall import periodic_data,laplacian


class LapseAdjointTests(unittest.TestCase):
    def test_two_legs_and_metric_finite_difference(self):
        derivatives,old,field,j = periodic_data()
        h = np.zeros_like(old)
        h[:,1,1] = .4+.1*field
        L,_ = laplacian(0.,derivatives,h)
        W = np.diag(h[:,1,1]/4)
        F = np.diag(h[:,1,1]/2)
        dL = -W@L-L@W+derivatives[0]@F@derivatives[0]-derivatives[1]@F@derivatives[1]
        vals,vecs = eigh(-L)
        D = (vecs*np.sqrt(np.maximum(vals,0)))@vecs.T
        chi = np.diag(np.linspace(0,1,len(field))**2)
        a = .16**2/2
        H,dH = expm_frechet(a*L,a*dL)
        f = chi@H@field
        direct = 2*f@D@chi@dH@field
        nodes,weights = leggauss(24)
        adjoint = 0.
        for u,w in zip(a*(nodes+1)/2,a*weights/2):
            left = expm((a-u)*L)@chi@D@f
            right = dL@expm(u*L)@field
            adjoint += 2*w*np.dot(left,right)
        self.assertAlmostEqual(adjoint/direct,1.,places=11)
        step = 1e-5
        values = []
        for e in (-step,step):
            Le,_ = laplacian(e,derivatives,h)
            fe = chi@expm(a*Le)@field
            values.append(fe@D@fe)
        self.assertLess(abs((values[1]-values[0])/(2*step)/direct-1),2e-6)


if __name__ == '__main__':
    unittest.main()
