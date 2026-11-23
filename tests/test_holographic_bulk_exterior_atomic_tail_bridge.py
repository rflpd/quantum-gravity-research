from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_atomic_tail_bridge import certify
from holographic_bulk_collar_smear_transport import CollarWeight


def test_actual_atomic_moments_pass_and_precision_stable():
    w = CollarWeight(.04, .4, 36)
    a = w.measure*w.base(w.z)[0]
    for dps in (30, 50):
        result = certify(w.z, a, w.normalization, dps)
        assert all(result['gates'].values())
        assert np.array_equal(result['atomic_weights'], a)
        assert np.array_equal(result['nodes'], w.z)


@pytest.mark.parametrize('kind', ['negative', 'support', 'shape', 'nan', 'precision'])
def test_invalid_measure_rejected(kind):
    nodes, atoms, precision = [.1, .2], [.5, .5], 50
    if kind == 'negative': atoms[0] = -.5
    elif kind == 'support': nodes[0] = .4
    elif kind == 'shape': atoms.pop()
    elif kind == 'nan': nodes[0] = float('nan')
    else: precision = 10
    with pytest.raises(ValueError): certify(nodes, atoms, 1., precision)


def test_large_mass_fails_without_renormalization():
    result = certify([.1, .2], [10., 10.], 1.)
    assert not result['gates']['mass']
    assert not result['gates']['J3']


def test_endpoint_moment_failure_despite_unit_mass():
    result = certify([.399999], [1.], 1.)
    assert result['gates']['mass']
    assert not result['gates']['J1']
