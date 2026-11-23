"""Independent action-Hessian route to the selected integrated current."""
import hashlib
import json
import math
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_mixed_current as mixed
from scripts import allfield_integrated_current as covariant

ROOT = mixed.ROOT
DIRECTORY = ROOT/'data/derived/allfield-integrated-action-v1'
OUTPUT, CHECKPOINT = DIRECTORY/'checks.json', DIRECTORY/'coefficients.jsonl'
PAIRS = ((0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (2, 1))
PANELS = ('0', '.1', '1', '5', '20', '60')


def assemble(coefficients, omit_third=False):
    x = mp.mpf('.4')
    u = lambda n: mp.diff(mixed.metric.background.metric_mode, x, n)
    v = lambda n: mp.diff(mixed.metric.background.photon_mode, x, n)
    def derivative(i, j, n, mode, order):
        if (i, j) not in PAIRS or (omit_third and j == 3):
            return mp.mpf(0)
        return sum(math.comb(n, k)*coefficients[i, j, k]*mode(order+n-k) for k in range(n+1))
    mh = sum((-1)**k*derivative(i, j, k, v, j)*u(i-1-k)
             for i in (1, 2) for j in (1, 2, 3) for k in range(i))
    ma = sum((-1)**k*derivative(i, j, k, u, i)*v(j-1-k)
             for i in (0, 1, 2) for j in (1, 2, 3) for k in range(j))
    return mh-ma


def preflight():
    prior = json.loads(mixed.OUTPUT.read_text())
    with mp.workdps(50):
        coefficients = {tuple(row['spec'][1:]): mp.mpc(*row['values'][0]) for row in prior['rows']
                        if row['spec'][0] == 'coefficient'}
        # Reconstruct all Hessian slots from numeric pairs, never display strings.
        for row in prior['rows']:
            if row['spec'][0] == 'coefficient' and tuple(row['spec'][1:3]) not in PAIRS:
                if abs(mp.mpc(*row['values'][0])) > mp.mpf('1e-40'):
                    raise ValueError('Expected structural zero is not zero')
        result = assemble(coefficients)
        x = mp.mpf('.4')
        u = lambda n: mp.diff(mixed.metric.background.metric_mode, x, n)
        v = lambda n: mp.diff(mixed.metric.background.photon_mode, x, n)
        def full_derivative(i, j, k, mode, order):
            return sum(math.comb(k, l)*coefficients[i, j, l]*mode(order+k-l)
                       for l in range(k+1))
        full_metric = sum((-1)**k*full_derivative(i, j, k, v, j)*u(i-1-k)
                          for i in (1, 2) for k in range(i) for j in (1, 2, 3))
        full_em = sum((-1)**k*full_derivative(i, j, k, u, i)*v(j-1-k)
                      for j in (1, 2, 3) for k in range(j) for i in (0, 1, 2))
        if abs(result-(full_metric-full_em)) > mp.mpf('1e-40'):
            raise ValueError('Reduced Hessian current does not match saved result')
    return prior


def tasks():
    result, node_id = [], 0
    with mp.workdps(50):
        for case, order in ((0, 6), (1, 10), (2, 8)):
            intervals = [('60', '90')] if case == 2 else list(zip(PANELS[:-1], PANELS[1:]))
            for lo, hi in intervals:
                a, b = mp.mpf(lo), mp.mpf(hi)
                for node, weight in mixed.metric.jets.magnetic.gauss(order, 50):
                    spec = {'node_id': node_id, 'case': case, 'lo': lo, 'hi': hi,
                            't': mp.nstr((a+b+(b-a)*node)/2, 50), 'weight': mp.nstr((b-a)*weight/2, 50)}
                    for i, j in PAIRS:
                        for n in range(max(i-1, j-1)+1):
                            result.append({**spec, 'id': len(result), 'i': i, 'j': j, 'n': n})
                    node_id += 1
    return result


def task(spec):
    start = time.monotonic()
    with mp.workdps(50):
        t, i, j = mp.mpf(spec['t']), spec['i'], spec['j']
        def coefficient(x):
            values = mixed.metric.values(x, mp.mpf(1))
            def changed(a, b):
                v = [row.copy() for row in values]
                v[i][0] += a
                v[j][3] += b
                return mixed.metric.density(v, t, 12)
            return mp.diff(changed, (mp.mpf(0), mp.mpf(0)), (1, 1))
        value = mp.diff(coefficient, mp.mpf('.4'), spec['n'])
        encoded = [mp.nstr(value.real, 48), mp.nstr(value.imag, 48)]
    return {'spec': spec, 'value': encoded, 'seconds': time.monotonic()-start}


def summarize(rows, cov_rows):
    with mp.workdps(50):
        nodes = {}
        for row in rows:
            spec = row['spec']
            node = nodes.setdefault(spec['node_id'], {'spec': spec, 'coefficients': {}})
            node['coefficients'][spec['i'], spec['j'], spec['n']] = mp.mpc(*row['value'])
        integrals = [[mp.mpc(0), mp.mpc(0)] for _ in range(3)]
        for node in nodes.values():
            spec = node['spec']
            t = mp.mpf(spec['t'])
            weight = mp.mpf(spec['weight'])*mp.exp(-t)/t**3
            for omitted in (False, True):
                integrals[spec['case']][int(omitted)] += weight*assemble(node['coefficients'], omitted)
        cov = sum(mp.mpf(row['spec']['weight'])*mp.mpc(*row['values'][0]) for row in cov_rows
                  if row['spec']['case'] == 3 and row['spec']['lo'] != '60')
        fine, wrong = integrals[1]
        denom = max(1, abs(fine), abs(cov))
        errors = {'order_error': abs(fine-integrals[0][0])/denom, 'route_error': abs(fine-cov)/denom,
                  'tail_error': abs(integrals[2][0])/denom, 'imaginary_error': abs(fine.imag)/denom,
                  'third_derivative_omission_error': abs(fine-wrong)/denom}
        passed = errors['order_error'] < mp.mpf('1e-5') and errors['route_error'] < mp.mpf('1e-5')
        passed = passed and errors['tail_error'] < mp.mpf('1e-16') and errors['imaginary_error'] < mp.mpf('1e-30')
        passed = passed and errors['third_derivative_omission_error'] > mp.mpf('1e-7')
        return {'canonical_integral': mp.nstr(fine, 40), 'covariant_integral': mp.nstr(cov, 40),
                **{k: str(v) for k, v in errors.items()}, 'pass': bool(passed)}


def main():
    if OUTPUT.exists() or CHECKPOINT.exists():
        raise FileExistsError('Preserve existing receipt/checkpoint')
    if shutil.disk_usage(ROOT).free < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    prior, cov = preflight(), json.loads(covariant.OUTPUT.read_text())
    for payload in (prior, cov):
        for name, expected in payload['hashes'].items():
            if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
                raise ValueError(f'Input source changed: {name}')
    if not cov['checks']['pass']:
        raise ValueError('Covariant integral failed')
    names = list(set(prior['hashes']) | set(cov['hashes']))+[
        'scripts/allfield_integrated_action.py', 'docs/allfield_integrated_action_contract_20260924.md',
        str(mixed.OUTPUT.relative_to(ROOT)), str(covariant.OUTPUT.relative_to(ROOT))]
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names}
    todo, rows = tasks(), []
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    with CHECKPOINT.open('x') as checkpoint, get_context('spawn').Pool(32) as pool:
        for row in pool.imap_unordered(task, todo):
            checkpoint.write(json.dumps(row)+'\n')
            checkpoint.flush()
            rows.append(row)
            if len(rows) % 64 == 0 or len(rows) == len(todo):
                print(f'Completed {len(rows)}/{len(todo)} coefficient jobs in {time.monotonic()-start:.1f}s', flush=True)
    rows.sort(key=lambda r: r['spec']['id'])
    payload = {'scope': 'Independent restricted Euclidean integrated-action current; not physical flux',
               'hashes': hashes, 'rows': rows, 'checks': summarize(rows, cov['rows']),
               'workers': 32, 'seconds': time.monotonic()-start}
    with OUTPUT.open('x') as stream:
        json.dump(payload, stream, indent=2)
        stream.write('\n')
    print(json.dumps({k: payload[k] for k in ('checks', 'workers', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
