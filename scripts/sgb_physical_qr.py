"""Fixed-baseline physical-source fits; explicitly route the retained QR worker."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import numpy as np
import sgb_nonpolynomial_qr as engine
import sgb_physical_source_cache as cache

ROOT = cache.ROOT
OUT = ROOT/'data/derived/sgb-physical-qr-v1'
PROTOCOL = cache.PROTOCOL
digest = engine.digest
TASKS = [('baseline', arm, run) for arm in ('raw', 'corrected') for run in (0, 1)]


def inputs():
    hashes = {}
    def remember(path):
        name = str(path.relative_to(ROOT))
        if name not in hashes:
            hashes[name] = digest(path)
        return hashes[name]
    def read(path):
        remember(path)
        return json.loads(path.read_text())
    def check(record):
        for name, value in record['hashes'].items():
            assert remember(ROOT/name) == value, name
    for path in (Path(__file__), Path(engine.__file__), Path(cache.__file__),
                 Path(engine.physics.__file__), ROOT/'scripts/sgb_rotating_decay_weights.py'):
        remember(path)
    protocol = read(PROTOCOL)
    assert (protocol['n'], protocol['L']) == (26, 30)
    assert protocol['arms'] == ['raw', 'corrected'] and protocol['repetitions_per_arm'] == 2
    assert protocol['cutoff'] == '1e-11' and protocol['driver'] == 'scipy.linalg.lstsq gelsy'
    source_path = cache.OUT/'sources.npz'
    source_report_path = cache.OUT/'report.json'
    source = read(source_report_path)
    replay = read(cache.OUT/'replay.json')
    assert source['passed'] and not source['pilot'] and source['points'] == 2313
    assert source['conversions_agree'] and not source['failed_indices']
    assert replay['passed'] and replay['returncode'] == 0
    assert remember(source_path) == source['array_sha256'] == replay['array_sha256']
    assert remember(source_report_path) == replay['report_sha256']
    assert remember(Path(cache.__file__)) == replay['script_sha256']
    check(source['manifest'])
    design = ROOT/protocol['design']
    built = read(design.parent/'report.json')
    replay = read(design.parent/'replay.json')
    assert replay['passed'] and replay['returncode'] == 0
    assert replay['final_arrays_compared'] and replay['report_compared']
    assert replay['columns_compared'] == built['complete_columns']
    assert remember(design) == built['array_sha256'] == replay['array_sha256']
    assert remember(ROOT/'scripts/sgb_native_paired_design.py') == replay['script_sha256']
    check(built['manifest'])
    for kind in ('structure', 'action'):
        audit = read(ROOT/f'data/derived/sgb-native-paired-{kind}-check-v1/report.json')
        assert audit['passed']
        check(audit)
    weight_dir = ROOT/'data/derived/sgb-physical-weight-audit-v1'
    weight = read(weight_dir/'report.json')
    assert weight['passed'] and weight['rhs_differs_from_manufactured']
    check(weight)
    assert remember(weight_dir/'rhs.npz') == weight['rhs_sha256']
    with np.load(source_path) as saved, np.load(design) as matrix:
        points, targets = saved['points'], saved['binary64_targets']
        assert np.array_equal(targets, saved['targets'].astype(float))
        assert np.array_equal(points, matrix['points'])
        p = float(1+np.sqrt(1-.85**2))
        scale = engine.physics.frame_scale(points, 4, p).astype(np.longdouble)
        rhs = np.asarray((targets.astype(np.longdouble)*scale/matrix['norms'].astype(np.longdouble)).ravel(), dtype=float)
        assert not np.array_equal(rhs, matrix['rhs'])
    with np.load(weight_dir/'rhs.npz') as saved:
        assert np.array_equal(rhs, saved['rhs'])
    assert rhs.shape == (18504,) and np.isfinite(rhs).all()
    engine.OUT, engine.DESIGNS, engine.RHS = OUT, {'baseline': design}, rhs
    return dict(hashes=hashes, workers=4, tasks=4,
                scope='Actual model Ricci source, fixed baseline and weights. Reuses QR worker only, never previous manufactured RHS. No physical qualification.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--audit', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__ and (not args.verify or args.audit)
    manifest = inputs()
    if not args.audit:
        OUT.mkdir(parents=True, exist_ok=False)
        with (OUT/'manifest.json').open('x') as stream:
            stream.write(json.dumps(manifest, indent=2)+'\n')
        with (OUT/'rhs.npz').open('xb') as stream:
            np.savez_compressed(stream, rhs=engine.RHS)
        with ProcessPoolExecutor(max_workers=4, mp_context=multiprocessing.get_context('fork')) as pool:
            list(pool.map(engine.solve, TASKS))
        assert inputs() == manifest
        return
    assert json.loads((OUT/'manifest.json').read_text()) == manifest
    with np.load(OUT/'rhs.npz') as saved:
        assert np.array_equal(saved['rhs'], engine.RHS)
    reports, solutions, hashes = {}, {}, {}
    for level, arm, run in TASKS:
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
            assert np.isfinite(solutions[label]).all()
        reports[label] = report
        for filename in ('report.json', 'solve.npz', 'diagnostics.npz'):
            hashes[str((directory/filename).relative_to(ROOT))] = digest(directory/filename)
    repeats = {arm: dict(equal=bool(np.array_equal(solutions[f'baseline/{arm}-0'], solutions[f'baseline/{arm}-1'])),
                        max_difference=float(np.max(abs(solutions[f'baseline/{arm}-0']-solutions[f'baseline/{arm}-1']))))
               for arm in ('raw', 'corrected')}
    result = dict(reports=reports, repeats=repeats, hashes=hashes,
                  manifest_sha256=digest(OUT/'manifest.json'),
                  scope='Four actual-source fits retained. Audit verifies inputs, hashes and repeats, not fresh solves or off-grid fields.')
    path = OUT/'comparison.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(repeats, indent=2), flush=True)


if __name__ == '__main__':
    main()
