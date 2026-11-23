"""Frozen nonzero-boundary fits using the retained QR worker and certified sources."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import numpy as np

import sgb_nonpolynomial_qr as engine
import sgb_nonzero_boundary_source_cache as cache

ROOT = engine.ROOT
OUT = ROOT/'data/derived/sgb-nonzero-boundary-qr-v1'
PROTOCOL = ROOT/'docs/sgb_nonzero_boundary_fit_protocol.json'
digest = engine.digest


def inputs():
    paths = {Path(__file__), Path(engine.__file__), PROTOCOL, Path(engine.physics.__file__),
             ROOT/'scripts/sgb_rotating_decay_weights.py'}
    memo = {}
    def remember(path):
        paths.add(path)
        if path not in memo:
            memo[path] = digest(path)
        return memo[path]
    def check(report):
        for name, value in report['hashes'].items():
            assert remember(ROOT/name) == value, name
    protocol = json.loads(PROTOCOL.read_text())
    assert protocol['cutoff'] == '1e-11' and protocol['driver'] == 'scipy.linalg.lstsq gelsy'
    assert protocol['arms'] == ['raw', 'corrected'] and protocol['repetitions_per_arm'] == 2
    source, binary = ROOT/protocol['source_cache'], ROOT/protocol['binary64_source']
    source_report_path = source.parent/'report.json'
    receipt_path = source.parent/'replay.json'
    source_report = json.loads(source_report_path.read_text())
    receipt = json.loads(receipt_path.read_text())
    assert source_report['passed'] and source_report['pilot_exact'] and source_report['points'] == 2313
    assert receipt['passed'] and receipt['returncode'] == 0
    assert remember(source) == source_report['array_sha256'] == receipt['array_sha256']
    assert remember(source_report_path) == receipt['report_sha256']
    assert remember(Path(cache.__file__)) == receipt['script_sha256']
    remember(receipt_path)
    check(source_report['manifest'])
    rounding_path = binary.parent/'report.json'
    rounding = json.loads(rounding_path.read_text())
    assert rounding['passed'] and rounding['entries'] == 18504 and not rounding['exact_midpoint_failures']
    assert remember(binary) == rounding['array_sha256']
    remember(rounding_path)
    check(rounding)
    weight_path = ROOT/'data/derived/sgb-nonzero-boundary-weight-audit-v1/report.json'
    weight = json.loads(weight_path.read_text())
    assert weight['passed']
    remember(weight_path)
    check(weight)
    with np.load(binary) as saved, np.load(source) as exact:
        points, targets = saved['points'], saved['sources']
        assert np.array_equal(points, exact['points'])
        assert np.array_equal(targets, exact['targets'].astype(float))
    designs, right_sides = {}, []
    for level in protocol['levels']:
        name = level['name']
        path = ROOT/level['design']
        report_path, replay_path = path.parent/'report.json', path.parent/'replay.json'
        report = json.loads(report_path.read_text())
        replay = json.loads(replay_path.read_text())
        assert replay['passed'] and replay['returncode'] == 0
        assert replay['final_arrays_compared'] and replay['report_compared']
        assert replay['columns_compared'] == report['complete_columns']
        assert remember(path) == replay['array_sha256'] == report['array_sha256']
        script = ROOT/'scripts'/('sgb_native_paired_design.py' if name == 'baseline' else 'sgb_native_resolution_design.py')
        assert remember(script) == replay['script_sha256']
        check(report['manifest'])
        remember(report_path)
        remember(replay_path)
        for kind in ('structure', 'action'):
            directory = (ROOT/f'data/derived/sgb-native-paired-{kind}-check-v1' if name == 'baseline'
                         else ROOT/f'data/derived/sgb-native-resolution-{kind}-check-v1'/name)
            audit_path = directory/'report.json'
            audit = json.loads(audit_path.read_text())
            assert audit['passed']
            remember(audit_path)
            check(audit)
        with np.load(path) as saved:
            assert np.array_equal(points, saved['points'])
            norms = saved['norms'].astype(np.longdouble)
            p = float(1+np.sqrt(1-.85**2))
            scale = engine.physics.frame_scale(points, 4, p).astype(np.longdouble)
            right_sides.append(np.asarray((targets.astype(np.longdouble)*scale/norms).ravel(), dtype=float))
        designs[name] = path
    assert set(designs) == {'low', 'baseline', 'high'}
    assert all(np.array_equal(right_sides[0], row) for row in right_sides[1:])
    assert right_sides[0].shape == (18504,) and np.isfinite(right_sides[0]).all()
    # Explicitly route the unchanged worker; its own main/input loader is not run.
    engine.OUT, engine.DESIGNS, engine.RHS = OUT, designs, right_sides[0]
    return dict(hashes={str(path.relative_to(ROOT)): remember(path) for path in sorted(paths)},
                rhs_equal_across_levels=True, workers=12, tasks=12,
                scope='Nonzero-boundary certified source, frozen protocol and unchanged designs. Reuses QR worker only, not prior polynomial RHS or input loader.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--audit', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__ and (not args.verify or args.audit)
    manifest = inputs()
    tasks = [(level, arm, run) for level in ('low', 'baseline', 'high') for arm in ('raw', 'corrected') for run in (0, 1)]
    if not args.audit:
        OUT.mkdir(parents=True, exist_ok=False)
        with (OUT/'manifest.json').open('x') as stream:
            stream.write(json.dumps(manifest, indent=2)+'\n')
        with (OUT/'rhs.npz').open('xb') as stream:
            np.savez_compressed(stream, rhs=engine.RHS)
        with ProcessPoolExecutor(max_workers=12, mp_context=multiprocessing.get_context('fork')) as pool:
            list(pool.map(engine.solve, tasks))
        return
    assert json.loads((OUT/'manifest.json').read_text()) == manifest
    with np.load(OUT/'rhs.npz') as saved:
        assert np.array_equal(saved['rhs'], engine.RHS)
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
               for level in engine.DESIGNS for arm in ('raw', 'corrected')}
    result = dict(reports=reports, repeats=repeats, hashes=hashes,
                  manifest_sha256=digest(OUT/'manifest.json'),
                  scope='All12 nonzero-boundary fits retained. Audit reconstructs RHS and verifies dependencies, solution hashes and repetition comparisons, not new solves or recovered fields.')
    path = OUT/'comparison.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(repeats, indent=2), flush=True)


if __name__ == '__main__':
    main()
