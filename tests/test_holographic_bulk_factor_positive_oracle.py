from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_factor_positive_oracle import positive_indices


def test_select_positive_legs_in_both_caps_without_changing_weights():
    weights = np.tile([0., .3, .2], 2)
    original = weights.copy()
    assert positive_indices(weights) == [1, 4, 2]
    np.testing.assert_array_equal(weights, original)


def test_reject_degenerate_or_changed_cap_weights():
    for weights in ([0., 1., 0., 1.], [1., 2., 3., 4.], [1., -1., 1., -1.]):
        with pytest.raises(ValueError):
            positive_indices(weights)
