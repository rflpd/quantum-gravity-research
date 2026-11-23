"""Known-answer field and nonzero horizon-functional tests of all twelve fits."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path
from types import SimpleNamespace

import mpmath as mp
import numpy as np

import sgb_nonpolynomial_diagnostics as engine
import sgb_nonzero_boundary_target as target
import sgb_nonzero_boundary_recovery as recovered
import sgb_native_horizon as native
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction

ROOT = recovered.ROOT
OUT = ROOT/'data/derived/sgb-nonzero-boundary-diagnostics-v1'
PROTOCOL = ROOT/'docs/sgb_nonzero_boundary_evaluation_protocol.json'
digest = recovered.qr.digest


def reference(a, r, u, p):
    return target.jets(r, u, a, 1+mp.sqrt(1-a*a), mp.mpf(1), mp.mpf(1)/10)


def boundary(task):
    level, index, us = task
    n, lmax = engine.DEGREES[level]
    pairs, structural = {}, {}
    for digits in (100, 120):
        with mp.workdps(digits):
            a, p, u = mp.mpf(float(.85)), mp.mpf(float(1+np.sqrt(1-.85**2))), mp.mpf(us)
            root = 1+mp.sqrt(1-a*a)
            expected = [mp.mpf(0), mp.mpf(1)/10, -(1-1/root)/2]
            values, checks = {}, {}
            for label in engine.LABELS:
                parameters = engine.PARAMETERS[level][label]
                jets = engine.physics.jets(parameters, n, lmax, p/root, u, p)
                if label.startswith('corrected'):
                    profiles = BoundaryProfiles(parameters, n, lmax, p, a, root)
                    jets = [v+w for v, w in zip(jets, correction(profiles.profiles(u), root, root))]
                actual = native.quantities(jets, a, root, u)
                errors = [v-w for v, w in zip(actual, expected)]
                values[label] = dict(values=[mp.nstr(v, 80) for v in actual],
                                     errors=[mp.nstr(v, 80) for v in errors],
                                     c_error=mp.nstr(mp.mpf(parameters[0])-1, 80))
                if label.startswith('corrected'):
                    differences = [abs(actual[0]), abs(actual[1]-profiles.reference[1]), abs(actual[2]-profiles.reference[2])]
                    checks[label] = [mp.nstr(v, 40) for v in differences]
            pairs[str(digits)], structural[str(digits)] = values, checks
    with mp.workdps(120):
        precision = {}
        for label in engine.LABELS:
            first, second = pairs['100'][label], pairs['120'][label]
            differences = [abs(mp.mpf(a)-mp.mpf(b))/(1+abs(mp.mpf(b)))
                           for a, b in zip(first['errors']+[first['c_error']], second['errors']+[second['c_error']])]
            precision[label] = mp.nstr(max(differences), 40)
        passed = all(mp.mpf(v) < mp.mpf('1e-70') for v in precision.values())
        passed = passed and all(mp.mpf(v) < mp.mpf('1e-70') for values in structural.values() for row in values.values() for v in row)
    return dict(level=level, index=index, u=us, pairs=pairs, structural=structural,
                cross_precision_max=precision, passed=passed)


def initialize():
    report_path = recovered.OUT/'report.json'
    report = json.loads(report_path.read_text())
    routing_path = recovered.OUT/'routing.json'
    routing = json.loads(routing_path.read_text())
    assert report['passed'] and routing['passed'] and routing['report_sha256'] == digest(report_path)
    paths = {Path(__file__), Path(engine.__file__), Path(target.__file__), PROTOCOL,
             report_path, routing_path, recovered.qr.PROTOCOL, engine.FIELD, engine.FRESH}
    for metadata in (report, routing):
        for name, value in metadata['hashes'].items():
            assert digest(ROOT/name) == value
            paths.add(ROOT/name)
    for name, value in report['file_hashes'].items():
        assert digest(recovered.OUT/name) == value
        paths.add(recovered.OUT/name)
    pilot_path = ROOT/'data/derived/sgb-nonzero-boundary-source-pilot-v1/report.json'
    pilot = json.loads(pilot_path.read_text())
    assert pilot['passed']
    paths.add(pilot_path)
    for name, value in pilot['hashes'].items():
        assert digest(ROOT/name) == value
        paths.add(ROOT/name)
    fit = json.loads(recovered.qr.PROTOCOL.read_text())
    target_protocol_path = ROOT/fit['target_protocol']
    paths.add(target_protocol_path)
    target_protocol = json.loads(target_protocol_path.read_text())
    evaluation = json.loads(PROTOCOL.read_text())
    assert evaluation['boundary_precision_digits'] == [100, 120] and evaluation['boundary_saved_digits'] == 80
    for name in ('sgb_native_horizon', 'sgb_contracted_boundary', 'sgb_stable_boundary_profiles',
                 'sgb_factored_fit_probes', 'sgb_factored_infinity', 'sgb_operator_precision_audit',
                 'sgb_spectral_precision_audit', 'sgb_rotating_decay_weights', 'sgb_rotating_pilot', 'sgb_kerr_source'):
        paths.add(ROOT/'scripts'/f'{name}.py')
    engine.DEGREES = {level['name']: (level['n'], level['L']) for level in fit['levels']}
    engine.PARAMETERS = {level: {label: json.loads((recovered.OUT/f'{level}-{label}.json').read_text())['parameters']
                                 for label in engine.LABELS} for level in engine.DEGREES}
    engine.FN, engine.MAPPING = engine.physics.metric_function(), engine.physics.local_maps()[0]
    engine.target = SimpleNamespace(jets=reference)
    return target_protocol, {str(path.relative_to(ROOT)): digest(path) for path in sorted(paths)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--stage', choices=('field', 'boundary'), required=True)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__
    target_protocol, hashes = initialize()
    if args.stage == 'field':
        old = json.loads(engine.FIELD.read_text())
        fresh = json.loads(engine.FRESH.read_text())
        points = [('original', row['x'], row['u']) for row in old['rows']]
        points += [(mode, c, u) for mode, key in (('offgrid', 'offgrid_x_decimal'), ('horizon', 'horizon_epsilon_decimal'))
                   for c in fresh[key] for u in fresh['u_decimal']]
        assert len(points) == 48
        tasks = [(level, index, *point) for level in engine.DEGREES for index, point in enumerate(points)]
        evaluator = engine.evaluate
    else:
        tasks = [(level, index, u) for level in engine.DEGREES for index, u in enumerate(target_protocol['angles_decimal'])]
        assert len(tasks) == 18
        evaluator = boundary
    directory = OUT/args.stage
    if not args.verify:
        directory.mkdir(parents=True, exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=min(32, len(tasks)), mp_context=multiprocessing.get_context('fork')) as pool:
        for count, row in enumerate(pool.map(evaluator, tasks), 1):
            path = directory/f'{row["level"]}-point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text()) == row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row, indent=2)+'\n')
            rows.append(row)
            if count % 24 == 0 or count == len(tasks):
                print(f'{count}/{len(tasks)} {args.stage} records complete', flush=True)
    summaries, repeats = {}, {}
    with mp.workdps(120):
        for level in engine.DEGREES:
            subset = [row for row in rows if row['level'] == level]
            repeats[level] = {arm: all(row['pairs'][d][f'{arm}-0'] == row['pairs'][d][f'{arm}-1']
                                       for row in subset for d in ('100', '120')) for arm in ('raw', 'corrected')}
            if args.stage == 'boundary':
                summaries[level] = {label: dict(
                    max_errors={name: mp.nstr(max(abs(mp.mpf(row['pairs']['120'][label]['errors'][i])) for row in subset), 40)
                                for i, name in enumerate(('null', 'kappa', 'omega'))},
                    angular_ranges={name: mp.nstr(max(mp.mpf(row['pairs']['120'][label]['values'][i]) for row in subset)
                                                     -min(mp.mpf(row['pairs']['120'][label]['values'][i]) for row in subset), 40)
                                    for i, name in enumerate(('null', 'kappa', 'omega'))},
                    c_error=subset[0]['pairs']['120'][label]['c_error']) for label in engine.LABELS}
            else:
                groups = {'original18': subset[:18], 'offgrid18': subset[18:36]}
                groups.update({f'horizon-{epsilon}': [row for row in subset[36:] if row['coordinate'] == epsilon]
                               for epsilon in fresh['horizon_epsilon_decimal']})
                summaries[level] = {group: {label: {key: mp.nstr(max(abs(mp.mpf(v)) for row in chosen for v in row['pairs']['120'][label][key]), 40)
                                                   for key in chosen[0]['pairs']['120'][label]}
                                            for label in engine.LABELS} for group, chosen in groups.items()}
    assert hashes == {name: digest(ROOT/name) for name in hashes}
    result = dict(passed=all(row['passed'] for row in rows), summaries=summaries, repetitions_exact=repeats,
                  stage=args.stage, records=len(rows), hashes=hashes,
                  failed=[(row['level'], row['index']) for row in rows if not row['passed']],
                  point_hashes={f'{row["level"]}-point-{row["index"]}.json': digest(directory/f'{row["level"]}-point-{row["index"]}.json') for row in rows},
                  scope='All12 nonzero-boundary fits, no forced target constants. Field:48 locations/level,40digit precision agreement. Boundary:six angles/level, signed80digit values,1e-70cross-precision and own-reference preservation controls, NOT target-accuracy gates. Coordinate-dependent errors, not physical-source qualification or discovery.')
    path = directory/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: value for key, value in result.items() if key not in ('hashes', 'point_hashes')}, indent=2), flush=True)
    assert result['passed']


if __name__ == '__main__':
    main()
