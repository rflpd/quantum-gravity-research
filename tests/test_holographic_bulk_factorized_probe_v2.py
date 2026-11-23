from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_factorized_probe_v2 import Evidence, measure


class FakeCalculator:
    weights = np.array([1.])
    class weight:
        normalization = 1.

    def __init__(self, tensor):
        self.tensor = tensor

    def stress_points(self, *args):
        return self.tensor, np.zeros(1)


def job():
    return dict(z=.6, nodes=[[.6, .1, .2]], volumes=[.1], point=[.8, .3, .4])


@pytest.mark.parametrize('tensor', [np.full((1, 3, 3), np.nan), np.zeros((3, 3))])
def test_bad_arrays_and_failure_receipt_retained(tmp_path, tensor):
    evidence = Evidence(tmp_path/'experiment')
    expected = dict(tensor=np.zeros((1, 3, 3)), square=np.zeros(1), terms=np.zeros((1, 3, 3)))
    with pytest.raises((ValueError, IndexError)):
        try:
            measure(evidence, FakeCalculator(tensor), job(), 32, expected, 'dense', 0)
        except (ValueError, IndexError) as error:
            evidence.fail(error)
            raise
    with np.load(evidence.directory/'field-00-raw.npz', allow_pickle=False) as saved:
        np.testing.assert_array_equal(saved['tensor'], tensor)
    assert (evidence.directory/'failure.json').is_file()
    assert (evidence.directory/'field-00-start.json').is_file()


def test_timed_success_and_tolerance_failure_are_retained(tmp_path):
    expected = dict(tensor=np.zeros((1, 3, 3)), square=np.zeros(1), terms=np.zeros((1, 3, 3)))
    evidence = Evidence(tmp_path/'experiment')
    measure(evidence, FakeCalculator(np.zeros((1, 3, 3))), job(), 32, expected, 'dense', 0)
    assert evidence.rows[0]['repeat'] == 0
    assert (evidence.directory/'field-00-result.json').is_file()
    with pytest.raises(ValueError, match='comparison failed'):
        measure(evidence, FakeCalculator(np.ones((1, 3, 3))), job(), 32, expected, 'dense', 1)
    assert len(evidence.rows) == 2
    assert (evidence.directory/'field-01-result.json').is_file()
