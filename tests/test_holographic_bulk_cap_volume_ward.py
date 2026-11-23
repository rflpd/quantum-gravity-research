import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_volume_ward as volume


class VolumeWardTests(unittest.TestCase):
    def test_time_profile(self):
        y = np.array([-.25, -.2, -.15])
        _, derivative = volume.time_profile(y)
        step = 1e-6
        measured = (volume.time_profile(y+step)[0]-volume.time_profile(y-step)[0])/(2*step)
        np.testing.assert_allclose(measured, derivative, rtol=1e-8)
        np.testing.assert_allclose(volume.time_profile(np.array([-.4, 0.]))[0], [0., 1.])

    def test_effective_leg_gradient(self):
        point = np.array([[.4, .2, -.2]])
        sx, sy, rho = np.array([-.2, .3]), np.array([-.4, -.7]), np.array([.2, .6])
        _, gradient = volume.effective_leg(point, sx, sy, rho)
        for axis in range(3):
            shift = np.eye(3)[axis][None, :]*1e-5
            measured = (volume.effective_leg(point+shift, sx, sy, rho)[0]-
                        volume.effective_leg(point-shift, sx, sy, rho)[0])/2e-5
            np.testing.assert_allclose(measured, gradient[:, axis], rtol=1e-7)
