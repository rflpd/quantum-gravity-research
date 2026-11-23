from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_spatial_partial_diagnostic import difference, compare_results, require_same_geometry, summarize


def test_zero_reference_does_not_report_zero_relative_error():
    result = difference(np.ones(3), np.zeros(3))
    assert result['absolute'] > 0
    assert result['relative'] is None


@pytest.mark.parametrize('a,b', [(np.ones(2), np.ones(3)), (np.array([np.nan]), np.ones(1)), ([], [])])
def test_bad_arrays_rejected(a, b):
    with pytest.raises(ValueError):
        difference(a, b)


def test_nodewise_changes_survive_cancellation():
    terms = np.stack((np.eye(3), -np.eye(3)))
    low = dict(terms=terms, tensor=terms, square=np.ones(2))
    high = dict(terms=2*terms, tensor=2*terms, square=np.ones(2))
    result = compare_results(low, high)
    assert result['chunk_sum']['absolute'] == 0
    assert result['chunk_sum']['relative'] is None
    assert result['absolute_node_change_sum'] > 0
    assert result['absolute_node_change_over_chunk_sum'] is None


def test_geometry_rejects_changed_volume():
    job = dict(case='joint6', point_index=0, indices=[0], nodes=[[1., 0., 0.]],
               volumes=[.1], point=[2., 0., 0.], z=1., total_nodes=1)
    require_same_geometry(job, dict(job))
    with pytest.raises(ValueError, match='volumes'):
        require_same_geometry(job, dict(job, volumes=[.2]))


def test_source_pairing_missing_and_duplicate_cases():
    job = dict(case='joint6', point_index=0, indices=[0], nodes=[[1., 0., 0.]],
               volumes=[.1], point=[2., 0., 0.], z=1., total_nodes=1)
    result = dict(tensor=[np.eye(3).tolist()], terms=[np.eye(3).tolist()], square=[1.])
    low = dict(job=dict(job, key='low', source=48), results={'24': result, '32': result})
    high = dict(job=dict(job, key='high', source=64), results={'24': result, '32': result})
    assert summarize([low])['unpaired_geometries'] == 1
    both = summarize([low, high])
    assert both['paired_source_chunks'] == 1
    assert both['unpaired_geometries'] == 0
    assert both['source'][0]['comparison']['terms']['absolute'] == 0
    with pytest.raises(ValueError, match='Duplicate'):
        summarize([low, low])
