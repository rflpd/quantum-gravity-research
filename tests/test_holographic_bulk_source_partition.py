import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_continuum_plane_blas import BlasContinuumPlane
from holographic_bulk_source_partition import partition


def test_partition_sum_recovers_fixed_source_without_renormalization():
    config = dict(source=2, order=4, cutoff=32., radial_order=12, transition=24)
    full = BlasContinuumPlane(**config)
    args = (.16, np.array([-.2, .3]), np.array([-.18, .4]))
    expected = full.plane(*args, moment_order=8)
    pieces, masses = [], []
    for i in range(3):
        calc = BlasContinuumPlane(**config)
        masses.append(partition(calc, i, 3)['source_weight'])
        pieces.append(calc.plane(*args, moment_order=8))
    np.testing.assert_allclose(sum(masses), np.sum(full.weights), rtol=1e-14)
    for a, b in zip(expected, [sum(piece[i] for piece in pieces) for i in range(3)]):
        np.testing.assert_allclose(a, b, rtol=1e-11, atol=1e-12)
