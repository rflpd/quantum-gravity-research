import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_continuum_plane import ContinuumPlane
from holographic_bulk_continuum_plane_real import RealContinuumPlane


def test_positive_momentum_pairing_matches_complex_plane():
    slow = ContinuumPlane(source=2)
    fast = RealContinuumPlane(source=2)
    x, y = np.array([-.3, .2]), np.array([-.4, -.18, 0., .18, .4])
    for z in (.16, .8):
        expected = slow.plane(z, x, y, batch=3)
        actual = fast.plane(z, x, y, batch=5)
        for a, b in zip(actual, expected):
            np.testing.assert_allclose(a, b, atol=2e-12, rtol=1e-10)
