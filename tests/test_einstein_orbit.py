"""E49 regression tests. Replay both contractions separately."""
import json
from pathlib import Path
import sys
import unittest
import numpy as np
from flint import arb as R, ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_orbit_search as prop
import einstein_orbit_check as cert
from einstein_rank import low_samples
from einstein_first_integer import derivative


class Orbit(unittest.TestCase):
    def setUp(self):
        self.old = ctx.dps
        ctx.dps = 260

    def tearDown(self):
        ctx.dps = self.old

    def test_angular_weights(self):
        p = 2*R.pi()
        polys = cert.polynomials(cert.MODES)
        for d,j in ((R(1),-1),(R(8),1),(R(71)/3,15)):
            for derive in (False,True):
                a = cert.atom(d,j,1,polys,derive)
                b = (derivative if derive else prop.column)(d,j,prop.MODES)
                b.extend(prop.orbit(d,j,derive))
                a[185] *= R(3).sqrt()
                a[186] *= 3
                self.assertEqual(len(a),228)
                for k,pair in enumerate(cert.channels(),187):
                    a[k] /= pair[0][1].sqrt()
                self.assertTrue(all(v.overlaps(w*(-p*d).exp()) for v,w in zip(a,b,strict=True)))

    def test_closed_series_against_direct_sum(self):
        q = (-2*R.pi()).exp()
        for k,x in enumerate(cert.geometric(-q,10)):
            partial = int(k==0)+2*sum(j**k*(-q)**j for j in range(1,60))
            self.assertLess(abs(x-partial),R('1e-130'))
        with self.assertRaises(ValueError):
            cert.geometric(R(1),2)
        a = cert.tower(cert.polynomials(cert.MODES))
        p = 2*R.pi()
        for idx in (99,183,184,185,186,197,227):
            self.assertTrue(a[idx].is_finite())
        # Compare every independent formula with explicit low tower terms.
        s = [R(0)]*228
        for j in range(160):
            for k in range(10,14):
                v = prop.column(R(j+k),j,prop.MODES)+prop.orbit(R(j+k),j)
                w = (1 if j==0 else 2)*(-p*(j+k)).exp()
                s = [x+y*w for x,y in zip(s,v,strict=True)]
        a[185] *= R(3).sqrt()
        a[186] *= 3
        for k,pair in enumerate(cert.channels(),187):
            a[k] /= pair[0][1].sqrt()
        self.assertLess(max(abs(v-w) for v,w in zip(a,s,strict=True)),R('1e-64'))
        self.assertTrue(cert.exterior().contains(0))

    def test_failed_basis_and_correction(self):
        X = np.array([[1.,0.],[0.,1.],[1.,-1.]])
        y = np.array([1.,-0.2])
        use = prop.repair(X,y,np.array([0,1]))
        self.assertTrue(np.all(np.linalg.solve(X[use].T,y)>0))
        with self.assertRaises(ArithmeticError):
            prop.repair(X[:2],y,np.array([0,1]))

    def test_support_and_extension(self):
        data = low_samples()
        grid = set(prop.points())
        for j in (0,1):
            nodes = json.loads((cert.ROOT/f'orbit-nodes-{j}.json').read_text())
            self.assertEqual(len(set(map(tuple,nodes))),228)
            self.assertTrue(set(map(tuple,nodes))<=grid)
            packet = json.loads((cert.ROOT/f'orbit-{j}.json').read_text())
            self.assertEqual(packet['fixed'][1],j)
            v,t = cert.reserved(packet,32)
            self.assertGreater(v,t)
            v,t = cert.reserved(packet,24)
            self.assertLess(abs(v),t)
            self.assertEqual(cert.missing(packet,15,data),[])
            self.assertEqual(cert.missing(packet,18,data),[0,1,3]+([6] if j else []))
            packet['points'][0][0]='18'
            with self.assertRaisesRegex(ValueError,'ambiguous'):
                cert.missing(packet,18,data)


if __name__=='__main__':
    unittest.main()
