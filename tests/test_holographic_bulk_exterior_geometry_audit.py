import copy

import pytest

from test_holographic_bulk_exterior_source_extension import fixture
from holographic_bulk_exterior_geometry_audit import validate_jobs, validate_transition
import holographic_bulk_exterior_source_continue as continuation


def jobs():
    source, _ = fixture(48)
    result = []
    for original in source:
        for i in (0, 1):
            job = copy.deepcopy(original)
            job.update(key=job['key']+f'-{i}', indices=[i], nodes=[original['nodes'][i]],
                       volumes=[original['volumes'][i]], z=original['nodes'][i][0])
            result.append(job)
    return result


def test_complete_multichunk_geometry():
    validate_jobs(jobs()[::-1], {48})


@pytest.mark.parametrize('kind', ['depth', 'shape', 'volume_shape', 'observer', 'overlap', 'missing', 'point'])
def test_semantic_failures(kind):
    data = jobs()
    if kind == 'depth': data[0]['z'] = .7
    elif kind == 'shape': data[0]['nodes'] = data[0]['nodes'][0]
    elif kind == 'volume_shape': data[0]['volumes'] = 1.
    elif kind == 'observer': data[0]['point_index'] = 2
    elif kind == 'overlap': data[1]['indices'] = data[0]['indices']
    elif kind == 'missing': data.pop()
    elif kind == 'point': data[1]['point'][1] += 1
    with pytest.raises(ValueError): validate_jobs(data, {48})


def test_overlapping_source_transition_rejected():
    with pytest.raises(ValueError): validate_transition(jobs(), jobs())


@pytest.mark.parametrize('which', ['source', 'momentum'])
def test_cancellation_reaches_acceptance_gate(which):
    old_jobs, old_rows = fixture(48)
    new_jobs, new_rows = fixture(64)
    for row in new_rows:
        for order in (('24', '32') if which == 'source' else ('24',)):
            value = row['results'][order]
            value['terms'][0][0][0] += 1
            value['terms'][1][0][0] -= 1
    result = continuation.aggregate(new_rows, new_jobs, old_rows, old_jobs)
    assert result['gates'][which+'_integrated']
    assert not result['gates'][which+'_absolute_node_sum']


def test_zero_total_is_not_an_acceptance():
    old_jobs, old_rows = fixture(48)
    new_jobs, new_rows = fixture(64)
    for row in new_rows:
        for v in row['results'].values():
            v['terms'] = [[[0.]*3 for _ in range(3)] for _ in range(2)]
    result = continuation.aggregate(new_rows, new_jobs, old_rows, old_jobs)
    assert not any(result['gates'].values())
