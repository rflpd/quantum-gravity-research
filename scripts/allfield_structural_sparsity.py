"""Structural derivative-degree and time-reflection zeros of the retained kernel."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_angular_hessian as angular

coupled = angular.coupled
quotient = coupled.quotient
ROOT = angular.ROOT
OUTPUT = ROOT/'data/derived/allfield-structural-sparsity-v1/checks.json'


def role(slot):
    name, nt, nr = slot
    low_order = 1 if name in ('p0', 'p1') else 0
    return 'low' if nt+nr <= low_order else 'medium' if nt+nr == low_order+1 else 'high'


def parity(slot):
    return (slot[1]+int(slot[0] in ('h0', 'p0')))%2


def rules(i, j):
    a, b = quotient.SURVIVORS[i], quotient.SURVIVORS[j]
    degree = 'low' not in (role(a), role(b)) and 'high' in (role(a), role(b))
    reflection = parity(a) != parity(b)
    return degree, reflection


def allowed_pairs():
    return [(i, j) for i in range(33) for j in range(i, 33) if not any(rules(i, j))]


def witnesses():
    groups = {}
    for i in range(33):
        for j in range(i, 33):
            degree, reflection = rules(i, j)
            if degree and not reflection:
                key = 'high_high' if role(quotient.SURVIVORS[i]) == role(quotient.SURVIVORS[j]) == 'high' else 'medium_high'
            elif reflection:
                key = 'both' if degree else 'reflection_only'
            else:
                continue
            groups.setdefault(key, [i, j])
    return groups


def tasks():
    result = []
    electric = quotient.SURVIVORS.index(('p0', 0, 1))
    for proper in ('.02', '12'):
        for name, pair in {**witnesses(), 'electric_control': [electric, electric]}.items():
            result.append({'kind': 'entry', 'proper': proper, 'name': name, 'pair': pair})
    result += [{'kind': 'reflection', 'family': family} for family in (0, 1)]
    return result


def reflect(profiles):
    return {name: {key: (-1)**((key[0]+int(name in ('h0', 'p0')))%2)*value
                   for key, value in row.items()} for name, row in profiles.items()}


def task(spec):
    started = time.monotonic()
    with mp.workdps(60):
        if spec['kind'] == 'reflection':
            profiles, _ = coupled.six.fixture(spec['family'])
            value = coupled.six.benchmark_density(reflect(profiles))
        else:
            i, j = spec['pair']
            def evaluate(a, b=0):
                v = [mp.mpf(0)]*33
                v[i] += a
                v[j] += b
                jet = coupled.prepared(quotient.lift(v))
                return jet['sqrtg']*coupled.six.matrix.projected_kernel(jet['F'], jet['D'], jet['H'], jet['R'],
                                                                       mp.mpf(spec['proper']), 12)
            value = mp.diff(evaluate, mp.mpf(0), 2) if i == j else mp.diff(evaluate, (mp.mpf(0), mp.mpf(0)), (1, 1))
        encoded = [mp.nstr(value.real, 55), mp.nstr(value.imag, 55)]
    return {'spec': spec, 'value': encoded, 'seconds': time.monotonic()-started}


def summarize(rows, local, angular_receipt, sixfield):
    with mp.workdps(60):
        groups = [local['rows'][:561]]
        groups += [[r for r in angular_receipt['rows'] if r['spec']['node'] == n] for n in (0, 1)]
        matrix_errors = []
        for group in groups:
            scale = max(max(abs(mp.mpc(*r['value'])) for r in group), mp.mpf('1e-60'))
            matrix_errors.append(max(abs(mp.mpc(*r['value'])) for r in group
                                     if any(rules(r['spec']['i'], r['spec']['j'])))/scale)
        lookup = {(r['spec']['proper'], r['spec']['name']): mp.mpc(*r['value']) for r in rows if r['spec']['kind'] == 'entry'}
        new_errors = []
        for proper in ('.02', '12'):
            control = lookup[proper, 'electric_control']
            if abs(control) < mp.mpf('1e-50'):
                raise ValueError('Nonzero control does not resolve the normalization')
            new_errors.append(max(abs(lookup[proper, name]) for name in witnesses())/abs(control))
        reflection_errors = []
        for row in rows:
            if row['spec']['kind'] == 'reflection':
                ref = mp.mpc(*sixfield['rows'][row['spec']['family']]['kernel_values'][0])
                reflection_errors.append(abs(mp.mpc(*row['value'])-ref)/max(abs(ref), mp.mpf('1e-60')))
        return {'saved_matrix_errors': [str(v) for v in matrix_errors],
                'new_time_zero_errors': [str(v) for v in new_errors],
                'reflection_errors': [str(v) for v in reflection_errors],
                'pass': max(matrix_errors+new_errors+reflection_errors) < mp.mpf('1e-30')}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free-1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    paths = [coupled.OUTPUT, angular.OUTPUT, coupled.six.OUTPUT]
    payloads = [json.loads(p.read_text()) for p in paths]
    names = set()
    for payload in payloads:
        for name, expected in payload['hashes'].items():
            if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
                raise ValueError(f'Frozen source changed: {name}')
            names.add(name)
    names |= {str(p.relative_to(ROOT)) for p in paths}
    names |= {'scripts/allfield_structural_sparsity.py', 'docs/allfield_structural_sparsity_contract_20260924.md'}
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    started = time.monotonic()
    todo = tasks()
    with get_context('spawn').Pool(len(todo)) as pool:
        rows = pool.map(task, todo)
    result = {'scope': 'Derived zero mask on static purely magnetic backgrounds; not empirical pruning',
              'hashes': hashes, 'allowed_pairs': allowed_pairs(), 'witnesses': witnesses(), 'rows': rows,
              'checks': summarize(rows, *payloads), 'workers': len(todo), 'seconds': time.monotonic()-started}
    encoded = json.dumps(result, indent=2)+'\n'
    if len(encoded.encode()) > 1024**2:
        raise RuntimeError('1MiB output budget exceeded')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({'allowed': len(result['allowed_pairs']), 'witnesses': result['witnesses'],
                      'checks': result['checks'], 'workers': result['workers'], 'seconds': result['seconds']}, indent=2))


if __name__ == '__main__':
    main()
