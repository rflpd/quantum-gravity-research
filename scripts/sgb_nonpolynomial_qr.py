"""All frozen non-polynomial fits on the retained three-resolution designs."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import hashlib
import json
import multiprocessing
import os
from pathlib import Path

import numpy as np
import scipy
import scipy.linalg

import sgb_factored_fit_probes as physics
import sgb_nonpolynomial_source_cache as cache

ROOT = cache.ROOT
OUT = ROOT/'data/derived/sgb-nonpolynomial-qr-v1'
PROTOCOL = ROOT/'docs/sgb_nonpolynomial_fit_protocol.json'


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def solve(task):
    level, arm, run = task
    directory = OUT/level/f'{arm}-{run}'
    directory.mkdir(parents=True, exist_ok=False)
    with np.load(DESIGNS[level]) as saved:
        matrix, columns = saved[f'{arm}_design'], saved[f'{arm}_columns']
    assert matrix.shape[0] == len(RHS) and matrix.shape[1] == len(columns)
    solution, _, rank, singular = scipy.linalg.lstsq(matrix, RHS, cond=1e-11,
                                                   lapack_driver='gelsy', check_finite=True)
    assert singular is None and np.isfinite(solution).all()
    wide = matrix.astype(np.longdouble)
    residual = wide@solution.astype(np.longdouble)-RHS.astype(np.longdouble)
    gradient = wide.T@residual
    assert np.isfinite(residual).all() and np.isfinite(gradient).all()
    with (directory/'solve.npz').open('xb') as stream:
        np.savez_compressed(stream, solution=solution, columns=columns)
    with (directory/'diagnostics.npz').open('xb') as stream:
        np.savez_compressed(stream, residual=residual, gradient=gradient)
    libraries = sorted({line.split()[-1] for line in Path('/proc/self/maps').read_text().splitlines()
                        if any(name in line.lower() for name in ('blas', 'lapack', 'atlas', 'gomp', 'omp.so'))
                        and line.split()[-1].startswith('/')})
    report = dict(level=level, arm=arm, run=run, rank=int(rank), free=len(solution),
                  driver='gelsy', cutoff=1e-11, normalized_max=float(np.max(abs(residual))),
                  residual_l2=float(np.sqrt(np.sum(residual**2))),
                  stationarity_max=float(np.max(abs(gradient))),
                  numpy=np.__version__, scipy=scipy.__version__,
                  longdouble_bits=int(np.finfo(np.longdouble).nmant+1),
                  environment={key: os.environ.get(key) for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS')},
                  mapped_library_hashes={path: digest(Path(path)) for path in libraries},
                  manifest_sha256=digest(OUT/'manifest.json'), rhs_sha256=digest(OUT/'rhs.npz'),
                  array_sha256=digest(directory/'solve.npz'), diagnostics_sha256=digest(directory/'diagnostics.npz'),
                  scope='Retained fixed QR result. Training residual and stationarity only, not field accuracy or convergence.')
    with (directory/'report.json').open('x') as stream:
        stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps({key: report[key] for key in ('level', 'arm', 'run', 'rank', 'normalized_max', 'residual_l2', 'stationarity_max')}), flush=True)


def inputs():
    global DESIGNS, RHS
    paths = {Path(__file__), PROTOCOL, Path(physics.__file__), ROOT/'scripts/sgb_rotating_decay_weights.py'}
    memo = {}
    def remember(path):
        path = Path(path)
        paths.add(path)
        if path not in memo:
            memo[path] = digest(path)
        return memo[path]
    def check_hashes(report):
        for name, expected in report['hashes'].items():
            assert remember(ROOT/name) == expected, name
    protocol = json.loads(PROTOCOL.read_text())
    assert protocol['cutoff'] == '1e-11' and protocol['arms'] == ['raw', 'corrected']
    assert protocol['repetitions_per_arm'] == 2
    source = ROOT/protocol['source_cache']
    source_report_path = source.parent/'report.json'
    source_receipt_path = source.parent/'replay.json'
    source_report = json.loads(source_report_path.read_text())
    receipt = json.loads(source_receipt_path.read_text())
    assert source_report['passed'] and source_report['points'] == 2313 and source_report['pilot_exact']
    assert receipt['passed'] and receipt['returncode'] == 0
    assert remember(source) == receipt['array_sha256'] == source_report['array_sha256']
    assert remember(source_report_path) == receipt['report_sha256']
    assert remember(Path(cache.__file__)) == receipt['script_sha256']
    remember(source_receipt_path)
    check_hashes(source_report['manifest'])
    audit_path = ROOT/'data/derived/sgb-nonpolynomial-weight-audit-v1/report.json'
    audit = json.loads(audit_path.read_text())
    assert audit['passed']
    remember(audit_path)
    check_hashes(audit)
    with np.load(source) as saved:
        points = saved['points']
        targets = np.array([[float(Fraction(v)) for v in row] for row in saved['exact_targets']])
        assert np.array_equal(targets, saved['targets'].astype(float))
    DESIGNS = {}
    rhs_candidates = []
    for level in protocol['levels']:
        name = level['name']
        path = ROOT/level['design']
        report_path, receipt_path = path.parent/'report.json', path.parent/'replay.json'
        built = json.loads(report_path.read_text())
        replay = json.loads(receipt_path.read_text())
        assert replay['passed'] and replay['returncode'] == 0
        assert replay['final_arrays_compared'] and replay['report_compared']
        assert replay['columns_compared'] == built['complete_columns']
        assert remember(path) == replay['array_sha256'] == built['array_sha256']
        script = ROOT/'scripts'/('sgb_native_paired_design.py' if name == 'baseline' else 'sgb_native_resolution_design.py')
        assert remember(script) == replay['script_sha256']
        check_hashes(built['manifest'])
        remember(report_path)
        remember(receipt_path)
        for check in ('structure', 'action'):
            directory = (ROOT/f'data/derived/sgb-native-paired-{check}-check-v1' if name == 'baseline'
                         else ROOT/f'data/derived/sgb-native-resolution-{check}-check-v1'/name)
            metadata = json.loads((directory/'report.json').read_text())
            assert metadata['passed']
            remember(directory/'report.json')
            check_hashes(metadata)
        with np.load(path) as saved:
            assert np.array_equal(points, saved['points'])
            norms = saved['norms'].astype(np.longdouble)
            p = float(1+np.sqrt(1-.85**2))
            scale = physics.frame_scale(points, 4, p).astype(np.longdouble)
            rhs_candidates.append(np.asarray((targets.astype(np.longdouble)*scale/norms).ravel(), dtype=float))
        DESIGNS[name] = path
    assert set(DESIGNS) == {'low', 'baseline', 'high'}
    assert all(np.array_equal(rhs_candidates[0], value) for value in rhs_candidates[1:])
    RHS = rhs_candidates[0]
    assert RHS.shape == (18504,) and np.isfinite(RHS).all()
    return dict(hashes={str(path.relative_to(ROOT)): remember(path) for path in sorted(paths)},
                rhs_equal_across_levels=True, workers=12, tasks=12,
                scope='Frozen non-polynomial source/RHS with unchanged qualified designs and weights. No tuned inputs.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--audit', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert not args.verify or args.audit
    assert __debug__
    manifest = inputs()
    tasks = [(level, arm, run) for level in ('low', 'baseline', 'high') for arm in ('raw', 'corrected') for run in (0, 1)]
    if not args.audit:
        OUT.mkdir(parents=True, exist_ok=False)
        with (OUT/'manifest.json').open('x') as stream:
            stream.write(json.dumps(manifest, indent=2)+'\n')
        with (OUT/'rhs.npz').open('xb') as stream:
            np.savez_compressed(stream, rhs=RHS)
        with ProcessPoolExecutor(max_workers=12, mp_context=multiprocessing.get_context('fork')) as pool:
            list(pool.map(solve, tasks))
        return
    assert json.loads((OUT/'manifest.json').read_text()) == manifest
    with np.load(OUT/'rhs.npz') as saved:
        assert np.array_equal(saved['rhs'], RHS)
    reports, solutions, hashes = {}, {}, {}
    for level, arm, run in tasks:
        label = f'{level}/{arm}-{run}'
        directory = OUT/label
        report = json.loads((directory/'report.json').read_text())
        assert (report['level'], report['arm'], report['run']) == (level, arm, run)
        assert report['manifest_sha256'] == digest(OUT/'manifest.json')
        assert report['rhs_sha256'] == digest(OUT/'rhs.npz')
        for filename, key in (('solve.npz', 'array_sha256'), ('diagnostics.npz', 'diagnostics_sha256')):
            assert digest(directory/filename) == report[key]
        with np.load(directory/'solve.npz') as saved:
            solutions[label] = saved['solution']
        reports[label] = report
        for filename in ('report.json', 'solve.npz', 'diagnostics.npz'):
            hashes[str((directory/filename).relative_to(ROOT))] = digest(directory/filename)
    repeats = {f'{level}/{arm}': dict(equal=bool(np.array_equal(solutions[f'{level}/{arm}-0'], solutions[f'{level}/{arm}-1'])),
                                        max_difference=float(np.max(abs(solutions[f'{level}/{arm}-0']-solutions[f'{level}/{arm}-1']))))
               for level in DESIGNS for arm in ('raw', 'corrected')}
    result = dict(reports=reports, repeats=repeats, hashes=hashes,
                  manifest_sha256=digest(OUT/'manifest.json'),
                  scope='All12 outcomes and six repetition comparisons retained. Audit checks input reconstruction and hashes, not fresh solves or off-grid fields.')
    path = OUT/'comparison.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(repeats, indent=2), flush=True)


if __name__ == '__main__':
    main()
