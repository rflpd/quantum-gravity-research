import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_curved_assembly_bounds import assembly_bound


def test_mass_scaling_and_alternatives():
    first = assembly_bound(.005, .4, .06)
    second = assembly_bound(.005, .4, .12)
    for name in ('heat_bound', 'covariance_bound', 'reference_bound',
                 'identity_W1_bound', 'curvature_W1_bound'):
        assert second[name] == pytest.approx(2*first[name])
    assert first['curvature_W1_bound'] >= first['identity_W1_bound'] > 0
    assert assembly_bound(.005, .4, 0)['curvature_W1_bound'] == 0


def test_cutoff_improvement_and_domain():
    fine = assembly_bound(.005, .4, .06366747292040159)
    coarse = assembly_bound(.01, .4, .06366747292040159)
    assert fine['curvature_W1_bound'] < 1e-7*coarse['curvature_W1_bound']
    with pytest.raises(ValueError):
        assembly_bound(0, .4, .06)
