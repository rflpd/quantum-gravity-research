"""Angularly integrated quotient Hessian at one radius and proper time."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_angular_reduction as angular

coupled = angular.coupled
ROOT = angular.ROOT
DIRECTORY = ROOT/'data/derived/allfield-angular-hessian-v1'
OUTPUT, CHECKPOINT = DIRECTORY/'checks.json', DIRECTORY/'entries.jsonl'


def tasks():
    return [{'id': n, 'node': node, 'i': i, 'j': j} for n, (node, i, j) in
            enumerate((node, i, j) for node in (0, 1) for i in range(33) for j in range(i, 33))]


def task(spec):
    started = time.monotonic()
    with mp.workdps(60):
        x = mp.mpf(0) if spec['node'] == 0 else mp.sqrt(mp.mpf(3)/5)
        theta = mp.acos(x)
        i, j = spec['i'], spec['j']
        def evaluate(a, b=0):
            values = [mp.mpf(0)]*33
            values[i] += a
            values[j] += b
            return angular.density(coupled.quotient.lift(values), theta)/mp.sin(theta)
        value = mp.diff(evaluate, mp.mpf(0), 2) if i == j else mp.diff(evaluate, (mp.mpf(0), mp.mpf(0)), (1, 1))
        encoded = [mp.nstr(value.real, 55), mp.nstr(value.imag, 55)]
    return {'spec': spec, 'value': encoded, 'seconds': time.monotonic()-started}


def matrices(rows):
    nodes = [mp.matrix(33), mp.matrix(33)]
    for row in rows:
        s = row['spec']
        nodes[s['node']][s['i'], s['j']] = nodes[s['node']][s['j'], s['i']] = mp.mpc(*row['value'])
    result = 2*mp.pi*(mp.mpf(8)/9*nodes[0]+mp.mpf(10)/9*nodes[1])
    return nodes, result


def summarize(rows, prior):
    with mp.workdps(60):
        nodes, result = matrices(rows)
        lookup = {(row['spec']['k'], row['spec']['node']): mp.mpc(*row['value']) for row in prior['rows']}
        rules = prior['design']['rules']
        checks = []
        for k in range(3):
            direction = coupled.quotient.coordinates(coupled.probe(k))
            contraction = lambda h: sum(direction[i]*h[i, j]*direction[j] for i in range(33) for j in range(33))
            reference = 2*mp.pi*sum(mp.mpf(weight)*lookup[k, key] for key, weight in rules['5'])
            actual = contraction(result)
            scale = max(abs(actual), abs(reference), mp.mpf('1e-60'))
            errors = [abs(contraction(nodes[n])-lookup[k, key])/max(abs(lookup[k, key]), mp.mpf('1e-60'))
                      for n, key in enumerate(('fit0', 'g3_2'))]
            mixed = sum(direction[i]*result[i, j]*direction[j] for i in range(33) for j in range(33)
                        if (coupled.quotient.SURVIVORS[i][0] in ('p0', 'p1')) !=
                           (coupled.quotient.SURVIVORS[j][0] in ('p0', 'p1')))
            integrated_error = abs(actual-reference)/scale
            checks.append({'k': k, 'contraction': [mp.nstr(actual.real, 50), mp.nstr(actual.imag, 50)],
                           'node_errors': [str(error) for error in errors],
                           'integrated_error': str(integrated_error), 'mixed_omission': str(abs(mixed)/scale),
                           'pass': integrated_error < mp.mpf('1e-25') and max(errors) < mp.mpf('1e-25')})
        norm = max(max(abs(value) for value in result), mp.mpf('1e-60'))
        imaginary = max(abs(value.imag) for value in result)/norm
        return {'probes': checks, 'imaginary_error': str(imaginary),
                'pass': all(row['pass'] for row in checks) and imaginary < mp.mpf('1e-30')
                        and max(mp.mpf(row['mixed_omission']) for row in checks) > mp.mpf('1e-4')}


def main():
    if OUTPUT.exists() or CHECKPOINT.exists():
        raise FileExistsError('Preserve angular-matrix receipt/checkpoint')
    if shutil.disk_usage(ROOT).free-4*1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    prior = json.loads(angular.OUTPUT.read_text())
    if not prior['checks']['pass']:
        raise ValueError('Angular support checks failed')
    for name, expected in prior['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    names = set(prior['hashes']) | {'scripts/allfield_angular_hessian.py',
        'docs/allfield_angular_hessian_contract_20260924.md', str(angular.OUTPUT.relative_to(ROOT))}
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    todo, rows = tasks(), []
    started = time.monotonic()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    with CHECKPOINT.open('x') as stream, get_context('spawn').Pool(32) as pool:
        for row in pool.imap_unordered(task, todo):
            stream.write(json.dumps(row)+'\n')
            stream.flush()
            rows.append(row)
            if len(rows) % 128 == 0 or len(rows) == len(todo):
                print(f'Completed {len(rows)}/{len(todo)} angular entries in {time.monotonic()-started:.1f}s', flush=True)
    rows.sort(key=lambda r: r['spec']['id'])
    with mp.workdps(60):
        _, matrix = matrices(rows)
        encoded_matrix = [[[mp.nstr(matrix[i, j].real, 55), mp.nstr(matrix[i, j].imag, 55)]
                           for j in range(33)] for i in range(33)]
    payload = {'scope': 'Full angular curvature Hessian at r2,t=.7; no proper-time integration or flux',
               'hashes': hashes, 'rows': rows, 'matrix': encoded_matrix, 'checks': summarize(rows, prior),
               'workers': 32, 'seconds': time.monotonic()-started}
    encoded = json.dumps(payload, indent=2)+'\n'
    if len(encoded.encode())+CHECKPOINT.stat().st_size > 4*1024**2:
        raise RuntimeError('4MiB budget exceeded; checkpoint retained')
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({key: payload[key] for key in ('checks', 'workers', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
