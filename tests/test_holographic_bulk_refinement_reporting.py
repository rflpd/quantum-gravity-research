import json
import runpy
import sys
from pathlib import Path
from unittest.mock import patch

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import entropy_remainder_bounds as common
import holographic_bulk_two_dimensional_probe as probe


class SerialPool:
    def __init__(self, **kwargs):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def map(self, function, configs):
        return map(function, configs)


def test_numpy_gate_serialization_and_case_checkpoints(tmp_path):
    fields = ('heat','covariance','curvature_reference','identity_W1','curvature_W1')
    baseline = tmp_path/'data/derived/holographic-bulk-two-dimensional-probe-v1/spatial257.json'
    baseline.parent.mkdir(parents=True)
    baseline.write_text(json.dumps({key: 1. for key in fields}))
    def fake_calculation(**kwargs):
        return {key: np.float64(1.) for key in fields}
    with patch.object(common, 'ROOT', tmp_path), patch.object(common, 'sha', lambda path:'test-only'), \
         patch.object(probe, 'calculate', fake_calculation), \
         patch('concurrent.futures.ProcessPoolExecutor', SerialPool):
        runpy.run_path(str(ROOT/'scripts/holographic_bulk_two_dimensional_refinement.py'), run_name='__main__')
    folder = tmp_path/'data/derived/holographic-bulk-two-dimensional-refinement-v1'
    report = json.loads((folder/'report.json').read_text())
    assert report['all_gates_pass'] is True
    assert all((folder/f'case{i}.json').exists() for i in range(3))
