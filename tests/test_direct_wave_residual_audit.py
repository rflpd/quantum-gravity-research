import unittest
import numpy as np
from scripts.direct_wave_residual_audit import project


class ProjectionTests(unittest.TestCase):
    def test_frozen_coefficient_prediction(self):
        t=np.linspace(-7,15,441)
        poles=[.5-.1j,-.3-.08j]
        residual=(.4+.2j)*np.exp(-1j*poles[0]*(t-5))+.3j*np.exp(-1j*poles[1]*(t-5))
        predicted,info=project(t,residual,t<=5,poles)
        self.assertEqual(info['rank'],2)
        np.testing.assert_allclose(predicted,residual,atol=1e-12)


if __name__=='__main__':
    unittest.main()
