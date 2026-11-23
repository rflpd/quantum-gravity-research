"""Frozen 48-point residual tests of the actual physical-source baseline fits."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_physical_recovery as recovered
import sgb_physical_source_cache as source
import sgb_factored_fit_probes as physics
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction

ROOT = recovered.ROOT
OUT = ROOT/'data/derived/sgb-physical-diagnostics-v1'
FRESH = ROOT/'docs/sgb_native_fresh_probe_protocol.json'
FIELD = ROOT/'data/derived/sgb-manufactured-field-v1/report.json'
LABELS = ('raw-0', 'raw-1', 'corrected-0', 'corrected-1')
digest = recovered.qr.digest


def evaluate(task):
    index, mode, coordinate, us = task
    pairs, checks, sources = {}, {}, {}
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
            bg = list(map(mp.mpf, source.FN(a, r, u)))
            mapping = np.asarray(MAPPING(a, r, u), dtype=object)
            scalar = source.source.spectral_jets(source.MATRIX, source.ELLS, x, u, p)
            physical, vacuum, scalar_error = source.source.source_at(source.FN, a, r, u, scalar)
            sources[str(digits)] = [mp.nstr(v, 40) for v in physical]
            scale = physics.frame_scale(np.array([[float(x), float(u)]]), 4, float(p))[0]
            g = mp.matrix([[bg[4*i+j] for j in range(4)] for i in range(4)])
            delta, sigma = r*r-2*r+a*a, r*r+a*a*u*u
            jac = mp.eye(4)
            jac[0, 1], jac[3, 1], jac[2, 2] = -(r*r+a*a)/delta, -a/delta, -mp.sqrt(1-u*u)
            expected = mp.matrix(4)
            expected[0, 0] = -(1-2*r/sigma)
            expected[0, 1] = expected[1, 0] = 1
            expected[0, 3] = expected[3, 0] = -2*a*r*(1-u*u)/sigma
            expected[1, 3] = expected[3, 1] = -a*(1-u*u)
            expected[2, 2] = sigma
            expected[3, 3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)
            metric_error = max(abs(v) for v in jac.T*g*jac-expected)
            values, roundtrips, symmetry = {}, [], []
            for label in LABELS:
                parameters = PARAMETERS[label]
                field = physics.jets(parameters, 26, 30, x, u, p)
                if label.startswith('corrected'):
                    profiles = BoundaryProfiles(parameters, 26, 30, p, a, root).profiles(u)
                    field = [v+w for v, w in zip(field, correction(profiles, root, r))]
                h = [mp.fsum(mp.mpf(mapping[i, j])*field[j] for j in range(24)) for i in range(112)]
                step = mp.power(10, -digits//2)
                ricci = physics.mp_ricci([v+mp.j*step*w for v, w in zip(bg, h)])
                mixed = mp.matrix([[mp.im(ricci[i, j])/step-physical[i, j]
                                    for j in range(4)] for i in range(4)])
                # Einstein residual for the regular-coordinate tensor diagnostic.
                trace = mp.fsum(mixed[i, i] for i in range(4))
                einstein = mixed-trace*mp.eye(4)/2
                cov = einstein*g
                ingoing = jac.T*cov*jac
                roundtrips.append(max(abs(v) for v in (jac.T**-1)*ingoing*(jac**-1)-cov))
                symmetry.append(max(abs(v) for v in cov-cov.T))
                values[label] = dict(
                    ricci_residual=[mp.nstr(v, 40) for v in mixed],
                    equation_error=[mp.nstr(mixed[b, c]*mp.mpf(float(s)), 40)
                                    for (b, c), s in zip(physics.COMPONENTS, scale)],
                    ingoing_einstein_residual=[mp.nstr(v, 40) for v in ingoing])
            pairs[str(digits)] = values
            checks[str(digits)] = dict(metric=mp.nstr(metric_error, 30),
                                       roundtrip=mp.nstr(max(roundtrips), 30),
                                       covariant_symmetry=mp.nstr(max(symmetry), 30),
                                       vacuum=mp.nstr(vacuum, 30),
                                       scalar_equation=mp.nstr(scalar_error, 40))
    with mp.workdps(100):
        gate = all(mp.mpf(v) < mp.mpf('1e-7' if key == 'scalar_equation' else '1e-60')
                   for row in checks.values() for key, v in row.items())
    return dict(index=index, mode=mode, coordinate=coordinate, u=us, pairs=pairs,
                source_pairs=sources, checks=checks,
                passed=bool(gate and pairs['100'] == pairs['120'] and sources['100'] == sources['120']))


def main():
    global PARAMETERS, MAPPING
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__
    report_path = recovered.OUT/'report.json'
    report = json.loads(report_path.read_text())
    assert report['passed'] and report['total_parameters'] == 6368
    paths = {Path(__file__), Path(recovered.__file__), Path(source.__file__),
             Path(physics.__file__), report_path, FIELD, FRESH, source.source.SCALAR,
             recovered.qr.PROTOCOL}
    for name, value in report['hashes'].items():
        assert digest(ROOT/name) == value
        paths.add(ROOT/name)
    for name, value in report['file_hashes'].items():
        assert digest(recovered.OUT/name) == value
        paths.add(recovered.OUT/name)
    for name in ('sgb_contracted_boundary', 'sgb_stable_boundary_profiles', 'sgb_native_horizon',
                 'sgb_factored_infinity', 'sgb_spectral_precision_audit', 'sgb_operator_precision_audit',
                 'sgb_rotating_pilot', 'sgb_rotating_decay_weights', 'sgb_kerr_source',
                 'sgb_source_precision_audit', 'sgb_rotating_fit_diagnostics'):
        paths.add(ROOT/'scripts'/f'{name}.py')
    input_manifest = recovered.qr.inputs()
    fresh = json.loads(FRESH.read_text())
    assert fresh['precision_digits'] == [100, 120] and fresh['saved_digits'] == 40
    assert fresh['transform_absolute_gate'] == '1e-60'
    original = json.loads(FIELD.read_text())
    points = [('original', row['x'], row['u']) for row in original['rows']]
    points += [(mode, c, u) for mode, key in (('offgrid', 'offgrid_x_decimal'), ('horizon', 'horizon_epsilon_decimal'))
               for c in fresh[key] for u in fresh['u_decimal']]
    assert len(points) == 48
    PARAMETERS = {label: json.loads((recovered.OUT/f'baseline-{label}.json').read_text())['parameters']
                  for label in LABELS}
    source.initialize()
    MAPPING = physics.local_maps()[0]
    hashes = {str(path.relative_to(ROOT)): digest(path) for path in sorted(paths)}
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=32, mp_context=multiprocessing.get_context('fork')) as pool:
        for count, row in enumerate(pool.map(evaluate, [(index, *point) for index, point in enumerate(points)]), 1):
            path = OUT/f'point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text()) == row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row, indent=2)+'\n')
            rows.append(row)
            if count % 12 == 0:
                print(f'{count}/48 physical diagnostic records complete', flush=True)
    with mp.workdps(100):
        def peak(row, label, key):
            return max(abs(mp.mpf(v)) for v in row['pairs']['120'][label][key])
        groups = {'original18': rows[:18], 'offgrid18': rows[18:36]}
        groups.update({f'horizon-{epsilon}': [row for row in rows[36:] if row['coordinate'] == epsilon]
                       for epsilon in fresh['horizon_epsilon_decimal']})
        summaries = {group: {label: {key: mp.nstr(max(peak(row, label, key) for row in selected), 40)
                                     for key in selected[0]['pairs']['120'][label]}
                              for label in LABELS} for group, selected in groups.items()}
        improvements = {str(run): sum(peak(row, f'corrected-{run}', 'equation_error') < peak(row, f'raw-{run}', 'equation_error')
                                      for row in rows) for run in (0, 1)}
        repeats = {arm: all(row['pairs'][d][f'{arm}-0'] == row['pairs'][d][f'{arm}-1']
                            for row in rows for d in ('100', '120')) for arm in ('raw', 'corrected')}
    assert hashes == {name: digest(ROOT/name) for name in hashes}
    assert recovered.qr.inputs() == input_manifest
    result = dict(passed=all(row['passed'] for row in rows), summaries=summaries,
                  corrected_smaller_equation_points=improvements, repeated_fields_exact=repeats,
                  failed=[row['index'] for row in rows if not row['passed']],
                  hashes=hashes, records=48, workers=32,
                  point_hashes={f'point-{row["index"]}.json': digest(OUT/f'point-{row["index"]}.json') for row in rows},
                  scope='Full L[h]-S_R at original18+frozen30, four physical fits; fresh scalar/source,100/120digits40digit agreement. Ingoing trace-reversed residual, not manufactured metric error. Arithmetic gates only, no physical accuracy acceptance, convergence, invariant norm or independent validation.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: value for key, value in result.items() if key not in ('hashes', 'point_hashes', 'summaries')}, indent=2), flush=True)
    assert result['passed']


if __name__ == '__main__':
    main()
