"""Fixed paired QR fits for the frozen manufactured resolution study."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
import os
from pathlib import Path
import numpy as np
import scipy
import scipy.linalg
import sgb_native_resolution_design as build

ROOT = build.ROOT
BASE_OUT = ROOT/'data/derived/sgb-native-resolution-qr-v1'


def solve(task):
    arm, run = task
    directory = OUT/f'{arm}-{run}'
    directory.mkdir(exist_ok=False)
    with np.load(build.OUT/'design.npz') as data:
        a, y, columns = data[f'{arm}_design'], data['rhs'], data[f'{arm}_columns']
    assert a.shape == (18504, FREE) and y.shape == (18504,)
    assert columns.shape == (FREE,) and np.isfinite(columns).all() and (columns > 0).all()
    solution, _, rank, singular = scipy.linalg.lstsq(
        a, y, cond=1e-11, lapack_driver='gelsy', check_finite=True)
    assert singular is None and np.isfinite(solution).all()
    with (directory/'solve.npz').open('xb') as stream:
        np.savez_compressed(stream, solution=solution, columns=columns)
    wide = a.astype(np.longdouble)
    residual = wide@solution.astype(np.longdouble)-y.astype(np.longdouble)
    gradient = wide.T@residual
    assert np.isfinite(residual).all() and np.isfinite(gradient).all()
    with (directory/'diagnostics.npz').open('xb') as stream:
        np.savez_compressed(stream, residual=residual, gradient=gradient)
    libraries = sorted({line.split()[-1] for line in Path('/proc/self/maps').read_text().splitlines()
                        if any(s in line.lower() for s in ('blas', 'lapack', 'atlas', 'gomp', 'omp.so'))
                        and line.split()[-1].startswith('/')})
    paths = [Path(__file__), build.PROTOCOL, build.OUT/'design.npz',
             build.OUT/'report.json', build.OUT/'replay.json', STRUCTURE, ACTION]
    report = dict(level=LEVEL, arm=arm, run=run, rank=int(rank), free=FREE,
                  driver='gelsy', cutoff=1e-11,
                  normalized_max=float(np.max(abs(residual))),
                  residual_l2=float(np.sqrt(np.sum(residual**2))),
                  stationarity_max=float(np.max(abs(gradient))),
                  stationarity_l2=float(np.sqrt(np.sum(gradient**2))),
                  numpy=np.__version__, scipy=scipy.__version__,
                  longdouble_significand_bits=int(np.finfo(np.longdouble).nmant+1),
                  environment={k:os.environ.get(k) for k in
                               ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS')},
                  mapped_library_hashes={p:build.combined.digest(Path(p)) for p in libraries},
                  array_sha256=build.combined.digest(directory/'solve.npz'),
                  diagnostics_sha256=build.combined.digest(directory/'diagnostics.npz'),
                  hashes={str(p.relative_to(ROOT)):build.combined.digest(p) for p in paths},
                  scope='Fixed manufactured QR run. Extended residual/stationarity diagnostics are not exact optimality bounds. No field recovery, physical qualification or convergence claim.')
    (directory/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ('level', 'arm', 'run', 'rank',
                     'normalized_max', 'residual_l2', 'stationarity_max')}), flush=True)
    return report


def main():
    global LEVEL, OUT, STRUCTURE, ACTION, FREE
    parser = argparse.ArgumentParser()
    parser.add_argument('--level', choices=('low', 'high'), required=True)
    parser.add_argument('--audit', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert not args.verify or args.audit
    LEVEL = args.level
    OUT = BASE_OUT/LEVEL
    build.OUT = build.BASE_OUT/LEVEL
    STRUCTURE = ROOT/'data/derived/sgb-native-resolution-structure-check-v1'/LEVEL/'report.json'
    ACTION = ROOT/'data/derived/sgb-native-resolution-action-check-v1'/LEVEL/'report.json'
    report = json.loads((build.OUT/'report.json').read_text())
    manifest = report['manifest']
    protocol = json.loads(build.PROTOCOL.read_text())
    assert manifest['level'] == LEVEL
    assert manifest['n'] == protocol['levels'][LEVEL]['n']
    assert manifest['lmax'] == protocol['levels'][LEVEL]['lmax']
    assert protocol['solver'] == 'scipy.linalg.lstsq lapack_driver=gelsy, cond=1e-11; two retained runs per arm'
    FREE = manifest['shape'][1]
    assert report['complete_columns'] == FREE
    for name, value in manifest['hashes'].items():
        assert build.combined.digest(ROOT/name) == value
    data = build.OUT/'design.npz'
    receipt = json.loads((build.OUT/'replay.json').read_text())
    assert receipt['passed'] and receipt['returncode'] == 0
    assert receipt['columns_compared'] == FREE
    assert receipt['final_arrays_compared'] and receipt['report_compared']
    assert receipt['array_sha256'] == report['array_sha256'] == build.combined.digest(data)
    assert receipt['script_sha256'] == build.combined.digest(Path(build.__file__))
    for path in (STRUCTURE, ACTION):
        checked = json.loads(path.read_text())
        assert checked['passed'] and checked['level'] == LEVEL
        for name, value in checked['hashes'].items():
            assert build.combined.digest(ROOT/name) == value
    tasks = [(arm, run) for arm in ('raw', 'corrected') for run in (0, 1)]
    if not args.audit:
        OUT.mkdir(parents=True, exist_ok=False)
        with ProcessPoolExecutor(max_workers=4, mp_context=multiprocessing.get_context('fork')) as pool:
            list(pool.map(solve, tasks))
        return
    reports, solutions = {}, {}
    paths = [Path(__file__), build.PROTOCOL, STRUCTURE, ACTION, build.OUT/'replay.json']
    for arm, run in tasks:
        label = f'{arm}-{run}'
        directory = OUT/label
        saved_report = json.loads((directory/'report.json').read_text())
        assert saved_report['level'] == LEVEL and saved_report['free'] == FREE
        assert saved_report['arm'] == arm and saved_report['run'] == run
        for name, value in saved_report['hashes'].items():
            assert build.combined.digest(ROOT/name) == value
        assert build.combined.digest(directory/'solve.npz') == saved_report['array_sha256']
        assert build.combined.digest(directory/'diagnostics.npz') == saved_report['diagnostics_sha256']
        with np.load(directory/'solve.npz') as saved:
            solutions[label] = saved['solution']
        reports[label] = saved_report
        paths.extend((directory/'report.json', directory/'solve.npz', directory/'diagnostics.npz'))
    comparisons = {arm:dict(repeats_equal=bool(np.array_equal(
                           solutions[f'{arm}-0'], solutions[f'{arm}-1'])),
                           max_solution_difference=float(np.max(abs(
                           solutions[f'{arm}-0']-solutions[f'{arm}-1']))))
                   for arm in ('raw', 'corrected')}
    result = dict(level=LEVEL, reports=reports, comparisons=comparisons,
                  hashes={str(p.relative_to(ROOT)):build.combined.digest(p) for p in paths},
                  scope='All four prespecified fits retained. Audit rechecks hashes/comparisons, not fresh fits or field validation. Repetition equality is reported, not used to select a winner.')
    path = OUT/'comparison.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(comparisons, indent=2), flush=True)


if __name__ == '__main__':
    main()
