"""Check angular case semantics independently of the node generator."""
import numpy as np

from holographic_bulk_exterior_geometry_audit import validate_jobs


def validate_cases(jobs, baseline):
    if {j['case'] for j in jobs} != {'rotated8', 'midpoint16'}:
        raise ValueError('Unexpected angular cases.')
    maximum = 0.
    for case in ('rotated8', 'midpoint16'):
        selected = [j for j in jobs if j['case'] == case]
        validate_jobs(selected, {48, 64})
        seen = set()
        for job in selected:
            source, observer, z = job['source'], job['point_index'], job['z']
            key = source, observer, z
            if key in seen:
                raise ValueError('Duplicate angular ring.')
            seen.add(key)
            old = baseline[source, observer]
            if not np.array_equal(job['point'], old['point']):
                raise ValueError('Observer differs from baseline.')
            mask = old['nodes'][:, 0] == z
            ring, weights = old['nodes'][mask], old['volumes'][mask]
            if len(ring) != 8 or not np.all(weights == weights[0]):
                raise ValueError('Baseline is not the declared eight-point ring.')
            center = np.asarray(old['point'])[1:]
            xy = ring[:, 1:]-center
            if case == 'rotated8':
                c, s = np.cos(np.pi/8), np.sin(np.pi/8)
                expected_xy = np.column_stack((c*xy[:, 0]-s*xy[:, 1], s*xy[:, 0]+c*xy[:, 1]))+center
                expected_weights = weights
            else:
                radius = np.linalg.norm(xy[0])
                phi = 2*np.pi*(np.arange(16)+.5)/16
                expected_xy = center+radius*np.column_stack((np.cos(phi), np.sin(phi)))
                expected_weights = np.full(16, weights[0]/2)
            expected_count = len(old['nodes'])*(1 if case == 'rotated8' else 2)
            nodes = np.asarray(job['nodes'])
            if job['total_nodes'] != expected_count or nodes.shape != (len(expected_xy), 3):
                raise ValueError('Wrong angular rule size.')
            error = float(np.max(np.abs(nodes[:, 1:]-expected_xy)))
            maximum = max(maximum, error)
            if not np.allclose(nodes[:, 1:], expected_xy, rtol=5e-14, atol=5e-14):
                raise ValueError('Wrong angular phase, radius or center.')
            if not np.array_equal(job['volumes'], expected_weights):
                raise ValueError('Wrong angular measures.')
        expected = {(source, observer, z) for (source, observer), old in baseline.items()
                    for z in np.unique(old['nodes'][:, 0])}
        if seen != expected:
            raise ValueError('Incomplete angular rings.')
    return dict(maximum_coordinate_difference=maximum, relative_tolerance=5e-14, absolute_tolerance=5e-14,
                weights_exact=True, observers_exact=True,
                scope='Floating coordinate-formula check, not a physical integration error bound.')
