import copy
from pathlib import Path
from types import SimpleNamespace
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_exterior_response_probe as probe


def synthetic():
    jobs = probe.make_jobs(chunk=4096)
    rows = [dict(job=j, source_mass=.063, radial_normalization=.999, hTT_over_G=np.diag([1., 2., -3.]).tolist(),
                 sampled_tensor_absolute_integral=4.) for j in jobs]
    return jobs, rows


def test_schedule_and_aggregate():
    jobs, rows = synthetic()
    assert len(jobs) == 18
    report = probe.aggregate(rows[::-1], jobs)
    assert all(report['gates'].values())
    assert report['totals']['baseline'][0]['nodes'] == 256
    rows[2]['hTT_over_G'][0][0] *= 1.1
    assert probe.aggregate(rows, jobs)['gates']['radial'] is False


@pytest.mark.parametrize('kind', ['missing', 'duplicate', 'changed', 'gap'])
def test_checkpoint_coverage_rejected(kind):
    jobs, rows = synthetic()
    rows = copy.deepcopy(rows)
    if kind == 'missing':
        rows.pop()
    elif kind == 'duplicate':
        rows.append(rows[0])
    else:
        rows[0]['job']['start' if kind == 'gap' else 'total_nodes'] += 1
    with pytest.raises(ValueError):
        probe.aggregate(rows, jobs)


def test_worker_source_raising_and_provenance(monkeypatch):
    for name in probe.THREAD_VARS:
        monkeypatch.setenv(name, '1')
    calc = SimpleNamespace(weights=np.array([.2, .3]),
                           weight=SimpleNamespace(normalization=.999),
                           stress=lambda *args: (np.diag([1., 2., -3.]), 0.))
    monkeypatch.setattr(probe, 'calculator', lambda config: calc)
    monkeypatch.setattr(probe, 'contract', lambda point, nodes, tensors: tensors)
    job = dict(config={}, point=[1., 0., 0.], nodes=[[.5, 0., 0.], [2., 0., 0.]], volumes=[3., 7.])
    result = probe.calculate(job, 'test-digest')
    expected = 16*np.pi*(3*.5**4+7*2**4)*np.diag([1., 2., -3.])
    np.testing.assert_allclose(result['hTT_over_G'], expected)
    assert result['source_mass'] == .5
    assert result['input_digest'] == 'test-digest'


def test_radial_refinement_keeps_reference_normalization():
    config = dict(source=2, xorder=2, yorder=2, radial_order=4)
    calc = probe.calculator(tuple(sorted(config.items())))
    assert calc.weight.order == 4
    assert calc.weight.normalization == probe.CollarWeight(.04, .4, 36).normalization
    jobs, rows = synthetic()
    rows[0]['radial_normalization'] *= 2
    with pytest.raises(ValueError, match='normalization'):
        probe.aggregate(rows, jobs)
