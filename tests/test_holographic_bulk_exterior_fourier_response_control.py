import copy
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_exterior_fourier_response_control as control


def fixture():
    legacy, pilot = dict(jobs=[]), dict(totals={})
    for case in control.CASES:
        pilot['totals'][case] = []
        for index in (0, 1):
            point = [1., 0., 0.]
            legacy['jobs'].append(dict(case=case, point_index=index, point=point, start=0,
                                       config=dict(source=8), nodes=[[.5, 0., 0.], [.6, 0., 0.], [.5, 1., 0.]], volumes=[1., 2., 3.]))
            pilot['totals'][case].append(dict(point=point, source_mass=.063, hTT_over_G=(3*np.diag([1., 2., -3.])).tolist()))
    jobs = control.make_jobs(legacy)
    rows = []
    for j in jobs:
        value = dict(source_mass=.063, radial_normalization=.999,
                     tensor=np.tile(np.eye(3), (len(j['nodes']), 1, 1)).tolist(),
                     square=np.ones(len(j['nodes'])).tolist(),
                     terms=np.tile(np.diag([1., 2., -3.]), (len(j['nodes']), 1, 1)).tolist())
        rows.append(dict(job=copy.deepcopy(j), results={'24': copy.deepcopy(value), '32': copy.deepcopy(value)}))
    return jobs, rows, pilot


def test_nonconsecutive_ring_indices_and_aggregation():
    jobs, rows, pilot = fixture()
    assert jobs[0]['indices'] == [0, 2]
    assert all(control.aggregate(rows[::-1], jobs, pilot)['gates'].values())


@pytest.mark.parametrize('kind', ['duplicate', 'missing', 'indices', 'mass', 'normalization'])
def test_bad_evidence_rejected(kind):
    jobs, rows, pilot = fixture()
    if kind == 'duplicate':
        rows.append(rows[0])
    elif kind == 'missing':
        rows.pop()
    elif kind == 'indices':
        jobs[0]['indices'] = [0, 0]
        rows[0]['job']['indices'] = [0, 0]
    else:
        rows[0]['results']['24']['source_mass' if kind == 'mass' else 'radial_normalization'] *= 2
    with pytest.raises(ValueError):
        control.aggregate(rows, jobs, pilot)
