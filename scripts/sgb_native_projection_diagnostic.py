"""Evaluate retained coefficient projection through the corrected field map."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp

import sgb_native_paired_benchmark as benchmark
import sgb_native_fresh_probes_v2 as fresh

ROOT = benchmark.ROOT
OUT = ROOT/'data/derived/sgb-native-projection-diagnostic-v1'
PROJECTION = ROOT/'data/derived/sgb-manufactured-representation-v1/report.json'
LABELS = ('raw-projection', 'corrected-projection', 'raw-0', 'corrected-0')


def initialize():
    benchmark.initialize()
    parameters = json.loads(PROJECTION.read_text())['parameters']
    benchmark.PARAMETERS = {label: benchmark.PARAMETERS[label] for label in ('raw-0', 'corrected-0')}
    benchmark.PARAMETERS.update({'raw-projection': parameters, 'corrected-projection': parameters})


def evaluate(task):
    kind, point = task
    row = benchmark.evaluate(point) if kind == 'original' else fresh.evaluate(point)
    return dict(kind=kind, record=row)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    projection = benchmark.check(PROJECTION)
    assert projection['recovery_passed'] and projection['precision_equal'] and projection['target_jets_exact']
    assert projection['rank'] == projection['free'] == 1543
    replay_path = PROJECTION.parent/'replay.json'
    replay = json.loads(replay_path.read_text())
    assert replay['passed'] and replay['observed'] == projection
    prior = benchmark.check(benchmark.OUT/'report.json')
    previous_fresh = benchmark.check(fresh.OUT/'report.json')
    assert prior['passed'] and previous_fresh['passed']
    field = benchmark.check(benchmark.FIELD)
    protocol = json.loads(fresh.PROTOCOL.read_text())
    tasks = [('original', (row['x'], row['u'])) for row in field['rows']]
    tasks += [('fresh', (mode, coordinate, u))
              for mode, key in (('offgrid', 'offgrid_x_decimal'), ('horizon', 'horizon_epsilon_decimal'))
              for coordinate in protocol[key] for u in protocol['u_decimal']]
    assert len(tasks) == 48
    paths = [Path(__file__), Path(benchmark.__file__), Path(fresh.__file__), PROJECTION,
             replay_path, benchmark.FIELD, fresh.PROTOCOL, benchmark.OUT/'report.json', fresh.OUT/'report.json']
    for prior_report in (projection, prior, previous_fresh):
        paths.extend(ROOT/name for name in prior_report['hashes'])
    hashes = {str(path.relative_to(ROOT)): benchmark.digest(path) for path in set(paths)}
    with ProcessPoolExecutor(max_workers=32, initializer=initialize) as pool:
        rows = list(pool.map(evaluate, tasks))
    assert all(row['record']['passed'] for row in rows)
    for index, row in enumerate(rows):
        reference = prior['rows'][index] if index < 18 else previous_fresh['rows'][index-18]
        for digits in ('100', '120'):
            for label in ('raw-0', 'corrected-0'):
                assert row['record']['pairs'][digits][label] == reference['pairs'][digits][label]
    groups = {'original18': rows[:18], 'offgrid18': rows[18:36]}
    groups.update({f'horizon-{epsilon}': [row for row in rows[36:] if row['record']['coordinate'] == epsilon]
                   for epsilon in protocol['horizon_epsilon_decimal']})
    with mp.workdps(100):
        def peak(row, label, key):
            return max(abs(mp.mpf(v)) for v in row['record']['pairs']['120'][label][key])
        summary = {group: {label: {key: mp.nstr(max(peak(row, label, key) for row in subset), 40)
                                  for key in subset[0]['record']['pairs']['120'][label]}
                           for label in LABELS} for group, subset in groups.items()}
        comparison = {}
        for group, subset in groups.items():
            comparison[group] = {}
            for key in subset[0]['record']['pairs']['120']['corrected-0']:
                signs = [mp.sign(peak(row, 'corrected-projection', key)-peak(row, 'corrected-0', key)) for row in subset]
                comparison[group][key] = dict(projection_smaller=signs.count(-1), equal=signs.count(0), projection_larger=signs.count(1))
    assert hashes == {name: benchmark.digest(ROOT/name) for name in hashes}
    result = dict(passed=True, rows=rows, summary=summary, corrected_projection_vs_fit=comparison,
                  baseline_records_exact=True, hashes=hashes,
                  scope='Retained coefficient-space QR projection evaluated raw and with current native horizon correction; unchanged target and source-fit parameters. All 48 existing diagnostics, 100/120 digits, 40-digit agreement. One constructive representation, not an optimized corrected-field projection, lower bound, invariant norm or physical-source qualification. Baseline fit records reproduced exactly. No reserved probes used.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(summary=summary, comparison=comparison), indent=2), flush=True)


if __name__ == '__main__':
    main()
