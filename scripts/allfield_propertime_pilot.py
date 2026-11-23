"""Bounded proper-time integration of one unreduced coupled-field probe."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_structural_sparsity as sparsity

coupled = sparsity.coupled
six = coupled.six
ROOT = sparsity.ROOT
DIRECTORY = ROOT/'data/derived/allfield-propertime-pilot-v1'
OUTPUT, CHECKPOINT = DIRECTORY/'checks.json', DIRECTORY/'nodes.jsonl'
PANELS = ('0', '1', '4', '12', '24', '40')


def tasks():
    result = []
    with mp.workdps(60):
        for case, order, u in (('coarse', 6, 12), ('fine', 10, 12), ('ucheck', 10, 20)):
            nodes, weights = mp.gauss_quadrature(order, 'legendre')
            for lo, hi in zip(PANELS[:-1], PANELS[1:]):
                a, b = mp.mpf(lo), mp.mpf(hi)
                for x, weight in zip(nodes, weights):
                    for angular in (0, 1):
                        result.append({'case': case, 'lo': lo, 'hi': hi, 'angular': angular,
                                       't': mp.nstr((a+b+(b-a)*x)/2, 60),
                                       'weight': mp.nstr((b-a)*weight/2, 60), 'u': u})
        for angular in (0, 1):
            for case, proper in (('weak', '0'), ('limit', '.0001'), ('limit', '.00005')):
                result.append({'case': case, 'angular': angular, 't': proper, 'u': 20})
    return [{**spec, 'id': i} for i, spec in enumerate(result)]


def prepared(profiles, theta):
    conversion = mp.mpf(3)/10000000
    canonical = {name: {key: value/(conversion if name in ('p0', 'p1', 's') else 1)
                        for key, value in row.items()} for name, row in profiles.items()}
    primitive = six.euclidean_primitive('2', '.5', mp.mpf(10000000)/3, theta, canonical)
    for name in ('a1', 'a2', 'a3'):
        primitive[name] *= conversion
    return six.matrix.jets.covariant_jet(primitive, '1000')


def task(spec):
    started = time.monotonic()
    with mp.workdps(60):
        theta = mp.acos(0 if spec['angular'] == 0 else mp.sqrt(mp.mpf(3)/5))
        direction = coupled.probe(0)
        proper = mp.mpf(spec['t'])
        def evaluate(amplitude):
            jet = prepared(coupled.scaled(direction, amplitude), theta)
            if spec['case'] == 'weak':
                kernel = six.matrix.jets.weak_invariants(jet)['SI']
            else:
                kernel = six.matrix.projected_kernel(jet['F'], jet['D'], jet['H'], jet['R'], proper, spec['u'])/proper**3
            return jet['sqrtg']*kernel/mp.sin(theta)
        value = mp.diff(evaluate, mp.mpf(0), 2)
        encoded = [mp.nstr(value.real, 55), mp.nstr(value.imag, 55)]
    return {'spec': spec, 'value': encoded, 'seconds': time.monotonic()-started}


def summarize(rows):
    with mp.workdps(60):
        panels = {case: {lo: mp.mpc(0) for lo in PANELS[:-1]}
                  for case in ('coarse', 'fine', 'ucheck')}
        weak = {r['spec']['angular']: mp.mpc(*r['value']) for r in rows if r['spec']['case'] == 'weak'}
        limits = []
        for row in rows:
            spec, value = row['spec'], mp.mpc(*row['value'])
            if spec['case'] in panels:
                angular_weight = 2*mp.pi*mp.mpf((8, 10)[spec['angular']])/9
                panels[spec['case']][spec['lo']] += angular_weight*mp.mpf(spec['weight'])*mp.exp(-mp.mpf(spec['t']))*value
            elif spec['case'] == 'limit':
                ref = weak[spec['angular']]
                if abs(ref) < mp.mpf('1e-50'):
                    raise ValueError('Unresolved weak reference')
                limits.append(abs(value-ref)/abs(ref))
        totals = {case: sum(parts.values()) for case, parts in panels.items()}
        norm = abs(totals['ucheck'])
        if norm < mp.mpf('1e-50'):
            raise ValueError('Unresolved integral normalization')
        errors = {'order': abs(totals['fine']-totals['coarse'])/norm,
                  'u_order': abs(totals['ucheck']-totals['fine'])/norm,
                  'last_panel': abs(panels['ucheck']['24'])/norm,
                  'imaginary': abs(totals['ucheck'].imag)/norm,
                  'small_time': max(limits)}
        thresholds = {'order': '1e-6', 'u_order': '1e-6', 'last_panel': '1e-8',
                      'imaginary': '1e-30', 'small_time': '1e-7'}
        encode = lambda value: [mp.nstr(value.real, 50), mp.nstr(value.imag, 50)]
        return {'integrals': {key: encode(v) for key, v in totals.items()},
                'panels': {case: {lo: encode(v) for lo, v in parts.items()} for case, parts in panels.items()},
                'errors': {key: str(v) for key, v in errors.items()},
                'limit_errors': [str(v) for v in limits],
                'pass': all(errors[key] < mp.mpf(thresholds[key]) for key in errors)}


def main():
    if OUTPUT.exists() or CHECKPOINT.exists():
        raise FileExistsError('Preserve pilot output/checkpoint')
    if shutil.disk_usage(ROOT).free-4*1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    prior = json.loads(sparsity.OUTPUT.read_text())
    if not prior['checks']['pass']:
        raise ValueError('Prior structural checks failed')
    for name, digest in prior['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Frozen source changed: {name}')
    names = set(prior['hashes']) | {str(sparsity.OUTPUT.relative_to(ROOT)),
        'scripts/allfield_propertime_pilot.py', 'docs/allfield_propertime_pilot_contract_20260924.md'}
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    rows, todo = [], tasks()
    started = time.monotonic()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    with CHECKPOINT.open('x') as stream, get_context('spawn').Pool(32) as pool:
        for row in pool.imap_unordered(task, todo):
            stream.write(json.dumps(row)+'\n')
            stream.flush()
            rows.append(row)
            if len(rows)%32 == 0 or len(rows) == len(todo):
                print(f'Completed {len(rows)}/{len(todo)} in {time.monotonic()-started:.1f}s', flush=True)
    rows.sort(key=lambda r: r['spec']['id'])
    result = {'scope': 'One coupled directional integral, t in [0,40], no physical prefactor or tail certificate',
              'hashes': hashes, 'rows': rows, 'checks': summarize(rows), 'workers': 32,
              'seconds': time.monotonic()-started}
    encoded = json.dumps(result, indent=2)+'\n'
    if len(encoded.encode())+CHECKPOINT.stat().st_size > 4*1024**2:
        raise RuntimeError('4MiB cap exceeded; checkpoint retained')
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({key: result[key] for key in ('checks', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
