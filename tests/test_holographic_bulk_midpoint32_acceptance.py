import copy

import numpy as np
import pytest

from test_holographic_bulk_exterior_midpoint32 import fixture
import holographic_bulk_exterior_midpoint32 as control
from holographic_bulk_cached_collar_integral import digest
from holographic_bulk_midpoint32_acceptance import check_envelope, check_prerequisites, REQUIRED


def test_envelope_binds_both_token_and_dependency_map():
    manifest = dict(jobs=[], sha256={'x': 'abc'})
    report = dict(input_digest=digest(manifest), sha256={'x': 'abc'})
    check_envelope(report, manifest)
    for key in ('input_digest', 'sha256'):
        bad = copy.deepcopy(report)
        bad[key] = 'changed'
        with pytest.raises(ValueError): check_envelope(bad, manifest)


@pytest.mark.parametrize('failed', ['rotated8', 'midpoint16', 'union'])
def test_each_component_is_required(failed):
    gates = {key: True for key in REQUIRED}
    cross = dict(gates={key: copy.deepcopy(gates) for key in ('rotated8', 'midpoint16')})
    union = dict(gates=copy.deepcopy(gates))
    check_prerequisites(cross, union)
    target = union['gates'] if failed == 'union' else cross['gates'][failed]
    target['source_absolute_node_sum'] = False
    with pytest.raises(ValueError): check_prerequisites(cross, union)


def test_nonidentical_union_identity_and_mixed_denominator():
    aligned, jobs, rows = fixture()
    for row in rows:
        if row['job']['source'] == 64:
            for v in row['results'].values(): v['terms'][0][0][0] += 1
    result = control.aggregate(rows, jobs, aligned)
    for i in (0, 1):
        old = aligned[64, i]['arrays']['32']['terms'].sum(axis=0)
        new = np.asarray(result['totals']['midpoint32']['64'][i]['values']['32'])
        union = result['totals']['aligned64'][f'64-{i}']['32']
        assert np.allclose(union, (old+new)/2, rtol=1e-14, atol=1e-12)
        delta = new-old
        assert np.allclose(result['mixed'][i]['tensor'], delta, atol=1e-12)
        assert result['mixed'][i]['relative'] == pytest.approx(np.linalg.norm(delta)/np.linalg.norm(new))


def test_midpoint_momentum_cancellation_is_not_hidden():
    aligned, jobs, rows = fixture()
    for row in rows:
        v = row['results']['24']
        v['terms'][0][0][0] += 1
        v['terms'][1][0][0] -= 1
    result = control.aggregate(rows, jobs, aligned)
    assert result['gates']['midpoint32_momentum_integrated']
    assert not result['gates']['midpoint32_momentum_absolute_node_sum']
    assert not result['gates']['aligned64_momentum_absolute_node_sum']
