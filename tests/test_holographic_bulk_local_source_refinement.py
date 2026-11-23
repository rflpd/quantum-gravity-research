from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_local_source_refinement import sampled_gate, retain_arrays


def comparison(value):
    result = {name: {'relative': value} for name in ('tensor', 'square', 'terms', 'chunk_sum')}
    result['absolute_node_change_over_chunk_sum'] = value
    return result


@pytest.mark.parametrize('value,expected', [(1e-4, True), (1e-3, False), (.06, False), (None, False), (float('nan'), False)])
def test_explicit_sample_threshold(value, expected):
    assert sampled_gate(comparison(value)) is expected


def test_absolute_node_change_cannot_hide_in_canceling_sum():
    result = comparison(1e-6)
    result['absolute_node_change_over_chunk_sum'] = .1
    assert not sampled_gate(result)


def test_bad_array_evidence_is_retained_immutably(tmp_path):
    artifacts = {}
    tensor = np.full((1, 3, 3), np.nan)
    retain_arrays(tmp_path, artifacts, 'raw.npz', tensor, np.zeros(1))
    with np.load(tmp_path/'raw.npz', allow_pickle=False) as raw:
        np.testing.assert_array_equal(raw['tensor'], tensor)
    assert len(artifacts['raw.npz']) == 64
    with pytest.raises(FileExistsError):
        retain_arrays(tmp_path, artifacts, 'raw.npz', tensor, np.zeros(1))
