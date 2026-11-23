import copy
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_exterior_angular_cross as cross
from holographic_bulk_exterior_geodesic import exterior_nodes
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid


def baseline():
    result = {}
    for source in (48, 64):
        for observer, point in enumerate(([.8, .3, .4], [1., 0., 0.])):
            nodes, volumes = exterior_nodes(point, distance=3., radial_order=4, angular_order=4, azimuth=8)
            result[source, observer] = dict(point=point, nodes=nodes, volumes=volumes)
    return result


def test_rotation_preserves_depth_radius_and_volume():
    base = baseline()
    before = copy.deepcopy(base)
    jobs = cross.make_jobs(base)
    assert len(jobs) == 256
    for job in jobs:
        if job['case'] != 'rotated8': continue
        original = base[job['source'], job['point_index']]
        old = original['nodes'][job['indices']]
        new = np.asarray(job['nodes'])
        assert np.array_equal(old[:, 0], new[:, 0])
        assert np.array_equal(original['volumes'][job['indices']], job['volumes'])
        center = np.asarray(job['point'])[1:]
        assert np.allclose(np.linalg.norm(old[:, 1:]-center, axis=1), np.linalg.norm(new[:, 1:]-center, axis=1), rtol=1e-14, atol=1e-14)
    for key in base: assert np.array_equal(base[key]['nodes'], before[key]['nodes'])


def test_rotation_and_midpoint16_expose_eighth_harmonic():
    phi = 2*np.pi*(np.arange(8)+.5)/8
    assert np.mean(np.cos(8*phi)) == pytest.approx(-1)
    assert np.mean(np.cos(8*(phi+np.pi/8))) == pytest.approx(1)
    fine = 2*np.pi*(np.arange(16)+.5)/16
    assert np.mean(np.cos(8*fine)) == pytest.approx(0, abs=1e-14)


def fixture():
    jobs, rows = [], []
    for case in ('baseline8',)+cross.CASES:
        for source in (48, 64):
            for observer in (0, 1):
                job = dict(key=f'{case}-{source}-{observer}', case=case, source=source, point_index=observer,
                           point=[1., 0., 0.], z=.5, total_nodes=2, indices=[0, 1],
                           nodes=[[.5, 0., 0.], [.5, 1., 0.]], volumes=[1., 1.])
                value = dict(terms=np.tile(np.eye(3), (2, 1, 1)).tolist(), tensor=np.tile(np.eye(3), (2, 1, 1)).tolist(),
                             square=[1., 1.], radial_normalization=CollarWeight(.04, .4, 36).normalization,
                             source_mass=float(2*np.sum(source_grid(source, 2*source)[2])))
                jobs.append(job)
                rows.append(dict(job=copy.deepcopy(job), results={str(o): copy.deepcopy(value) for o in (24, 32)}))
    return jobs[4:], rows[4:], jobs[:4], rows[:4]


def test_aggregate_passes_identical_fields():
    j, r, bj, br = fixture()
    result = cross.aggregate(r[::-1], j, br, bj)
    assert all(v for c in result['gates'].values() for v in c.values())


def test_mixed_source_spatial_change_is_measured():
    j, r, bj, br = fixture()
    for row in r:
        if row['job']['case'] == 'rotated8' and row['job']['source'] == 64:
            for value in row['results'].values(): value['terms'][0][0][0] += 1
    result = cross.aggregate(r, j, br, bj)
    assert not result['gates']['rotated8']['mixed']
    assert not result['gates']['rotated8']['source_integrated']
    assert result['gates']['midpoint16']['mixed']


def test_spatial_failure_with_agreeing_sources():
    j, r, bj, br = fixture()
    for row in r:
        for value in row['results'].values(): value['terms'][0][0][0] += 1
    result = cross.aggregate(r, j, br, bj)
    assert all(c['source_integrated'] and c['mixed'] and not c['spatial'] for c in result['gates'].values())


@pytest.mark.parametrize('kind', ['missing', 'duplicate', 'depth'])
def test_corrupt_evidence_rejected(kind):
    j, r, bj, br = fixture()
    if kind == 'missing': r.pop()
    elif kind == 'duplicate': r.append(r[0])
    else:
        j[0]['z'] = .6
        r[0]['job']['z'] = .6
    with pytest.raises(ValueError): cross.aggregate(r, j, br, bj)
