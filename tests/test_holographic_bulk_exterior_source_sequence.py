import copy
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_exterior_source_sequence as scan
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid


def fixture():
    original = [dict(key=f'baseline-{i}', case='baseline', point_index=i, point=[1., 0., 0.],
                     indices=[0, 1], total_nodes=2, source=8) for i in (0, 1)]
    jobs = scan.make_jobs(dict(jobs=original))
    tensor = np.diag([1., 2., -3.])
    reference = dict(totals={name: [dict(values={'32': (2*tensor).tolist()}) for _ in (0, 1)] for name in ('baseline', 'source')})
    rows = []
    for j in jobs:
        value = dict(terms=[tensor.tolist()]*2, tensor=[tensor.tolist()]*2, square=[1., 1.],
                     source_mass=float(2*np.sum(source_grid(j['source'], 2*j['source'])[2])),
                     radial_normalization=CollarWeight(.04, .4, 36).normalization)
        rows.append(dict(job=copy.deepcopy(j), results={str(o): copy.deepcopy(value) for o in (24, 32)}))
    return jobs, rows, reference


def test_reversed_rows_replay_and_no_mutation():
    jobs, rows, reference = fixture()
    before = copy.deepcopy(rows)
    result = scan.aggregate(rows[::-1], jobs, reference)
    assert all(result['gates'].values())
    assert rows == before
    assert result['source_changes']['16_to_24'][0]['absolute'] == 0


@pytest.mark.parametrize('kind', ['duplicate', 'missing', 'indices', 'nan', 'mass', 'q36'])
def test_reject_corrupt_evidence(kind):
    jobs, rows, reference = fixture()
    if kind == 'duplicate':
        rows[1] = rows[0]
    elif kind == 'missing':
        rows.pop()
    elif kind == 'indices':
        jobs[0]['indices'] = [0, 0]
        rows[0]['job']['indices'] = [0, 0]
    elif kind == 'nan':
        rows[0]['results']['32']['terms'][0][0][0] = float('nan')
    else:
        for row in rows:
            for v in row['results'].values():
                v['source_mass' if kind == 'mass' else 'radial_normalization'] *= 2
    with pytest.raises(ValueError):
        scan.aggregate(rows, jobs, reference)


def test_source_failure_is_not_hidden_by_momentum_agreement():
    jobs, rows, reference = fixture()
    for row in rows:
        if row['job']['source'] == 24:
            for v in row['results'].values():
                v['terms'] = (2*np.asarray(v['terms'])).tolist()
    result = scan.aggregate(rows, jobs, reference)
    assert not result['gates']['source16_to24']
    assert result['gates']['momentum_integrated']
