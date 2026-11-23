import copy
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_exterior_source_extension as ext
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid


def fixture(source):
    jobs, rows = [], []
    for i in (0, 1):
        job = dict(key=f'{source}-{i}', source=source, point_index=i, point=[1., 0., 0.],
                   total_nodes=2, indices=[0, 1], nodes=[[.5, 0., 0.], [.6, 0., 0.]], volumes=[1., 1.])
        value = dict(tensor=np.tile(np.eye(3), (2, 1, 1)).tolist(),
                     terms=np.tile(np.eye(3), (2, 1, 1)).tolist(), square=[1., 1.],
                     radial_normalization=CollarWeight(.04, .4, 36).normalization,
                     source_mass=float(2*np.sum(source_grid(source, 2*source)[2])))
        jobs.append(job)
        rows.append(dict(job=copy.deepcopy(job), results={str(o): copy.deepcopy(value) for o in (24, 32)}))
    return jobs, rows


def test_source_and_momentum_aggregate():
    j24, r24 = fixture(24)
    j32, r32 = fixture(32)
    j48, r48 = fixture(48)
    r = ext.aggregate((r32+r48)[::-1], j32+j48, r24, j24)
    assert all(r['gates'].values())


def test_cancellation_is_not_an_acceptance_shortcut():
    jobs, rows = fixture(24)
    a, _ = ext.assemble(rows, jobs)
    b = copy.deepcopy(a[24, 0])
    b['arrays']['32']['terms'][0] += np.eye(3)
    b['arrays']['32']['terms'][1] -= np.eye(3)
    result = ext.compare(a[24, 0], b)
    assert result['integrated']['relative'] == 0
    assert result['absolute_node_change_over_total'] == pytest.approx(1.)


@pytest.mark.parametrize('kind', ['duplicate', 'missing', 'indices', 'mass', 'q36', 'nan', 'shape'])
def test_bad_evidence_rejected(kind):
    jobs, rows = fixture(24)
    if kind == 'duplicate': rows.append(rows[0])
    elif kind == 'missing': rows.pop()
    elif kind == 'indices':
        jobs[0]['indices'] = [0, 0]
        rows[0]['job']['indices'] = [0, 0]
    elif kind == 'nan': rows[0]['results']['32']['square'][0] = float('nan')
    elif kind == 'shape': rows[0]['results']['32']['tensor'] = [1., 2.]
    else:
        for row in rows:
            for v in row['results'].values():
                v['source_mass' if kind == 'mass' else 'radial_normalization'] *= 2
    with pytest.raises(ValueError): ext.assemble(rows, jobs)


def test_changed_geometry_rejected():
    jobs, rows = fixture(24)
    a, _ = ext.assemble(rows, jobs)
    b = copy.deepcopy(a[24, 0])
    b['volumes'][0] *= 2
    with pytest.raises(ValueError): ext.compare(a[24, 0], b)
