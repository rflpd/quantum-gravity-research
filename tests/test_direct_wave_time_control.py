import unittest

import numpy as np
from scipy.integrate import quad

from scripts.direct_wave_time_control import time_filter


class TimeFilterTests(unittest.TestCase):
    def test_against_direct_quadrature(self):
        dt = .125
        t = np.arange(33)*dt
        x = np.exp(-t)+1j*np.sin(t)
        omega = .5-.1j
        result = time_filter(x,dt,omega)
        alpha = .1-.5j
        for index in (0, 9, 24, 32):
            def integrand(s):
                value = np.interp(s,t,x.real)+1j*np.interp(s,t,x.imag)
                return np.exp(-alpha*(s-t[index]))*value
            integral = quad(integrand,t[index],t[-1],complex_func=True,
                            points=t[index+1:-1],epsabs=1e-11)[0]
            self.assertAlmostEqual(abs(result[index]-(x[index]-.2*integral)),0,places=11)

    def test_zero_input(self):
        np.testing.assert_array_equal(time_filter(np.zeros(16,complex),.1,.5-.1j),0)


if __name__=='__main__':
    unittest.main()
