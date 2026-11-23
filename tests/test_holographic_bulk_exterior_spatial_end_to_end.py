"""Full geometry/assembly tests with manufactured terms, not physical stress."""
import copy
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_spatial_preflight import geometry, make_jobs, POINTS, radial_measure_check
from holographic_bulk_exterior_spatial_run import aggregate
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid


@pytest.fixture(scope='module')
def manufactured():
    # A volume-weighted identity tests assembly against a separate 1-D integral.
    # Placeholder tensor/square arrays are not claimed to solve any field equation.
    jobs = make_jobs()
    masses = {s: float(2*np.sum(source_grid(s, 2*s)[2])) for s in (48, 64)}
    normalization = CollarWeight(.04, .4, 36).normalization
    baseline = {}
    for source in (48, 64):
        for observer, point in enumerate(POINTS):
            nodes, volumes = geometry(point, 'baseline')
            terms = volumes[:, None, None]*np.eye(3)
            baseline[source, observer] = dict(point=list(point), nodes=nodes, volumes=volumes,
                arrays={o: dict(terms=terms.copy(), tensor=np.zeros_like(terms), square=np.zeros(len(nodes))) for o in ('24', '32')})
    rows = []
    for job in jobs:
        volumes = np.asarray(job['volumes'])
        result = dict(terms=(volumes[:, None, None]*np.eye(3)).tolist(),
                      tensor=np.zeros((len(volumes), 3, 3)).tolist(), square=np.zeros(len(volumes)).tolist(),
                      radial_normalization=normalization, source_mass=masses[job['source']])
        rows.append(dict(job=job, results={o: copy.deepcopy(result) for o in ('24', '32')}))
    return rows, jobs, baseline


def test_full_crossed_assembly_matches_independent_volume(manufactured):
    rows, jobs, baseline = manufactured
    result = aggregate(rows, jobs, baseline)
    assert all(result['gates'].values())
    assert len(result['spatial']) == 20
    assert len(result['mixed']) == 10
    assert len(result['interaction']) == 4
    for case, totals in result['totals'].items():
        for source in (48, 64):
            for observer, point in enumerate(POINTS):
                nodes, volumes = geometry(point, case)
                expected = radial_measure_check(point, nodes, volumes)['volume']['reference']
                value = totals[str(source)][observer]
                assert value['nodes'] == len(nodes)
                for order in ('24', '32'):
                    np.testing.assert_allclose(value['values'][order], np.eye(3)*expected, rtol=7e-7, atol=1e-12)


@pytest.mark.parametrize('kind', ['missing', 'duplicate', 'measure', 'normalization'])
def test_full_assembly_rejects_invalid_evidence(manufactured, kind):
    rows, jobs, baseline = manufactured
    if kind == 'missing':
        changed_rows, changed_jobs = rows[1:], jobs
    elif kind == 'duplicate':
        changed_rows, changed_jobs = rows+[rows[0]], jobs
    else:
        changed_rows, changed_jobs = list(rows), list(jobs)
        changed_rows[0] = copy.deepcopy(rows[0])
        if kind == 'measure':
            changed_rows[0]['job']['volumes'][0] *= .5
            changed_jobs[0] = changed_rows[0]['job']
        else:
            changed_rows[0]['results']['32']['source_mass'] *= 2
    with pytest.raises(ValueError):
        aggregate(changed_rows, changed_jobs, baseline)


def test_finite_wrong_terms_fail_momentum_gate(manufactured):
    rows, jobs, baseline = manufactured
    changed = list(rows)
    changed[0] = copy.deepcopy(rows[0])
    changed[0]['results']['24']['terms'] = (1e6*np.asarray(changed[0]['results']['24']['terms'])).tolist()
    result = aggregate(changed, jobs, baseline)
    assert not result['gates']['radial6_momentum']
    assert not result['gates']['radial6_momentum_absolute_node']
