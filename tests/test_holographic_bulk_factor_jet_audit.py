from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_factor_jet_audit import checked_propagate, coefficient_oracle
from holographic_bulk_factor_jet_bound import coefficient_norms
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing


def test_radial_prefactor_survives_zero_pz_residual():
    result = checked_propagate(.8, np.array([[1., 0., 1., 0.]]), np.array([1.]), 1., 0., 1., 0.)
    assert .5590169943749474 <= result['gradient_error_max'] < .55901699437496


def test_depth_overflow_rejected_before_saturation():
    with pytest.raises(ValueError, match='overflow'):
        checked_propagate(1e200, np.ones((1, 4)), np.ones(1), 1., 1., 0., 0.)


def test_coefficient_oracle_and_changed_norm():
    calc = ExteriorFourierRing(source=2, order=8, cutoff=64., radial_order=12)
    norms = coefficient_norms(calc, (.3, .4))
    assert coefficient_oracle(calc, (.3, .4), norms) == 12
    norms[0, 0] = 0.
    with pytest.raises(ValueError, match='oracle'):
        coefficient_oracle(calc, (.3, .4), norms)
