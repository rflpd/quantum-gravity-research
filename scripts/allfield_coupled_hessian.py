"""Full local quotient Hessian and unreduced physical-jet directional checks."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_gauge_quotient as quotient

six = quotient.six
ROOT = quotient.ROOT
DIRECTORY = ROOT/'data/derived/allfield-coupled-hessian-v1'
OUTPUT, CHECKPOINT = DIRECTORY/'checks.json', DIRECTORY/'entries.jsonl'


def probe(k):
    result = quotient.empty()
    for i, (name, nt, nr) in enumerate(quotient.SLOTS):
        result[name][nt, nr] = mp.mpf((-1)**(i+k)*(1+(i*(k+2)) % 5))/17
    result['p0'][0, 1], result['p1'][1, 0] = mp.mpf(k+1)/3, -mp.mpf(1)/7
    return result


def scaled(profiles, amplitude):
    return {name: {key: amplitude*value for key, value in row.items()} for name, row in profiles.items()}


def prepared(profiles, scale=1):
    conversion = mp.mpf(3)/10000000
    canonical = {name: {key: value/(conversion if name in ('p0', 'p1', 's') else 1)
                        for key, value in row.items()} for name, row in profiles.items()}
    values = six.benchmark_jet(canonical)
    for name in ('F', 'D', 'H'):
        values[name] *= scale
    return values


def density(profiles, route='projected', order=12, scale=1):
    values = prepared(profiles, scale)
    if route == 'weak':
        return mp.mpf('.7')**3*values['sqrtg']*six.matrix.jets.weak_invariants(values)['SI']
    evaluate = six.matrix.matrix_kernel if route == 'matrix' else six.matrix.projected_kernel
    return values['sqrtg']*evaluate(values['F'], values['D'], values['H'], values['R'], mp.mpf('.7'), order)


def tasks():
    result = [{'kind': 'entry', 'i': i, 'j': j} for i in range(33) for j in range(i, 33)]
    for k in range(3):
        for step, order in (('.0001', 12), ('.00005', 12), ('.00005', 20)):
            result.append({'kind': 'probe', 'k': k, 'route': 'matrix', 'step': step, 'order': order, 'scale': '1'})
        result.append({'kind': 'probe', 'k': k, 'route': 'projected', 'step': None, 'order': 20, 'scale': '.001'})
        result.append({'kind': 'probe', 'k': k, 'route': 'weak', 'step': None, 'order': 20, 'scale': '1'})
    return [{**s, 'id': i} for i, s in enumerate(result)]


def preflight():
    quotient.exact_audit()
    with mp.workdps(60):
        for k in range(3):
            for step in ('-.0002', '.0002'):
                values = prepared(scaled(probe(k), mp.mpf(step)))
                if abs(mp.det(mp.matrix(values['F'].tolist()))) < mp.mpf('1e-30'):
                    raise ValueError('Selected matrix probe is not invertible')


def task(spec):
    start = time.monotonic()
    with mp.workdps(60):
        samples = []
        if spec['kind'] == 'entry':
            i, j = spec['i'], spec['j']
            def evaluate(a, b=0):
                values = [mp.mpf(0)]*33
                values[i] += a
                values[j] += b
                return density(quotient.lift(values))
            value = mp.diff(evaluate, mp.mpf(0), 2) if i == j else mp.diff(evaluate, (mp.mpf(0), mp.mpf(0)), (1, 1))
        else:
            direction = probe(spec['k'])
            evaluate = lambda a: density(scaled(direction, a), spec['route'], spec['order'], mp.mpf(spec['scale']))
            if spec['step'] is None:
                value = mp.diff(evaluate, mp.mpf(0), 2)
            else:
                h = mp.mpf(spec['step'])
                samples = [evaluate(n*h) for n in (-2, -1, 1, 2)]
                value = (samples[0]+samples[3]-samples[1]-samples[2])/(3*h*h)
        encode = lambda v: [mp.nstr(v.real, 55), mp.nstr(v.imag, 55)]
        return {'spec': spec, 'value': encode(value), 'samples': [encode(v) for v in samples],
                'seconds': time.monotonic()-start}


def reconstruct(rows):
    hessian = mp.matrix(33)
    for row in rows:
        if row['spec']['kind'] == 'entry':
            i, j = row['spec']['i'], row['spec']['j']
            hessian[i, j] = hessian[j, i] = mp.mpc(*row['value'])
    return hessian


def summarize(rows):
    with mp.workdps(60):
        hessian = reconstruct(rows)
        directions = {(r['spec']['k'], r['spec']['route'], r['spec']['step'], r['spec']['order']): mp.mpc(*r['value'])
                      for r in rows if r['spec']['kind'] == 'probe'}
        checks = []
        for k in range(3):
            v = quotient.coordinates(probe(k))
            full = sum(v[i]*hessian[i, j]*v[j] for i in range(33) for j in range(33))
            mixed = sum(v[i]*hessian[i, j]*v[j] for i in range(33) for j in range(33)
                        if (quotient.SURVIVORS[i][0] in ('p0', 'p1')) != (quotient.SURVIVORS[j][0] in ('p0', 'p1')))
            fine = directions[k, 'matrix', '.00005', 20]
            ref = directions[k, 'weak', None, 20]
            weak = directions[k, 'projected', None, 20]/mp.mpf('.001')**2
            denom = max(abs(full), abs(fine), abs(ref), mp.mpf('1e-60'))
            errors = {'route_error': abs(full-fine)/denom,
                      'step_error': abs(directions[k, 'matrix', '.0001', 12]-directions[k, 'matrix', '.00005', 12])/denom,
                      'order_error': abs(fine-directions[k, 'matrix', '.00005', 12])/denom,
                      'weak_error': abs(weak-ref)/max(abs(ref), mp.mpf('1e-60')),
                      'mixed_omission': abs(mixed)/denom}
            checks.append({'k': k, 'contraction': mp.nstr(full, 45), 'weak_reference': mp.nstr(ref, 45),
                           **{name: str(value) for name, value in errors.items()},
                           'pass': all(errors[name] < mp.mpf('1e-5') for name in ('route_error', 'step_error', 'order_error'))
                                   and errors['weak_error'] < mp.mpf('1e-4')})
        norm = max(max(abs(v) for v in hessian), mp.mpf('1e-60'))
        imaginary = max(abs(v.imag) for v in hessian)/norm
        return {'probes': checks, 'imaginary_error': str(imaginary),
                'pass': all(r['pass'] for r in checks) and imaginary < mp.mpf('1e-30')
                        and max(mp.mpf(r['mixed_omission']) for r in checks) > mp.mpf('1e-4')}


def main():
    if OUTPUT.exists() or CHECKPOINT.exists():
        raise FileExistsError('Preserve existing Hessian receipt/checkpoint')
    if shutil.disk_usage(ROOT).free-4*1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    prior = json.loads(quotient.OUTPUT.read_text())
    for name, expected in prior['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    names = set(prior['hashes']) | {'scripts/allfield_coupled_hessian.py',
        'docs/allfield_coupled_hessian_contract_20260924.md', str(quotient.OUTPUT.relative_to(ROOT))}
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    preflight()
    todo, rows = tasks(), []
    start = time.monotonic()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    with CHECKPOINT.open('x') as stream, get_context('spawn').Pool(32) as pool:
        for row in pool.imap_unordered(task, todo):
            stream.write(json.dumps(row)+'\n')
            stream.flush()
            rows.append(row)
            if len(rows) % 64 == 0 or len(rows) == len(todo):
                print(f'Completed {len(rows)}/{len(todo)} tasks in {time.monotonic()-start:.1f}s', flush=True)
    rows.sort(key=lambda row: row['spec']['id'])
    result = {'scope': 'Full33-coordinate local Euclidean Hessian at t=.7; not an integrated physical operator',
              'hashes': hashes, 'rows': rows, 'checks': summarize(rows),
              'workers': 32, 'seconds': time.monotonic()-start}
    encoded = json.dumps(result, indent=2)+'\n'
    if len(encoded.encode())+CHECKPOINT.stat().st_size > 4*1024**2:
        raise RuntimeError('4MiB output budget exceeded; checkpoint preserved')
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({k: result[k] for k in ('checks', 'workers', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
