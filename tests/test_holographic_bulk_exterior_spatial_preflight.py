from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_spatial_preflight import CASES, POINTS, geometry, validate_geometry, radial_measure_check, make_jobs, match_baseline


@pytest.mark.parametrize('case', list(CASES))
def test_geometry_phase_measure_and_distance(case):
    for point in POINTS:
        nodes, volumes = geometry(point, case)
        validate_geometry(point, case, nodes, volumes)
        xy = nodes[:64, 1:]-np.asarray(point)[1:]
        phi = 2*np.pi*np.arange(64)/64
        radius = np.linalg.norm(xy[0])
        np.testing.assert_allclose(xy, radius*np.column_stack((np.cos(phi), np.sin(phi))), rtol=5e-14, atol=5e-14)
        results = radial_measure_check(point, nodes, volumes)
        assert results['volume']['relative'] < 1e-4
        assert results['integrable_kernel']['relative'] < 1e-4
        with pytest.raises(ValueError, match='measure'):
            validate_geometry(point, case, nodes, volumes*.5)
        changed = nodes.copy()
        changed[0, 1] += .001
        with pytest.raises(ValueError, match='coordinates'):
            validate_geometry(point, case, changed, volumes)


def test_crossed_coverage():
    jobs = make_jobs()
    assert len(jobs) == 2688
    assert len({j['key'] for j in jobs}) == len(jobs)
    for case in ('radial6', 'polar6', 'joint6'):
        for source in (48, 64):
            for observer in (0, 1):
                selected = [j for j in jobs if (j['case'], j['source'], j['point_index']) == (case, source, observer)]
                count = selected[0]['total_nodes']
                indices = [i for j in selected for i in j['indices']]
                assert sorted(indices) == list(range(count))


def test_reused_baseline_permutation_and_duplicates():
    nodes, volumes = geometry(POINTS[0], 'baseline')
    value = dict(point=POINTS[0], nodes=nodes[::-1].copy(), volumes=volumes[::-1].copy())
    assert match_baseline(value) == 0.
    value['nodes'][0] = value['nodes'][1]
    with pytest.raises(ValueError, match='geometry'):
        match_baseline(value)
