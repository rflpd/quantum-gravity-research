import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_continuum_exterior_supplement import periodic_point
from holographic_bulk_local_quantum_ward import LocalContraction


def test_point_fourier_contraction_matches_full_grid_stress():
    calc = LocalContraction(source=2, size=33, length=10.)
    z, i, j = .8, 17, 19
    direct = calc.fields(z)[0][:, :, i, j]
    result = periodic_point(33, 10., (z, calc.xy[i], calc.xy[j]), source=2)
    np.testing.assert_allclose(result['tensor'], direct, rtol=1e-11, atol=1e-13)
