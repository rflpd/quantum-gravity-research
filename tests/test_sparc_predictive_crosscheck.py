import unittest
import numpy as np
from scripts.sparc_predictive_crosscheck import crosscheck


class PredictiveCrosscheckTests(unittest.TestCase):
    def test_rejects_unsupported_domain(self):
        data = np.ones((3,8))
        for gas,bulge in ((1,1),(-1,0),(0,0)):
            data[:,3] = gas
            data[:,4] = 0
            data[:,5] = bulge
            with self.assertRaisesRegex(ValueError,'positive-force support'):
                crosscheck(data,[20,4,60,5],24,32,128)
