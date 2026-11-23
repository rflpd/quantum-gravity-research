import copy
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_exterior_midpoint32 as control
from holographic_bulk_exterior_geodesic import exterior_nodes
from holographic_bulk_metric import source_grid
from holographic_bulk_collar_smear_transport import CollarWeight


def fixture():
    aligned = {}
    for source in (48, 64):
        for i, point in enumerate(([.8, .3, .4], [1., 0., 0.])):
            nodes, volumes = exterior_nodes(point, distance=3., radial_order=4, angular_order=4, azimuth=32)
            center = np.asarray(point)[1:]
            xy = nodes[:, 1:]-center
            c, s = np.cos(-np.pi/32), np.sin(-np.pi/32)
            nodes[:, 1:] = xy@np.array([[c, s], [-s, c]])+center
            field = np.tile(np.eye(3), (len(nodes), 1, 1))
            aligned[source, i] = dict(point=point, nodes=nodes, volumes=volumes,
                arrays={str(o): dict(tensor=field.copy(), square=np.ones(len(nodes)),
                                    terms=volumes[:, None, None]*field) for o in (24, 32)})
    jobs = control.make_jobs(aligned)
    rows = []
    for job in jobs:
        field = np.tile(np.eye(3), (len(job['nodes']), 1, 1))
        value = dict(tensor=field.tolist(), square=np.ones(len(field)).tolist(),
                     terms=(np.asarray(job['volumes'])[:, None, None]*field).tolist(),
                     radial_normalization=CollarWeight(.04, .4, 36).normalization,
                     source_mass=float(2*np.sum(source_grid(job['source'], 2*job['source'])[2])))
        rows.append(dict(job=copy.deepcopy(job), results={str(o): copy.deepcopy(value) for o in (24, 32)}))
    return aligned, jobs, rows


def test_multichunk_reconstruction_and_constant_integral():
    aligned, jobs, rows = fixture()
    assert len(jobs) == 256 and all(len(j['nodes']) == 16 for j in jobs)
    result = control.aggregate(rows[::-1], jobs, aligned)
    assert all(result['gates'].values())
    assert max(result['geometry_errors'].values()) < 1e-13


@pytest.mark.parametrize('kind', ['missing', 'duplicate', 'depth', 'phase', 'observer'])
def test_corrupt_geometry_or_coverage(kind):
    aligned, jobs, rows = fixture()
    if kind == 'missing': rows.pop()
    elif kind == 'duplicate': rows.append(rows[0])
    elif kind == 'depth':
        jobs[0]['z'] += .1
        rows[0]['job']['z'] += .1
    elif kind == 'phase':
        jobs[0]['nodes'][0][1] += .01
        rows[0]['job']['nodes'][0][1] += .01
    else:
        for job, row in zip(jobs, rows):
            job['point'][1] += .01
            row['job']['point'][1] += .01
    with pytest.raises(ValueError): control.aggregate(rows, jobs, aligned)


def test_source_cancellation_reaches_gate():
    aligned, jobs, rows = fixture()
    for row in rows:
        if row['job']['source'] == 64:
            for value in row['results'].values():
                value['terms'][0][0][0] += 1
                value['terms'][1][0][0] -= 1
    result = control.aggregate(rows, jobs, aligned)
    assert result['gates']['midpoint32_source_integrated']
    assert not result['gates']['midpoint32_source_absolute_node_sum']
    assert not result['gates']['aligned64_source_absolute_node_sum']
