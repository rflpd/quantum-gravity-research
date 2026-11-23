"""Supplementary checks; frozen pilot driver and initial tests stay unchanged."""
import copy
from pathlib import Path
from types import SimpleNamespace
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_exterior_response_probe as probe
from holographic_bulk_exterior_response import integrate_exterior


def fixture():
    jobs = probe.make_jobs(chunk=17)
    rows = []
    for job in jobs:
        fraction = (job['stop']-job['start'])/job['total_nodes']
        rows.append(dict(job=copy.deepcopy(job), source_mass=.063, radial_normalization=.999,
                         hTT_over_G=(fraction*np.diag([1., 2., -3.])).tolist(),
                         sampled_tensor_absolute_integral=fraction*np.sqrt(14)))
    return jobs, rows


def test_multichunk_aggregation_with_short_final_chunks():
    jobs, rows = fixture()
    assert any(j['stop']-j['start'] != 17 for j in jobs)
    result = probe.aggregate(rows[::-1], jobs)
    assert all(result['gates'].values())
    for values in result['totals'].values():
        for value in values:
            np.testing.assert_allclose(value['hTT_over_G'], np.diag([1., 2., -3.]), atol=1e-14)
            assert value['sampled_tensor_absolute_integral'] == pytest.approx(np.sqrt(14))


@pytest.mark.parametrize('kind,match', [('gap', 'Noncontiguous'), ('tail', 'Incomplete')])
def test_coverage_checks_after_identity_matches(kind, match):
    jobs, rows = fixture()
    selected = [i for i, j in enumerate(jobs) if j['case'] == 'baseline' and j['point_index'] == 0]
    index = selected[1] if kind == 'gap' else selected[-1]
    key = 'start' if kind == 'gap' else 'total_nodes'
    jobs[index][key] += 1
    rows[index]['job'][key] += 1
    with pytest.raises(ValueError, match=match):
        probe.aggregate(rows, jobs)


def test_chunked_real_kernel_matches_serial_wrapper(monkeypatch):
    for name in probe.THREAD_VARS:
        monkeypatch.setenv(name, '1')
    class Source:
        weight = SimpleNamespace(radius=.4, normalization=.999)
        weights = np.array([.063])

        def stress(self, z, x, y):
            return np.diag([1., 2., -3.])/z**2, 0.
    source = Source()
    monkeypatch.setattr(probe, 'calculator', lambda config: source)
    jobs = [j for j in probe.make_jobs(chunk=17) if j['case'] == 'baseline' and j['point_index'] == 0]
    rows = [probe.calculate(j, 'supplement') for j in jobs]
    summed = np.sum([r['hTT_over_G'] for r in rows], axis=0)
    serial = integrate_exterior(source, jobs[0]['point'], **jobs[0]['quadrature'])
    np.testing.assert_allclose(summed, serial['hTT_over_G'], rtol=1e-12, atol=1e-12)
