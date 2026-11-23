"""Crossed radial/polar geometry and analytic measure checks; no field inference."""
import json

import numpy as np
from scipy.integrate import quad
from scipy.spatial import cKDTree

from holographic_bulk_cached_collar_integral import ROOT, sha256, validate_hashes, write_json
from holographic_bulk_exterior_geodesic import exterior_nodes
from holographic_bulk_exterior_geometry_audit import validate_jobs
from holographic_bulk_exterior_midpoint32 import prerequisites
from holographic_bulk_exterior_fourier_response_replay import read_verified
from holographic_bulk_exterior_source_extension import assemble
from holographic_bulk_exterior_angular_union import combine

CASES = {'baseline': (4, 4), 'radial6': (6, 4), 'polar6': (4, 6), 'joint6': (6, 6)}
POINTS = ((.8, .3, .4), (1., 0., 0.))


def geometry(point, case):
    radial, polar = CASES[case]
    nodes, volumes = exterior_nodes(point, distance=3., radial_order=radial,
                                    angular_order=polar, azimuth=64)
    # Match the accepted aligned64 phase, not a newly shifted midpoint64 grid.
    center = np.asarray(point)[1:]
    angle = -np.pi/64
    rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
    nodes[:, 1:] = (nodes[:, 1:]-center)@rotation.T+center
    return nodes, volumes


def validate_geometry(point, case, nodes, volumes):
    expected, weights = geometry(point, case)
    nodes, volumes = np.asarray(nodes), np.asarray(volumes)
    if nodes.shape != expected.shape or volumes.shape != weights.shape:
        raise ValueError('Wrong crossed geometry shape.')
    if not np.allclose(nodes, expected, rtol=5e-14, atol=5e-14):
        raise ValueError('Wrong crossed geometry coordinates.')
    if not np.array_equal(volumes, weights) or not np.all(volumes > 0):
        raise ValueError('Wrong crossed geometry measure.')
    if not np.all(nodes[:, 0] > .4):
        raise ValueError('Nodes escaped the exterior.')


def radial_measure_check(point, nodes, volumes):
    observer = np.asarray(point)
    cosh = 1+np.sum((nodes-observer)**2, axis=1)/(2*nodes[:, 0]*observer[0])
    r = np.arccosh(cosh)
    if not np.all((r > 0) & (r < 3.)):
        raise ValueError('Invalid geodesic distances.')
    crossing = float(np.log(observer[0]/.4))
    def integrand(t, singular):
        if t == 0:
            return 0.
        low = max(-1., (np.cosh(t)-observer[0]/.4)/np.sinh(t))
        factor = np.exp(-2*t)/t if singular else 1.
        return 2*np.pi*(1-low)*np.sinh(t)**2*factor
    results = {}
    for name, singular in [('volume', False), ('integrable_kernel', True)]:
        exact, error = quad(integrand, 0., 3., args=(singular,), points=[crossing], epsabs=1e-11, epsrel=1e-12)
        value = float(np.sum(volumes*(np.exp(-2*r)/r if singular else 1.)))
        results[name] = dict(numerical=value, reference=exact, reference_error_estimate=error,
                             relative=abs(value-exact)/abs(exact))
    return results


def match_baseline(value):
    expected, volumes = geometry(value['point'], 'baseline')
    actual = np.asarray(value['nodes'])
    if actual.shape != expected.shape:
        raise ValueError('Reused baseline shape differs.')
    distances, indices = cKDTree(actual).query(expected)
    if len(set(indices)) != len(indices) or not np.allclose(actual[indices], expected, rtol=5e-14, atol=5e-14):
        raise ValueError('Reused aligned64 baseline geometry differs.')
    if not np.array_equal(np.asarray(value['volumes'])[indices], volumes):
        raise ValueError('Reused aligned64 baseline measure differs.')
    return float(np.max(distances))


def make_jobs():
    jobs = []
    for case in ('radial6', 'polar6', 'joint6'):
        subset = []
        for source in (48, 64):
            for observer, point in enumerate(POINTS):
                nodes, volumes = geometry(point, case)
                validate_geometry(point, case, nodes, volumes)
                for ring, z in enumerate(np.unique(nodes[:, 0])):
                    indices = np.flatnonzero(nodes[:, 0] == z)
                    for start in range(0, len(indices), 16):
                        ii = indices[start:start+16]
                        subset.append(dict(key=f'{case}-s{source}-{observer}-{ring:02d}-{start:02d}',
                                           case=case, source=source, point_index=observer, point=list(point),
                                           z=float(z), indices=ii.tolist(), total_nodes=len(nodes),
                                           nodes=nodes[ii].tolist(), volumes=volumes[ii].tolist()))
        validate_jobs(subset, {48, 64})
        jobs.extend(subset)
    return jobs


def main():
    prior_name = 'data/derived/holographic-bulk-exterior-midpoint32-v1/report.json'
    prior = json.loads((ROOT/prior_name).read_text())
    validate_hashes(ROOT, prior['sha256'])
    if not all(prior['gates'].values()):
        raise ValueError('Prior angular checks failed.')
    _, aligned32 = prerequisites()
    _, previous_manifest, previous_rows = read_verified(prior_name)
    midpoint32, _ = assemble(previous_rows, previous_manifest['jobs'])
    baseline_errors = {f'{s}-{i}': match_baseline(combine([aligned32[s, i], midpoint32[s, i]], [.5, .5], 64))
                       for s in (48, 64) for i in (0, 1)}
    hashes = dict(prior['sha256'])
    for name in (prior_name, 'scripts/holographic_bulk_exterior_spatial_preflight.py',
                 'tests/test_holographic_bulk_exterior_spatial_preflight.py'):
        hashes[name] = sha256(ROOT/name)
    jobs = make_jobs()
    moments = {case: [radial_measure_check(point, *geometry(point, case)) for point in POINTS] for case in CASES}
    out = ROOT/'data/derived/holographic-bulk-exterior-spatial-preflight-v1'
    out.mkdir(parents=True, exist_ok=False)
    manifest = dict(jobs=jobs, sha256=hashes, cases=CASES, observers=POINTS, azimuth=64,
                    phase='aligned64', distance=3., chunk=16, source=(48, 64), orders=(24, 32))
    checksum = write_json(out/'manifest.json', manifest)
    validate_hashes(ROOT, hashes)
    write_json(out/'report.json', dict(sha256=hashes, manifest_sha256=checksum, jobs=len(jobs), moments=moments,
               baseline_geometry_errors=baseline_errors,
               scope='Geometry preflight only. Analytic radial measure probes do not certify physical tensor quadrature. No fields evaluated. Future acceptance must replay accepted aligned64 baseline and cross source, momentum, radial/polar/joint effects before domain extension.'))
    print(json.dumps(dict(jobs=len(jobs), moments=moments)), flush=True)


if __name__ == '__main__':
    main()
