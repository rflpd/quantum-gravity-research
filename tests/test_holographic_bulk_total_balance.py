import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_total_balance as balance


class TotalBalanceTests(unittest.TestCase):
    def test_RT_reduction(self):
        y=.7; R=balance.charge.prepared.BALL
        z,x=R/np.cosh(y),R*np.tanh(y)
        values=balance.jets(z,x,32,64,24)
        old=balance.charge.fields(y,32,64,24)
        for value,key in [(values[0],'hp'),(values[1],'dhp'),(values[3],'hc'),(values[4],'dhc'),(values[6],'v'),(values[7],'dv')]:
            np.testing.assert_allclose(value,old[key],atol=1e-12,rtol=1e-10)

    def test_local_sourced_identity(self):
        z,x=.23,-.08; h=5e-5
        value=balance.point(z,x)
        dq=(balance.point(z+h,x)[5]-balance.point(z-h,x)[5]-balance.point(z,x+h)[4]+balance.point(z,x-h)[4])/(2*h)
        self.assertLess(abs(value[0]-dq+value[1]-value[2]),1e-10)


if __name__=='__main__': unittest.main()
