import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_transverse as transverse


class TransverseTests(unittest.TestCase):
    def test_laplacian_polarization(self):
        k, p, ky, wall = .7, 1.3, .4, .04
        ell = k-p
        alpha = 1+wall*wall*p*p/2
        u = 1-alpha
        direct = 2*u*k*ell+2*ky*ky+(u+1)*p*p/2
        graph_plus_transport = k*k+ell*ell+2*ky*ky-alpha*(k+ell)**2/2
        self.assertAlmostEqual(direct, graph_plus_transport, places=14)

    def test_dn_transport(self):
        k, l, ky = .8, -.3, .4
        r, s = np.hypot(k, ky), np.hypot(l, ky)
        generator = -(k+l)/(2*(k-l))
        self.assertAlmostEqual(generator*(s-r), (k+l)**2/(2*(r+s)), places=14)

    def test_source_force_channel(self):
        result = transverse.tangential_control(5)
        self.assertLess(result['ward_error'], 1e-10)
        self.assertLess(result['differences'][-1]['error'], 1e-5)

    def test_invalid_grids(self):
        with self.assertRaises(ValueError):
            transverse.table(.16, [.3], n=15)
        with self.assertRaises(ValueError):
            transverse.kernels(np.array([0., 1.]), .16, 0., .04, 32)


if __name__ == '__main__':
    unittest.main()
