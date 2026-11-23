"""True-horizon checks for the four frozen physical-source fits."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_physical_recovery as recovered
import sgb_factored_fit_probes as physics
import sgb_native_horizon as native
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction

ROOT = recovered.ROOT
OUT = ROOT/'data/derived/sgb-physical-boundary-v1'
PROTOCOL = ROOT/'docs/sgb_physical_boundary_protocol.json'
LABELS = ('raw-0', 'raw-1', 'corrected-0', 'corrected-1')
digest = recovered.qr.digest


def evaluate(task):
    index, us = task
    pairs, structural = {}, {}
    for digits in (100, 120):
        with mp.workdps(digits):
            a, p, u = mp.mpf(float(.85)), mp.mpf(float(1+np.sqrt(1-.85**2))), mp.mpf(us)
            root = 1+mp.sqrt(1-a*a)
            values, checks = {}, {}
            for label in LABELS:
                parameters = PARAMETERS[label]
                field = physics.jets(parameters, 26, 30, p/root, u, p)
                direct_reference = native.quantities(physics.jets(parameters, 26, 30, p/root, mp.mpf(0), p), a, root, mp.mpf(0))
                profiles = BoundaryProfiles(parameters, 26, 30, p, a, root)
                reference_error = max(abs(v-w) for v, w in zip(profiles.reference, direct_reference))
                if label.startswith('corrected'):
                    field = [v+w for v, w in zip(field, correction(profiles.profiles(u), root, root))]
                actual = native.quantities(field, a, root, u)
                values[label] = dict(values=[mp.nstr(v, 80) for v in actual],
                                     reference=[mp.nstr(v, 80) for v in direct_reference],
                                     c=mp.nstr(mp.mpf(parameters[0]), 80))
                checks[label] = dict(reference_error=mp.nstr(reference_error, 40))
                if label.startswith('corrected'):
                    checks[label].update(null=mp.nstr(abs(actual[0]), 40),
                                         kappa_preservation=mp.nstr(abs(actual[1]-direct_reference[1]), 40),
                                         omega_preservation=mp.nstr(abs(actual[2]-direct_reference[2]), 40))
            pairs[str(digits)], structural[str(digits)] = values, checks
    with mp.workdps(120):
        precision = {}
        for label in LABELS:
            left, right = pairs['100'][label], pairs['120'][label]
            errors = [abs(mp.mpf(v)-mp.mpf(w))/(1+abs(mp.mpf(w)))
                      for v, w in zip(left['values']+left['reference']+[left['c']], right['values']+right['reference']+[right['c']])]
            precision[label] = mp.nstr(max(errors), 40)
        passed = all(mp.mpf(v) < mp.mpf('1e-70') for v in precision.values())
        passed = passed and all(mp.mpf(v) < mp.mpf('1e-70') for d in structural.values() for record in d.values() for v in record.values())
    return dict(index=index, u=us, pairs=pairs, structural=structural,
                cross_precision_max=precision, passed=bool(passed))


def main():
    global PARAMETERS
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__
    manifest = recovered.qr.inputs()
    protocol = json.loads(PROTOCOL.read_text())
    assert protocol['precision_digits'] == [100, 120] and protocol['saved_digits'] == 80
    report_path = recovered.OUT/'report.json'
    report = json.loads(report_path.read_text())
    assert report['passed'] and report['total_parameters'] == 6368
    paths = {Path(__file__), PROTOCOL, report_path, Path(recovered.__file__)}
    for name, value in report['hashes'].items():
        assert digest(ROOT/name) == value
        paths.add(ROOT/name)
    for name, value in report['file_hashes'].items():
        assert digest(recovered.OUT/name) == value
        paths.add(recovered.OUT/name)
    for name in ('sgb_factored_fit_probes', 'sgb_factored_infinity', 'sgb_contracted_boundary',
                 'sgb_stable_boundary_profiles', 'sgb_native_horizon', 'sgb_nullness_profile',
                 'sgb_kappa_profile', 'sgb_omega_profile', 'sgb_spectral_precision_audit'):
        paths.add(ROOT/'scripts'/f'{name}.py')
    PARAMETERS = {label: json.loads((recovered.OUT/f'baseline-{label}.json').read_text())['parameters'] for label in LABELS}
    hashes = {str(path.relative_to(ROOT)): digest(path) for path in sorted(paths)}
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    rows = []
    tasks = list(enumerate(protocol['angles_decimal']))
    with ProcessPoolExecutor(max_workers=6, mp_context=multiprocessing.get_context('fork')) as pool:
        for row in pool.map(evaluate, tasks):
            path = OUT/f'point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text()) == row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row, indent=2)+'\n')
            rows.append(row)
    with mp.workdps(120):
        summaries = {label: dict(
            reference=rows[0]['pairs']['120'][label]['reference'],
            c=rows[0]['pairs']['120'][label]['c'],
            max_abs_null=mp.nstr(max(abs(mp.mpf(row['pairs']['120'][label]['values'][0])) for row in rows), 40),
            angular_ranges={name: mp.nstr(max(mp.mpf(row['pairs']['120'][label]['values'][i]) for row in rows)
                                         -min(mp.mpf(row['pairs']['120'][label]['values'][i]) for row in rows), 40)
                            for i, name in enumerate(('null', 'kappa', 'omega'))}) for label in LABELS}
    repeats = {arm: all(row['pairs'][d][f'{arm}-0'] == row['pairs'][d][f'{arm}-1'] for row in rows for d in ('100', '120'))
               for arm in ('raw', 'corrected')}
    assert hashes == {name: digest(ROOT/name) for name in hashes}
    assert recovered.qr.inputs() == manifest
    result = dict(passed=all(row['passed'] for row in rows), summaries=summaries, repetitions_exact=repeats,
                  records=len(rows), workers=6, failed=[row['index'] for row in rows if not row['passed']],
                  hashes=hashes, point_hashes={f'point-{row["index"]}.json': digest(OUT/f'point-{row["index"]}.json') for row in rows},
                  scope='Four physical fits at six true-horizon angles. Signed80digit records; cross-precision and own-reference preservation gates1e-70. Constants are outputs, not targets or certified charges. Structure checks, not physical accuracy or independent validation.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: value for key, value in result.items() if key not in ('hashes', 'point_hashes')}, indent=2), flush=True)
    assert result['passed']


if __name__ == '__main__':
    main()
