"""Local, geometry and timing controls for the exterior Fourier candidate."""
import argparse
import json
from pathlib import Path
from time import perf_counter

import numpy as np

from holographic_bulk_cached_collar_integral import (
    ROOT, sha256, digest, write_json, validate_hashes, require_single_threads)
from holographic_bulk_exterior_response_probe import input_hashes
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing
from holographic_bulk_continuum_exterior import ContinuumExterior
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_exterior_geodesic import exterior_nodes


def difference(a, b):
    result = {}
    for name in ('tensor', 'square'):
        absolute = float(np.linalg.norm(np.asarray(a[name])-b[name]))
        norm = float(np.linalg.norm(b[name]))
        result[name] = dict(absolute=absolute, relative=absolute/norm if norm else None,
                            reference_norm=norm)
    return result


def sample(kind, config, z, xy):
    start = perf_counter()
    calc = (ExteriorFourierRing if kind == 'fourier' else ContinuumExterior)(**config)
    calc.weight.normalization = CollarWeight(.04, .4, 36).normalization
    setup = perf_counter()-start
    start = perf_counter()
    if kind == 'fourier':
        tensor, square = calc.stress_points(z, xy)
    else:
        values = [calc.stress(z, *point) for point in xy]
        tensor, square = np.array([v[0] for v in values]), np.array([v[1] for v in values])
    return dict(kind=kind, config=config, z=z, xy=np.asarray(xy).tolist(),
                tensor=tensor.tolist(), square=square.tolist(),
                setup_seconds=setup, evaluation_seconds=perf_counter()-start,
                radial_normalization=calc.weight.normalization,
                source_mass=float(np.sum(calc.weights)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'data/derived/holographic-bulk-exterior-fourier-ring-control-v1')
    args = parser.parse_args()
    require_single_threads()
    hashes = input_hashes()
    names = ['scripts/holographic_bulk_exterior_fourier_ring.py',
             'scripts/holographic_bulk_exterior_fourier_ring_control.py',
             'tests/test_holographic_bulk_exterior_fourier_ring.py',
             'docs/holographic_bulk_exterior_fourier_ring_review_20261015.md',
             'docs/holographic_bulk_exterior_fourier_ring_protocol_20261015.md']
    hashes.update({name: sha256(ROOT/name) for name in names})
    validate_hashes(ROOT, hashes)
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    manifest = dict(sha256=hashes, source_normalization='fixed Q36', numerical_threads=1)
    token = digest(manifest)
    files = {'manifest.json': write_json(out/'manifest.json', manifest)}
    local = {}
    specifications = {
        'fourier16': ('fourier', dict(source=2, order=16, cutoff=128., radial_order=36)),
        'fourier24': ('fourier', dict(source=2, order=24, cutoff=128., radial_order=36)),
        'fourier256': ('fourier', dict(source=2, order=24, cutoff=256., radial_order=36)),
        'transition96': ('fourier', dict(source=2, order=24, cutoff=256., radial_order=36, transition=96)),
        'radial48': ('fourier', dict(source=2, order=24, cutoff=256., radial_order=48)),
        'image20': ('image', dict(source=2, xorder=20, yorder=28, radial_order=36)),
        'image40': ('image', dict(source=2, xorder=40, yorder=48, radial_order=36)),
        'image64': ('image', dict(source=2, xorder=64, yorder=80, radial_order=36)),
    }
    def save(name, row):
        files[name+'.json'] = write_json(out/(name+'.json'), dict(payload=row, input_digest=token, payload_sha256=digest(row)))
        print(name, flush=True)
    for name, (kind, config) in specifications.items():
        local[name] = sample(kind, config, .401, [[.3, .4], [-.2, -.7]])
        save(name, local[name])
    benchmark = {}
    xy = [[.5, .4], [.3, .6], [.1, .4], [.3, .2]]
    for name, kind, config in (
            ('fourier', 'fourier', dict(source=8, order=16, cutoff=128., radial_order=36)),
            ('image', 'image', dict(source=8, xorder=12, yorder=16, radial_order=36)),
            ('image_refined', 'image', dict(source=8, xorder=20, yorder=28, radial_order=36))):
        benchmark[name] = sample(kind, config, .8, xy)
        save('benchmark-'+name, benchmark[name])
    calculators = {order: ExteriorFourierRing(source=8, order=order, cutoff=128.) for order in (16, 24, 32)}
    geometry = []
    for observer in ((.8, .3, .4), (1., 0., 0.)):
        nodes, _ = exterior_nodes(observer, distance=6., radial_order=4, angular_order=4, azimuth=8)
        for index, z in enumerate(np.unique(nodes[:, 0])):
            xy = nodes[nodes[:, 0] == z, 1:]
            values = {}
            for order, calc in calculators.items():
                tensor, square = calc.stress_points(z, xy)
                values[str(order)] = dict(tensor=tensor.tolist(), square=square.tolist())
            row = dict(observer=observer, index=index, z=float(z), xy=xy.tolist(),
                       values=values, order16_to24=difference(values['16'], values['24']),
                       order24_to32=difference(values['24'], values['32']))
            geometry.append(row)
            save(f'geometry-{observer[0]}-{index:02d}', row)
    comparisons = {name: difference(row, local['fourier256']) for name, row in local.items() if name != 'fourier256'}
    def passes(change, threshold):
        return all(v['relative'] is not None and v['relative'] < threshold for v in change.values())
    gates = {name: passes(change, 1e-4) for name, change in comparisons.items()}
    gates['benchmark_match'] = passes(difference(benchmark['fourier'], benchmark['image_refined']), 1e-4)
    gates['geometry16_to24'] = all(passes(row['order16_to24'], 1e-3) for row in geometry)
    gates['geometry24_to32'] = all(passes(row['order24_to32'], 1e-3) for row in geometry)
    validate_hashes(ROOT, hashes)
    validate_hashes(out, files)
    report = dict(local_comparisons=comparisons, benchmark_comparison=difference(benchmark['fourier'], benchmark['image_refined']),
                  benchmark_evaluation_seconds={k: v['evaluation_seconds'] for k, v in benchmark.items()},
                  benchmark_single_sample_ratio=benchmark['image']['evaluation_seconds']/benchmark['fourier']['evaluation_seconds'],
                  geometry=geometry, gates=gates, sha256=hashes, checkpoint_sha256=files, input_digest=token,
                  scope='Candidate evaluator controls only. Coarse direct-image failures retained. '
                        'Different Fourier and image quadratures approximate the same continuous boundary legs. '
                        'Single timing sample at four local points, not a whole-solver speedup. '
                        'No exterior integral, uniform geometry/source accuracy, entropy or novelty claim.')
    write_json(out/'report.json', report)
    print(json.dumps(gates), flush=True)
    if not all(gates.values()):
        raise SystemExit('One or more controls failed; evidence retained.')


if __name__ == '__main__':
    main()
