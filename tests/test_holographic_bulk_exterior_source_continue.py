import copy

import pytest

from test_holographic_bulk_exterior_source_extension import fixture
import holographic_bulk_exterior_source_continue as continuation


def test_clone_keeps_geometry_and_old_jobs():
    jobs, _ = fixture(48)
    before = copy.deepcopy(jobs)
    previous, new = continuation.make_jobs(jobs, 64)
    assert previous == 48 and jobs == before
    for a, b in zip(jobs, new):
        for key in ('indices', 'nodes', 'volumes', 'point', 'point_index'):
            assert a[key] == b[key]
        assert b['source'] == 64


@pytest.mark.parametrize('source', [32, 48, True, 64.5])
def test_bad_continuation_rejected(source):
    with pytest.raises(ValueError): continuation.make_jobs(fixture(48)[0], source)


def test_aggregate_and_source_failure():
    old_jobs, old_rows = fixture(48)
    jobs, rows = fixture(64)
    assert all(continuation.aggregate(rows, jobs, old_rows, old_jobs)['gates'].values())
    for row in rows:
        for value in row['results'].values():
            value['terms'][0][0][0] += 1
    result = continuation.aggregate(rows, jobs, old_rows, old_jobs)
    assert not result['gates']['source_integrated']
    assert not result['gates']['source_absolute_node_sum']
    assert result['gates']['momentum_integrated']
