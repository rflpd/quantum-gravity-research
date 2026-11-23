import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_collar_smear_transport as collar


class CollarSmearTests(unittest.TestCase):
    def test_weight_and_derivative(self):
        weight = collar.CollarWeight(.04, .4, 48)
        z = np.array([.03, .15, .25, .35])
        step = 1e-6
        derivative = (weight.base(z+step)[0]-weight.base(z-step)[0])/(2*step)
        np.testing.assert_allclose(derivative, weight.base(z)[1], rtol=1e-8)
        self.assertEqual(weight.base(np.array([.4]))[0][0], 0.)

    def test_transported_weight_modes(self):
        weight = collar.CollarWeight(.04, .4, 64)
        z, measure = weight.z, weight.measure
        w, derivative = weight.base(z)
        values = weight.values(z)
        for p in (.7, 12.):
            A = 2*np.dot(measure*w, -1.5*p*np.cos(p*z)+z*p*p*np.sin(p*z))
            reduced_A = 2*p*np.dot(measure*(values[:, 1]-w), np.cos(p*z))
            D = 2*np.dot(measure*w, z*np.sin(p*z)+z*z*p*np.cos(p*z)/2)
            reduced_D = 2*p*np.dot(measure*values[:, 2], np.cos(p*z))
            np.testing.assert_allclose([A, D], [reduced_A, reduced_D], rtol=1e-9, atol=1e-11)
