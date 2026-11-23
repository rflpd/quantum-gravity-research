import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_continuum_plane import ContinuumPlane


def test_batched_plane_against_point_contractions():
    calc = ContinuumPlane(source=2)
    xs, ys = np.array([.2, .3]), np.array([-.18, 0., .4])
    for z in (.16, .8):
        tensor, square, extra = calc.plane(z, xs, ys, batch=3)
        for i, x in enumerate(xs):
            for j, y in enumerate(ys):
                bulk, s = calc.stress(z, x, y)
                prep, c = calc.preparation(z, x, y) if z <= .4 else (np.zeros((3, 3)), 0.)
                np.testing.assert_allclose(tensor[:, :, i, j], bulk+prep, atol=1e-12, rtol=1e-10)
                np.testing.assert_allclose(square[i, j], s, atol=1e-12, rtol=1e-10)
                np.testing.assert_allclose(extra[i, j], c+z*z*prep[0, 0], atol=1e-12, rtol=1e-10)
