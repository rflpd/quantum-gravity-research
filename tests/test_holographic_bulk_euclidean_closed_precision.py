import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_euclidean_closed_precision import closed_coefficients
from holographic_bulk_euclidean_kernel import precise_coefficients


def test_elementary_high_precision_matches_hypergeometric():
    for x in (1.000000001, 1.005, 1.1, 2., 100., 1000., 1e6):
        a, b = np.array(closed_coefficients(x)), np.array(precise_coefficients(x))
        assert np.linalg.norm(a-b)/np.linalg.norm(b) < 1e-12
