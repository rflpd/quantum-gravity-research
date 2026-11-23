import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_lapse_pullback_contraction as pullback


class LapsePullbackTests(unittest.TestCase):
    def test_primitive(self):
        y = np.array([-.8, -.2, .1, .7])
        step = 1e-6
        measured = (pullback.primitive(y+step)-pullback.primitive(y-step))/(2*step)
        np.testing.assert_allclose(measured, np.exp(-y*y/(2*.5**2)), rtol=1e-8)

    def test_cap_derivative(self):
        y = np.linspace(-.95*pullback.GAP, -.55*pullback.GAP, 9)
        step = 1e-7
        measured = (pullback.cap_filter(y+step)-pullback.cap_filter(y-step))/(2*step)
        np.testing.assert_allclose(measured, pullback.cap_derivative(y), atol=1e-8)
