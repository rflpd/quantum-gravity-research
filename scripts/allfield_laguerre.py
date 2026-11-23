"""Weight-matched proper-time quadrature and finite tail diagnostics."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_propertime_pilot as pilot

ROOT = pilot.ROOT
DIRECTORY = ROOT/'data/derived/allfield-laguerre-v1'
OUTPUT, CHECKPOINT = DIRECTORY/'checks.json', DIRECTORY/'nodes.jsonl'


def tasks():
    result = []
    with mp.workdps(60):
        for case, order in (('coarse', 12), ('fine', 20), ('tail', 8)):
            nodes, weights = mp.gauss_quadrature(order, 'legendre' if case == 'tail' else 'laguerre')
            for node, weight in zip(nodes, weights):
                proper = 50+10*node if case == 'tail' else node
                weight = 10*weight if case == 'tail' else weight
                for k in range(3):
                    for angular in (0, 1):
                        result.append({'case': case, 'k': k, 'angular': angular,
                                       't': mp.nstr(proper, 60), 'weight': mp.nstr(weight, 60)})
    return [{**s, 'id': i} for i, s in enumerate(result)]


def task(spec):
    started = time.monotonic()
    with mp.workdps(60):
        theta = mp.acos(0 if spec['angular'] == 0 else mp.sqrt(mp.mpf(3)/5))
        direction = pilot.coupled.probe(spec['k'])
        proper = mp.mpf(spec['t'])
        def evaluate(amplitude):
            jet = pilot.prepared(pilot.coupled.scaled(direction, amplitude), theta)
            kernel = pilot.six.matrix.projected_kernel(jet['F'], jet['D'], jet['H'], jet['R'], proper, 20)
            return jet['sqrtg']*kernel/(mp.sin(theta)*proper**3)
        value = mp.diff(evaluate, mp.mpf(0), 2)
        encoded = [mp.nstr(value.real, 55), mp.nstr(value.imag, 55)]
    return {'spec': spec, 'value': encoded, 'seconds': time.monotonic()-started}


def summarize(rows, previous):
    with mp.workdps(60):
        totals = [{case: mp.mpc(0) for case in ('coarse', 'fine', 'tail')} for _ in range(3)]
        absolute = [mp.mpf(0)]*3
        for row in rows:
            s = row['spec']
            weight = 2*mp.pi*mp.mpf((8, 10)[s['angular']])/9*mp.mpf(s['weight'])
            if s['case'] == 'tail':
                weight *= mp.exp(-mp.mpf(s['t']))
            contribution = weight*mp.mpc(*row['value'])
            totals[s['k']][s['case']] += contribution
            if s['case'] == 'tail':
                absolute[s['k']] += abs(contribution)
        results = []
        encode = lambda v: [mp.nstr(v.real, 50), mp.nstr(v.imag, 50)]
        for k, values in enumerate(totals):
            norm = abs(values['fine'])
            if norm < mp.mpf('1e-50'):
                raise ValueError('Unresolved integral normalization')
            errors = {'order': abs(values['fine']-values['coarse'])/norm,
                      'imaginary': abs(values['fine'].imag)/norm,
                      'absolute_tail': absolute[k]/norm}
            passed = errors['order'] < mp.mpf('1e-6') and errors['imaginary'] < mp.mpf('1e-30') and errors['absolute_tail'] < mp.mpf('1e-12')
            if k == 0:
                ref = mp.mpc(*previous['checks']['integrals']['ucheck'])
                errors['panel'] = abs(values['fine']-ref)/norm
                passed = passed and errors['panel'] < mp.mpf('1e-6')
            results.append({'k': k, 'integrals': {key: encode(v) for key, v in values.items()},
                            'absolute_tail': str(absolute[k]), 'errors': {key: str(v) for key, v in errors.items()},
                            'pass': bool(passed)})
        return {'probes': results, 'pass': all(r['pass'] for r in results)}


def main():
    if OUTPUT.exists() or CHECKPOINT.exists():
        raise FileExistsError('Preserve Laguerre output/checkpoint')
    if shutil.disk_usage(ROOT).free-4*1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    previous = json.loads(pilot.OUTPUT.read_text())
    if not previous['checks']['pass']:
        raise ValueError('Prior pilot failed')
    for name, digest in previous['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Frozen source changed: {name}')
    names = set(previous['hashes']) | {str(pilot.OUTPUT.relative_to(ROOT)),
        'scripts/allfield_laguerre.py', 'docs/allfield_laguerre_contract_20260924.md'}
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    started = time.monotonic()
    rows, todo = [], tasks()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    with CHECKPOINT.open('x') as stream, get_context('spawn').Pool(32) as pool:
        for row in pool.imap_unordered(task, todo):
            stream.write(json.dumps(row)+'\n')
            stream.flush()
            rows.append(row)
            if len(rows)%32 == 0 or len(rows) == len(todo):
                print(f'Completed {len(rows)}/{len(todo)} in {time.monotonic()-started:.1f}s', flush=True)
    rows.sort(key=lambda r: r['spec']['id'])
    result = {'scope': 'Three normalized Euclidean probe integrals; empirical quadrature/tail controls only',
              'hashes': hashes, 'rows': rows, 'checks': summarize(rows, previous),
              'workers': 32, 'seconds': time.monotonic()-started}
    encoded = json.dumps(result, indent=2)+'\n'
    if len(encoded.encode())+CHECKPOINT.stat().st_size > 4*1024**2:
        raise RuntimeError('4MiB cap exceeded; checkpoint retained')
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({key: result[key] for key in ('checks', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
