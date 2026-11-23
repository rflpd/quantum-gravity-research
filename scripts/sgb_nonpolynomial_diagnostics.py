"""Frozen 48-location analytic-target field tests for all non-polynomial fits."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import mpmath as mp
import numpy as np

import sgb_nonpolynomial_recovery as recovered
import sgb_nonpolynomial_target as target
import sgb_factored_fit_probes as physics
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction

ROOT = recovered.ROOT
OUT = ROOT/'data/derived/sgb-nonpolynomial-diagnostics-v1'
FRESH = ROOT/'docs/sgb_native_fresh_probe_protocol.json'
FIELD = ROOT/'data/derived/sgb-manufactured-field-v1/report.json'
LABELS = ('raw-0', 'raw-1', 'corrected-0', 'corrected-1')
digest = recovered.qr.digest


def evaluate(task):
    level, index, mode, coordinate, us = task
    n, lmax = DEGREES[level]
    pairs, checks = {}, {}
    for digits in (100, 120):
        with mp.workdps(digits):
            a, p, u = mp.mpf(float(.85)), mp.mpf(float(1+np.sqrt(1-.85**2))), mp.mpf(us)
            root = 1+mp.sqrt(1-a*a)
            if mode == 'horizon':
                r = root*(1+mp.mpf(coordinate))
                x = p/r
            else:
                x = mp.mpf(coordinate)
                r = p/x
            bg = list(map(mp.mpf, FN(a, r, u)))
            mapping = np.asarray(MAPPING(a, r, u), dtype=object)
            reference = target.jets(a, r, u, p)
            scale = physics.frame_scale(np.array([[float(x), float(u)]]), 4, float(p))[0]
            g = mp.matrix([[bg[4*i+j] for j in range(4)] for i in range(4)])
            delta, sigma = r*r-2*r+a*a, r*r+a*a*u*u
            jac = mp.eye(4)
            jac[0, 1], jac[3, 1], jac[2, 2] = -(r*r+a*a)/delta, -a/delta, -mp.sqrt(1-u*u)
            ingoing_metric = mp.matrix(4)
            ingoing_metric[0, 0] = -(1-2*r/sigma)
            ingoing_metric[0, 1] = ingoing_metric[1, 0] = 1
            ingoing_metric[0, 3] = ingoing_metric[3, 0] = -2*a*r*(1-u*u)/sigma
            ingoing_metric[1, 3] = ingoing_metric[3, 1] = -a*(1-u*u)
            ingoing_metric[2, 2] = sigma
            ingoing_metric[3, 3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)
            metric_error = max(abs(v) for v in jac.T*g*jac-ingoing_metric)
            values, roundtrips = {}, []
            for label in LABELS:
                parameters = PARAMETERS[level][label]
                field = physics.jets(parameters, n, lmax, x, u, p)
                if label.startswith('corrected'):
                    profiles = BoundaryProfiles(parameters, n, lmax, p, a, root).profiles(u)
                    field = [v+w for v, w in zip(field, correction(profiles, root, r))]
                error = [v-w for v, w in zip(field, reference)]
                h = [mp.fsum(mp.mpf(mapping[i, j])*error[j] for j in range(24)) for i in range(112)]
                step = mp.power(10, -digits//2)
                ricci = physics.mp_ricci([v+mp.j*step*w for v, w in zip(bg, h)])
                mixed = mp.matrix([[mp.im(ricci[i, j])/step for j in range(4)] for i in range(4)])
                values[label] = dict(jet_error=[mp.nstr(v, 40) for v in error],
                                     equation_error=[mp.nstr(mixed[b, c]*mp.mpf(float(s)), 40)
                                                     for (b, c), s in zip(physics.COMPONENTS, scale)])
                if mode != 'original':
                    cov = mixed*g
                    ingoing = jac.T*cov*jac
                    roundtrips.append(max(abs(v) for v in (jac.T**-1)*ingoing*(jac**-1)-cov))
                    values[label]['ingoing_error'] = [mp.nstr(v, 40) for v in ingoing]
            pairs[str(digits)] = values
            checks[str(digits)] = dict(metric=mp.nstr(metric_error, 30),
                                       roundtrip=mp.nstr(max(roundtrips, default=mp.mpf(0)), 30))
    passed = pairs['100'] == pairs['120'] and all(float(v) < 1e-60 for row in checks.values() for v in row.values())
    return dict(level=level, index=index, mode=mode, coordinate=coordinate, u=us,
                pairs=pairs, checks=checks, passed=passed)


def main():
    global PARAMETERS, DEGREES, FN, MAPPING
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__
    recovery_path = recovered.OUT/'report.json'
    report = json.loads(recovery_path.read_text())
    assert report['passed'] and report['total_parameters'] == 19360
    paths = {Path(__file__), recovery_path, FIELD, FRESH, recovered.qr.PROTOCOL,
             Path(target.__file__), Path(physics.__file__)}
    for name, value in report['hashes'].items():
        assert digest(ROOT/name) == value
        paths.add(ROOT/name)
    for name, value in report['file_hashes'].items():
        assert digest(recovered.OUT/name) == value
        paths.add(recovered.OUT/name)
    pilot_path = ROOT/'data/derived/sgb-nonpolynomial-source-pilot-v1/report.json'
    pilot = json.loads(pilot_path.read_text())
    assert pilot['passed']
    paths.add(pilot_path)
    for name, value in pilot['hashes'].items():
        assert digest(ROOT/name) == value
        paths.add(ROOT/name)
    for name in ('sgb_contracted_boundary', 'sgb_stable_boundary_profiles', 'sgb_native_horizon',
                 'sgb_factored_infinity', 'sgb_spectral_precision_audit', 'sgb_operator_precision_audit',
                 'sgb_rotating_pilot', 'sgb_rotating_decay_weights', 'sgb_kerr_source'):
        paths.add(ROOT/'scripts'/f'{name}.py')
    protocol = json.loads(recovered.qr.PROTOCOL.read_text())
    fresh = json.loads(FRESH.read_text())
    assert fresh['precision_digits'] == [100, 120] and fresh['saved_digits'] == 40
    assert fresh['transform_absolute_gate'] == '1e-60'
    field = json.loads(FIELD.read_text())
    points = [('original', row['x'], row['u']) for row in field['rows']]
    points += [(mode, c, u) for mode, key in (('offgrid', 'offgrid_x_decimal'), ('horizon', 'horizon_epsilon_decimal'))
               for c in fresh[key] for u in fresh['u_decimal']]
    assert len(points) == 48
    DEGREES = {level['name']: (level['n'], level['L']) for level in protocol['levels']}
    PARAMETERS = {level: {label: json.loads((recovered.OUT/f'{level}-{label}.json').read_text())['parameters']
                          for label in LABELS} for level in DEGREES}
    FN, MAPPING = physics.metric_function(), physics.local_maps()[0]
    hashes = {str(path.relative_to(ROOT)): digest(path) for path in sorted(paths)}
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    rows = []
    tasks = [(level, index, *point) for level in DEGREES for index, point in enumerate(points)]
    with ProcessPoolExecutor(max_workers=32, mp_context=multiprocessing.get_context('fork')) as pool:
        for count, row in enumerate(pool.map(evaluate, tasks), 1):
            path = OUT/f'{row["level"]}-point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text()) == row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row, indent=2)+'\n')
            rows.append(row)
            if count % 24 == 0:
                print(f'{count}/144 diagnostic records complete', flush=True)
    with mp.workdps(100):
        def peak(row, label, key):
            return max(abs(mp.mpf(v)) for v in row['pairs']['120'][label][key])
        summaries, comparisons, repeats = {}, {}, {}
        for level in DEGREES:
            subset = [row for row in rows if row['level'] == level]
            groups = {'original18': subset[:18], 'offgrid18': subset[18:36]}
            groups.update({f'horizon-{epsilon}': [row for row in subset[36:] if row['coordinate'] == epsilon]
                           for epsilon in fresh['horizon_epsilon_decimal']})
            summaries[level] = {group: {label: {key: mp.nstr(max(peak(row, label, key) for row in selected), 40)
                                               for key in selected[0]['pairs']['120'][label]}
                                        for label in LABELS} for group, selected in groups.items()}
            comparisons[level] = {str(run): sum(peak(row, f'corrected-{run}', 'equation_error') < peak(row, f'raw-{run}', 'equation_error')
                                                for row in subset) for run in (0, 1)}
            repeats[level] = {arm: all(row['pairs'][d][f'{arm}-0'] == row['pairs'][d][f'{arm}-1']
                                       for row in subset for d in ('100', '120')) for arm in ('raw', 'corrected')}
    assert hashes == {name: digest(ROOT/name) for name in hashes}
    result = dict(passed=all(row['passed'] for row in rows), summaries=summaries,
                  corrected_smaller_equation_points=comparisons, repeated_fields_exact=repeats,
                  failed=[(row['level'], row['index']) for row in rows if not row['passed']],
                  hashes=hashes, records=144, points_per_level=48,
                  point_hashes={f'{row["level"]}-point-{row["index"]}.json': digest(OUT/f'{row["level"]}-point-{row["index"]}.json') for row in rows},
                  scope='All12 fits evaluated against the independent non-polynomial analytic target at48 existing coordinates,100/120digits40digit agreement. Coordinate-dependent jet/equation/ingoing errors, not an invariant norm or independent physical validation; fixed-grid simultaneous n/L variation is not general convergence.')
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
