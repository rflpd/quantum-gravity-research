import unittest
import numpy as np
from scripts.cavity_noise_prediction import integrals


class NoisePredictionTest(unittest.TestCase):
    def test_known_power_law_integrals(self):
        values = integrals(32)
        exact = {-2: 11*np.pi**2/20, -1: (27*np.log(3)-32*np.log(2))/8,
                 0: .25, 2: 3/(8*np.pi**2)}
        for a, expected in exact.items():
            tail = 2/np.pi**4*1000**(a-3)/(3-a)
            self.assertLessEqual(values[a]-1e-12, expected)
            self.assertGreaterEqual(values[a]+tail+1e-12, expected)

    def test_discrete_counter_transfer_cancellation(self):
        for m in (1,3,30):
            for f in (.001,.13,.71,1.23):
                box = sum(np.exp(2j*np.pi*f*j) for j in range(m))/m
                discrete = abs((np.exp(2j*np.pi*f*m)-1)*box**2)**2
                full = .5*np.sinc(f)**4*discrete
                reduced = 2*np.sin(np.pi*m*f)**6/(np.pi*m*f)**4
                self.assertAlmostEqual(full,reduced,places=12)


if __name__ == '__main__':
    unittest.main()
