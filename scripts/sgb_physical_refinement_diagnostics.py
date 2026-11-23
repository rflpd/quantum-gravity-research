"""Physical diagnostics for every retained frozen-matrix refinement iterate."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_physical_qr as qr
import sgb_physical_recovery as physical_recovery
import sgb_nonpolynomial_recovery as recovery_engine
import sgb_split_design_fit_v2 as recovery
import sgb_physical_diagnostics as diagnostics
import sgb_factored_fit_probes as physics

ROOT = qr.ROOT
OUT = ROOT/'data/derived/sgb-physical-refinement-diagnostics-v2'
PROTOCOL = ROOT/'docs/sgb_physical_refinement_diagnostics_protocol.json'
LABELS = tuple(f'corrected-iter{i}' for i in range(4))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__
    manifest = qr.inputs()
    protocol = json.loads(PROTOCOL.read_text())
    refinement_dir = ROOT/'data/derived/sgb-physical-refinement-v2'
    refinement_report_path = refinement_dir/'report.json'
    refinement_report = json.loads(refinement_report_path.read_text())
    refinement_archive = refinement_dir/'states.npz'
    assert refinement_report['passed'] and qr.digest(refinement_archive) == refinement_report['array_sha256']
    with np.load(refinement_archive) as saved:
        states, columns = saved['solutions'], saved['columns']
    assert states.shape == (4, 1543) and columns.shape == (1543,)
    paths = {Path(__file__), PROTOCOL, refinement_report_path, refinement_archive,
             Path(physical_recovery.__file__), Path(recovery_engine.__file__),
             Path(recovery.__file__), Path(diagnostics.__file__), Path(physics.__file__)}
    for name, value in refinement_report['hashes'].items():
        assert qr.digest(ROOT/name) == value
        paths.add(ROOT/name)
    for name in ('sgb_contracted_boundary', 'sgb_stable_boundary_profiles', 'sgb_native_horizon',
                 'sgb_factored_infinity', 'sgb_spectral_precision_audit', 'sgb_operator_precision_audit',
                 'sgb_rotating_pilot', 'sgb_rotating_decay_weights', 'sgb_kerr_source',
                 'sgb_source_precision_audit', 'sgb_rotating_fit_diagnostics'):
        paths.add(ROOT/'scripts'/f'{name}.py')
    # Recover each iterate through the same frozen rounded coordinate map.
    map_path = ROOT/'data/derived/sgb-refined-coordinate-map-v1/transform.npz'
    map_report_path = map_path.parent/'report.json'
    map_report = json.loads(map_report_path.read_text())
    assert map_report['rounded']['passed'] and map_report['extended']['passed']
    assert qr.digest(map_path) == map_report['array_sha256']
    paths.update((map_path, map_report_path))
    for name, value in map_report['hashes'].items():
        assert qr.digest(ROOT/name) == value
        paths.add(ROOT/name)
    recovery_engine.STATES = {}
    recovery_reports = {}
    recovery_tasks = []
    for index, label in enumerate(LABELS):
        recovery.MAP = map_path
        recovery.initialize(states[index], columns)
        recovery_engine.STATES[label] = recovery.TRANSFORM, recovery.ALPHAS
        recovery_reports[label] = []
        recovery_tasks += [(label, start, min(start+16, 1592)) for start in range(0, 1592, 16)]
    recovered_rows = {label: [] for label in LABELS}
    with ProcessPoolExecutor(max_workers=32, mp_context=multiprocessing.get_context('fork')) as pool:
        for count, (label, block) in enumerate(pool.map(recovery_engine.recover_block, recovery_tasks), 1):
            recovered_rows[label].extend(block)
            if count % 128 == 0 or count == len(recovery_tasks):
                print(f'{count}/{len(recovery_tasks)} recovery blocks complete', flush=True)
    parameter_sets = {}
    recovery_hashes = {}
    for label, rows in recovered_rows.items():
        assert [row['index'] for row in rows] == list(range(1592))
        assert all(row['passed'] for row in rows)
        report = dict(label=label, count=len(rows), rows=rows,
                      parameters=[row['parameter'] for row in rows],
                      passed=True, eighty_mismatches=sum(not row['eighty_equal'] for row in rows),
                      scope='Recovered frozen-matrix refinement iterate;100/120digits agree70digits,80digit differences retained. Not a new solve or physical accuracy bound.')
        path = OUT/f'{label}.json'
        if args.verify:
            assert json.loads(path.read_text()) == report
        else:
            OUT.mkdir(parents=True, exist_ok=True)
            with path.open('x') as stream:
                stream.write(json.dumps(report, indent=2) + '\n')
        parameter_sets[label] = report['parameters']
        recovery_hashes[path.name] = qr.digest(path)
    # Route the unchanged 48-point evaluator to all retained iterates.
    diagnostics.PARAMETERS = parameter_sets
    diagnostics.LABELS = LABELS
    diagnostics.source.initialize()
    diagnostics.MAPPING = physics.local_maps()[0]
    diagnostics.FN = physics.metric_function()
    fresh = json.loads((ROOT/'docs/sgb_native_fresh_probe_protocol.json').read_text())
    original = json.loads((ROOT/'data/derived/sgb-manufactured-field-v1/report.json').read_text())
    points = [('original', row['x'], row['u']) for row in original['rows']]
    points += [(mode, coordinate, u) for mode, key in (('offgrid', 'offgrid_x_decimal'), ('horizon', 'horizon_epsilon_decimal'))
               for coordinate in fresh[key] for u in fresh['u_decimal']]
    assert len(points) == 48
    diagnostic_rows = []
    tasks = [(index, *point) for index, point in enumerate(points)]
    with ProcessPoolExecutor(max_workers=32, mp_context=multiprocessing.get_context('fork')) as pool:
        for count, row in enumerate(pool.map(diagnostics.evaluate, tasks), 1):
            path = OUT/f'point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text()) == row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row, indent=2) + '\n')
            diagnostic_rows.append(row)
            if count % 12 == 0 or count == len(tasks):
                print(f'{count}/{len(tasks)} diagnostic records complete', flush=True)
    with mp.workdps(100):
        def peak(row, label, key):
            return max(abs(mp.mpf(v)) for row in diagnostic_rows for v in row['pairs']['120'][label][key])
        groups = {'original18': diagnostic_rows[:18], 'offgrid18': diagnostic_rows[18:36]}
        groups.update({f'horizon-{epsilon}': [row for row in diagnostic_rows[36:] if row['coordinate'] == epsilon]
                       for epsilon in fresh['horizon_epsilon_decimal']})
        summaries = {group: {label: {key: mp.nstr(max(max(abs(mp.mpf(v)) for v in row['pairs']['120'][label][key]) for row in chosen), 40)
                                     for key in chosen[0]['pairs']['120'][label]}
                              for label in LABELS} for group, chosen in groups.items()}
        repeats = {label: all(row['pairs']['100'][label] == row['pairs']['120'][label] for row in diagnostic_rows)
                   for label in LABELS}
    hashes = {str(path.relative_to(ROOT)): qr.digest(path) for path in sorted(paths)}
    hashes.update({f'data/derived/sgb-physical-refinement-diagnostics-v1/{name}': value for name, value in recovery_hashes.items()})
    assert hashes == {name: qr.digest(ROOT/name) for name in hashes}
    assert qr.inputs() == manifest
    result = dict(passed=all(row['passed'] for row in diagnostic_rows), failed=[row['index'] for row in diagnostic_rows if not row['passed']],
                  states=list(LABELS), records=len(diagnostic_rows), workers=32, summaries=summaries,
                  precision_repeats=repeats, hashes=hashes,
                  point_hashes={f'point-{row["index"]}.json': qr.digest(OUT/f'point-{row["index"]}.json') for row in diagnostic_rows},
                  recovery_hashes=recovery_hashes,
                  scope='All four frozen physical-matrix refinement iterates evaluated at48 existing coordinates with fresh source and100/120digit40digit agreement. Descriptive comparison only; no best-iterate selection, physical acceptance threshold, convergence or independent validation.')
    report_path = OUT/'report.json'
    if args.verify:
        assert json.loads(report_path.read_text()) == result
    else:
        with report_path.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: value for key, value in result.items() if key not in ('hashes', 'point_hashes', 'recovery_hashes')}, indent=2), flush=True)
    assert result['passed']


if __name__ == '__main__':
    main()
