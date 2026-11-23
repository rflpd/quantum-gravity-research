from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_local_blas_audit import strict_difference, loaded_binary_hashes


@pytest.mark.parametrize('a,b,shape', [([1.], [[1.]], (1,)), ([], [], (0,)),
                                     ([float('nan')], [1.], (1,)), ([1.], [float('inf')], (1,))])
def test_reject_ambiguous_or_nonfinite_comparison(a, b, shape):
    with pytest.raises(ValueError):
        strict_difference(a, b, shape)


def test_real_comparison_and_library_inventory():
    assert strict_difference(np.eye(3), np.eye(3), (3, 3))['passed']
    assert not strict_difference(np.eye(3), np.eye(3)*2, (3, 3))['passed']
    hashes = loaded_binary_hashes()
    assert hashes
    assert all(Path(p).is_absolute() and len(h) == 64 for p, h in hashes.items())
