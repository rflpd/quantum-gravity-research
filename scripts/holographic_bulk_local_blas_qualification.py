"""Qualify local BLAS against frozen physical checkpoints, not physical convergence."""
import argparse
import json
from pathlib import Path
import time

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, sha256, validate_hashes, write_json, require_single_threads
from holographic_bulk_exterior_fourier_response_replay import read_verified
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing
from holographic_bulk_euclidean_kernel_fast import contract
from holographic_bulk_local_blas import LocalBlasExterior

REFERENCE = 'data/derived/holographic-bulk-exterior-midpoint32-v1/report.json'


def difference(a, b):
    a, b = np.asarray(a), np.asarray(b)
    error = float(np.linalg.norm(a-b))
    scale = float(np.linalg.norm(b))
    return dict(absolute=error, relative=error/scale if scale else None,
                passed=bool(np.all(np.isfinite(a)) and np.allclose(a, b, rtol=2e-12, atol=2e-14)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--library', type=Path, required=True)
    args = parser.parse_args()
    require_single_threads()
    prior, manifest, rows = read_verified(REFERENCE)
    hashes = dict(prior['sha256'])
    for name in (REFERENCE, 'scripts/holographic_bulk_local_blas.py',
                 'scripts/holographic_bulk_local_blas_qualification.py',
                 'tests/test_holographic_bulk_local_blas.py'):
        hashes[name] = sha256(ROOT/name)
    # Record the explicitly supplied binary and its colocated runtime dependencies.
    libraries = {str(p.resolve()): sha256(p) for p in args.library.parent.glob('*.so*') if p.is_file()}
    if str(args.library.resolve()) not in libraries:
        raise ValueError('Library missing from binary provenance.')
    output = ROOT/'data/derived/holographic-bulk-local-blas-qualification-v1'
    output.mkdir(parents=True, exist_ok=False)
    selected = []
    for source in (48, 64):
        for observer in (0, 1):
            candidates = [r for r in rows if r['job']['source'] == source and r['job']['point_index'] == observer]
            ordered = sorted(candidates, key=lambda r: (r['job']['z'], r['job']['key']))
            selected.extend([ordered[0], ordered[-1]])
    results, timings, artifacts = [], [], {}
    for source in (48, 64):
        for order in (24, 32):
            settings = dict(source=source, order=order, cutoff=128., radial_order=36, transition=64)
            local = LocalBlasExterior(library=args.library, **settings)
            reference = ExteriorFourierRing(**settings)
            for name in ('bx', 'by', 'weights', 'fy', 'k', 'q', 'wk', 'wq', 'momentum'):
                np.testing.assert_array_equal(getattr(local, name), getattr(reference, name))
            assert local.weight.normalization == reference.weight.normalization
            for row in (r for r in selected if r['job']['source'] == source):
                job = row['job']
                nodes, volumes = np.asarray(job['nodes']), np.asarray(job['volumes'])
                start = time.perf_counter()
                tensor, square = local.stress_points(job['z'], nodes[:, 1:])
                elapsed = time.perf_counter()-start
                terms = (16*np.pi*volumes*nodes[:, 0]**4)[:, None, None]*contract(job['point'], nodes, tensor)
                actual = dict(tensor=tensor.tolist(), square=square.tolist(), terms=terms.tolist())
                checks = {k: difference(v, row['results'][str(order)][k]) for k, v in actual.items()}
                name = job['key']+f'-order{order}.json'
                artifacts[name] = write_json(output/name, dict(job=job, order=order, actual=actual, checks=checks))
                results.append(dict(key=job['key'], order=order, seconds=elapsed, checks=checks))
                print(f'Completed {len(results)}/16 matched checkpoint evaluations', flush=True)
                if source == 64 and order == 32 and row is selected[-2]:
                    for repeat in range(3):
                        measured = {}
                        # Alternate execution order to reduce consistent warm-cache bias.
                        sequence = [('reference', reference), ('local', local)]
                        for label, calc in sequence[::1 if repeat % 2 == 0 else -1]:
                            start = time.perf_counter()
                            t, s = calc.stress_points(job['z'], nodes[:, 1:])
                            measured[label] = time.perf_counter()-start
                            if not difference(t, tensor)['passed'] or not difference(s, square)['passed']:
                                raise ValueError('Timed field evaluation mismatch.')
                        timings.append(dict(key=job['key'], repeat=repeat, seconds=measured))
    validate_hashes(ROOT, hashes)
    validate_hashes(Path('/'), libraries)
    validate_hashes(output, artifacts)
    passed = all(c['passed'] for row in results for c in row['checks'].values())
    maps = Path('/proc/self/maps').read_text().splitlines()
    loaded = sorted({line.split()[-1] for line in maps if any(k in line for k in ('libblas', 'libopenblas', 'liblapack', 'libgfortran', 'libquadmath'))})
    report = dict(sha256=hashes, binary_sha256=libraries, checkpoint_sha256=artifacts,
                  config=local.local_blas.config, threads=local.local_blas.lib.openblas_get_num_threads(),
                  loaded_libraries=loaded, results=results, timings=timings, passed=passed,
                  scope='16 matched checkpoint evaluations at selected minimum/maximum depths, source48/64, both observers and orders24/32. Three alternating timing pairs at one ring. Not whole-solver speed, uniform equivalence, quadrature convergence or full metric/entropy.')
    write_json(output/'report.json', report)
    print(json.dumps(dict(passed=passed, timings=timings)), flush=True)
    if not passed:
        raise SystemExit('Backend qualification failed; evidence retained.')


if __name__ == '__main__':
    main()
