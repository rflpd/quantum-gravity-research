"""Test finite harmonic angular support of the coupled local Hessian."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_coupled_hessian as coupled

ROOT = coupled.ROOT
DIRECTORY = ROOT/'data/derived/allfield-angular-reduction-v1'
OUTPUT, CHECKPOINT = DIRECTORY/'checks.json', DIRECTORY/'nodes.jsonl'


def design():
    with mp.workdps(60):
        points = {'fit0': mp.mpf(0), 'fit1': mp.mpf(1)/2, 'fit2': mp.mpf(4)/5,
                  'hold0': -mp.mpf(2)/3, 'hold1': -mp.mpf(1)/3,
                  'hold2': mp.mpf(1)/3, 'hold3': mp.mpf(2)/3, 'anchor': mp.cos(1)}
        rules = {}
        for order in (3, 5):
            nodes, weights = mp.gauss_quadrature(order, 'legendre')
            rule = []
            for i in range(order):
                key = 'fit0' if i == order//2 else f'g{order}_{i}'
                if key != 'fit0':
                    points[key] = nodes[i]
                rule.append([key, mp.nstr(weights[i], 60)])
            rules[str(order)] = rule
        return {'points': {key: mp.nstr(value, 60) for key, value in points.items()}, 'rules': rules}


def tasks():
    points = design()['points']
    return [{'id': i, 'k': k, 'node': node, 'x': points[node]}
            for i, (k, node) in enumerate((k, node) for k in range(3) for node in points)]


def density(profiles, theta):
    six = coupled.six
    conversion = mp.mpf(3)/10000000
    canonical = {name: {key: value/(conversion if name in ('p0', 'p1', 's') else 1)
                        for key, value in row.items()} for name, row in profiles.items()}
    primitive = six.euclidean_primitive('2', '.5', mp.mpf(10000000)/3, theta, canonical)
    for name in ('a1', 'a2', 'a3'):
        primitive[name] *= conversion
    jet = six.matrix.jets.covariant_jet(primitive, '1000')
    return six.matrix.jets.renormalized_kernel(jet, six.matrix.jets.coefficients(jet), mp.mpf('.7'), 12)[0]


def task(spec):
    start = time.monotonic()
    with mp.workdps(60):
        theta = mp.acos(mp.mpf(spec['x']))
        direction = coupled.probe(spec['k'])
        value = mp.diff(lambda a: density(coupled.scaled(direction, a), theta), mp.mpf(0), 2)/mp.sin(theta)
        encoded = [mp.nstr(value.real, 55), mp.nstr(value.imag, 55)]
    return {'spec': spec, 'value': encoded, 'seconds': time.monotonic()-start}


def summarize(rows, previous):
    with mp.workdps(60):
        layout = design()
        points = {key: mp.mpf(value) for key, value in layout['points'].items()}
        values = {(r['spec']['k'], r['spec']['node']): mp.mpc(*r['value']) for r in rows}
        hessian = coupled.reconstruct(previous['rows'])
        results = []
        for k in range(3):
            fit = mp.matrix([[points[key]**power for power in (0, 2, 4)] for key in ('fit0', 'fit1', 'fit2')])
            coefficients = mp.lu_solve(fit, mp.matrix([values[k, key] for key in ('fit0', 'fit1', 'fit2')]))
            evaluate = lambda x: sum(coefficients[i]*x**(2*i) for i in range(3))
            scale = max(max(abs(values[k, key]) for key in points), mp.mpf('1e-60'))
            holdout = max(abs(evaluate(x)-values[k, key]) for key, x in points.items()
                          if key not in ('fit0', 'fit1', 'fit2'))/scale
            analytic = 4*mp.pi*sum(coefficients[i]/(2*i+1) for i in range(3))
            integrals = {order: 2*mp.pi*sum(mp.mpf(weight)*values[k, key] for key, weight in rule)
                         for order, rule in layout['rules'].items()}
            denominator = max(abs(analytic), abs(integrals['5']), mp.mpf('1e-60'))
            v = coupled.quotient.coordinates(coupled.probe(k))
            anchor = sum(v[i]*hessian[i, j]*v[j] for i in range(33) for j in range(33))/mp.sin(1)
            errors = {'held_out_error': holdout,
                      'gauss_error': abs(integrals['3']-integrals['5'])/denominator,
                      'fit_integral_error': abs(analytic-integrals['5'])/denominator,
                      'anchor_error': abs(values[k, 'anchor']-anchor)/max(abs(anchor), mp.mpf('1e-60')),
                      'measure_omission_error': abs(2*mp.pi*sum(mp.mpf(weight)*values[k, key]
                          *mp.sqrt(1-points[key]**2) for key, weight in layout['rules']['5'])-integrals['5'])/denominator}
            results.append({'k': k, 'coefficients': [[mp.nstr(v.real, 50), mp.nstr(v.imag, 50)] for v in coefficients],
                            'angular_integral': mp.nstr(integrals['5'], 45),
                            **{name: str(value) for name, value in errors.items()},
                            'pass': all(errors[name] < mp.mpf('1e-25') for name in
                                        ('held_out_error', 'gauss_error', 'fit_integral_error', 'anchor_error'))
                                    and errors['measure_omission_error'] > mp.mpf('1e-3')})
        return {'cases': results, 'pass': all(row['pass'] for row in results)}


def main():
    if OUTPUT.exists() or CHECKPOINT.exists():
        raise FileExistsError('Preserve angular receipt/checkpoint')
    if shutil.disk_usage(ROOT).free-2*1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    previous = json.loads(coupled.OUTPUT.read_text())
    for name, expected in previous['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Frozen source changed: {name}')
    names = set(previous['hashes']) | {'scripts/allfield_angular_reduction.py',
        'docs/allfield_angular_reduction_contract_20260924.md', str(coupled.OUTPUT.relative_to(ROOT))}
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    started = time.monotonic()
    rows, todo = [], tasks()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    with CHECKPOINT.open('x') as stream, get_context('spawn').Pool(32) as pool:
        for row in pool.imap_unordered(task, todo):
            stream.write(json.dumps(row)+'\n')
            stream.flush()
            rows.append(row)
            if len(rows) % 14 == 0:
                print(f'Completed {len(rows)}/{len(todo)} angular tasks', flush=True)
    rows.sort(key=lambda r: r['spec']['id'])
    result = {'scope': 'Angular support of three Hessian contractions; not full matrix integration',
              'design': design(), 'hashes': hashes, 'rows': rows, 'checks': summarize(rows, previous),
              'workers': 32, 'seconds': time.monotonic()-started}
    encoded = json.dumps(result, indent=2)+'\n'
    if len(encoded.encode())+CHECKPOINT.stat().st_size > 2*1024**2:
        raise RuntimeError('2MiB budget exceeded; checkpoint retained')
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({key: result[key] for key in ('checks', 'workers', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
