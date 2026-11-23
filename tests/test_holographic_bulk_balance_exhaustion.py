import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_balance_exhaustion as exhaustion


class ExhaustionDomainTests(unittest.TestCase):
    def test_open_domain_and_full_measure(self):
        jobs,meta=exhaustion.zero_domain_jobs(32)
        R=exhaustion.balance.charge.prepared.BALL
        self.assertTrue(all(j[0]>0 for j in jobs))
        self.assertTrue(all(j[0]**2+j[1]**2<=R*R*(1+1e-14) for j in jobs))
        measure=sum(w for kind,w,_ in meta if kind=='volume')
        self.assertAlmostEqual(measure,np.pi*R*R/2,places=12)
        self.assertEqual(sum(kind=='RT' for kind,_,_ in meta),32)
        self.assertFalse(any(kind=='bottom' for kind,_,_ in meta))


if __name__=='__main__': unittest.main()
