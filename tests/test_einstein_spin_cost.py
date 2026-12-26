"""Shared-input checks and independent representation changes for E111."""
import json
from pathlib import Path
import sys
import unittest

from flint import arb as R, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_anchor import DATA
from einstein_repair import basis
from einstein_spin_cost import local, limits, unpack, combine


class SpinCost(unittest.TestCase):
    def setUp(self):
        self.previous=ctx.prec
        ctx.dps=205

    def tearDown(self):
        ctx.prec=self.previous

    def test_scalar_columns_against_e38(self):
        rows=unpack()
        older=json.loads(DATA.read_text())
        self.assertEqual(set(rows),set(older)-{'norm','zg'})
        for key,entry in rows.items():
            ref=older[key]
            self.assertTrue(R(entry['raw']).overlaps(R(ref[0])),key)
            self.assertEqual(R(ref[1][0]),-int(key=='threshold'))
            self.assertEqual(len(entry['spins'][0]),225)
            for new,old in zip(entry['spins'][0],ref[1][1:]):
                self.assertTrue(R(new).overlaps(R(old)),key)

    def test_column_parameterization(self):
        for j in range(3):
            vals=[R((-1)**i)/(i+1) for i in range(225)]
            for a,b in [(R(11)/4,R(3)),(R(6),R(9))]:
                p=local((R(-3),vals),j,a,b)
                for x in (R(-1),R(-1)/3,R(0),R(1)):
                    u=((1-x)*a+(1+x)*b)/2 if j else (((1-x)*a.sqrt()+(1+x)*b.sqrt())/2)**2
                    ref=-3+sum(v*t/n for v,t,n in zip(vals,basis(j,u,225),basis(j,R(9),225)))
                    self.assertTrue(p(x).overlaps(ref))
                    self.assertLess(p(x).rad(),R('1e-60'))

    def test_both_signs_and_threshold(self):
        raw,tip,coeff,eps=combine(unpack(),{},1)
        self.assertEqual([int(float(k)) for k,_ in coeff],[-1,2,4])
        self.assertGreater(raw,7*10**9)
        self.assertLess(eps,R('2e-50'))
        with self.assertRaises(AssertionError):
            combine(unpack(),{},0,(0,-1,0))

    def test_signed_packet_average(self):
        from einstein_spin_holdout import vector
        from einstein_spin_control import average
        width=R(1)/10000
        for j in range(3):
            norms=[basis(k,R(3),8) for k in range(3)]
            for ix in (3,120):
                v=vector(j,ix,width,8,norms)
                for d,entry in enumerate(v):
                    col=(R(0),[R(int(i==d)) for i in range(8)])
                    scaled=entry*norms[j][d]/basis(j,R(9),8)[d]
                    self.assertTrue(scaled.overlaps(average(local(col,j,6,9),ix,width)))

    def test_mass_and_edges(self):
        from einstein_spin_control import solve
        weights=solve(R(1)/10000,unpack())
        self.assertTrue(all(x>0 for x in weights))
        self.assertLess(sum(weights[:7]),R('11.30'))

    def test_dual_and_failure_control(self):
        from einstein_spin_dual import minimum, polynomial, verify
        self.assertGreater(verify(),R('1.123e27'))
        # Negative Bernstein coefficient only means failure of this certificate.
        self.assertLess(minimum(polynomial(shift=0)),0)

    def test_checked_point_inequalities(self):
        from einstein_spin_points import observations,WITNESSES,verify
        points=observations()
        rows=unpack()
        fixed,free=json.loads(WITNESSES.read_text())
        self.assertGreater(verify(rows,points,fixed,True),57*R('1.130e27'))
        self.assertGreater(verify(rows,points,free,False),29*R('1.130e27'))
        free['points']['3.05/1']='-1'
        with self.assertRaises(AssertionError):
            verify(rows,points,free,False)
