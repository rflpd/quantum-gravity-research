import numpy as np
import pytest

from test_holographic_bulk_exterior_angular_cross import baseline, fixture
import holographic_bulk_exterior_angular_cross as cross
from holographic_bulk_exterior_angular_geometry_audit import validate_cases


def test_actual_generated_rules_pass():
    base = baseline()
    result = validate_cases(cross.make_jobs(base), base)
    assert result['maximum_coordinate_difference'] < 1e-13


@pytest.mark.parametrize('kind', ['identity', 'phase16', 'weights', 'observer'])
def test_case_semantics_rejected(kind):
    base = baseline()
    jobs = cross.make_jobs(base)
    job = next(j for j in jobs if j['case'] == ('midpoint16' if kind == 'phase16' else 'rotated8'))
    if kind == 'identity':
        job['nodes'] = base[job['source'], job['point_index']]['nodes'][job['indices']].tolist()
    elif kind == 'phase16':
        job['nodes'][0][1] += .01
    elif kind == 'weights': job['volumes'][0] *= 2
    else: job['point'] = [1., .2, .3]
    with pytest.raises(ValueError): validate_cases(jobs, base)


def test_exact_mixed_tensor_and_fine_denominator():
    jobs, rows, old_jobs, old_rows = fixture()
    for row in rows:
        if row['job']['case'] == 'rotated8' and row['job']['source'] == 64:
            for value in row['results'].values(): value['terms'][0][0][0] += 1
    r = cross.aggregate(rows, jobs, old_rows, old_jobs)
    for value in r['mixed_changes']['rotated8']:
        assert np.array_equal(value['tensor'], np.diag([1., 0., 0.]))
        assert value['absolute'] == 1.
        assert value['relative_to_fine64'] == pytest.approx(1/np.sqrt(17))


def test_cancellation_fails_absolute_node_gate_in_cross():
    jobs, rows, old_jobs, old_rows = fixture()
    for row in rows:
        if row['job']['source'] == 64:
            for value in row['results'].values():
                value['terms'][0][0][0] += 1
                value['terms'][1][0][0] -= 1
    r = cross.aggregate(rows, jobs, old_rows, old_jobs)
    assert all(c['source_integrated'] and c['mixed'] and not c['source_absolute_node_sum'] for c in r['gates'].values())
