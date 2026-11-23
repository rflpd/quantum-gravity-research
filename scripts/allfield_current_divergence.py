"""Parallel curved all-field Green identity from independent Euler pairings."""
import hashlib
import json
import math
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_mixed_current as mixed

ROOT = mixed.ROOT
OUTPUT = ROOT/'data/derived/allfield-current-divergence-v1/checks.json'
SETTINGS = (('.002', '.001', '5e-5'), ('.001', '.001', '5e-5'),
            ('.001', '.0005', '5e-5'), ('.001', '.001', '2.5e-5'))


def verified_input():
    payload = json.loads(mixed.OUTPUT.read_text())
    for name, expected in payload['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Input source changed: {name}')
    if mixed.summarize(payload['rows']) != payload['checks'] or not payload['checks']['pass']:
        raise ValueError('Input receipt decision mismatch')
    return payload


def task(spec):
    if spec[0] == 'coefficient':
        return mixed.task(spec)
    start = time.monotonic()
    with mp.workdps(50):
        _, spatial, location_sign, outer, inner, branch, sign = spec
        x = mp.mpf('.4')+location_sign*mp.mpf(spatial)
        base = mixed.metric.background.primitive(mixed.metric.values(x, mp.mpf(1)))
        h, a = mixed.metric.background.tangent(x, True), mixed.metric.background.tangent(x, False)
        if branch == 'metric':
            point = mixed.metric.geometry.shift(base, a, sign*mp.mpf(outer))
            v = mixed.metric.metric_potential(point, h, mp.mpf('.7'), mp.mpf(inner))[1]
            values = [v, v]
        else:
            point = mixed.metric.geometry.shift(base, h, sign*mp.mpf(outer))
            values = mixed.em.em_potential(point, a, mp.mpf('.7'), mp.mpf(inner))
        encoded = [[mp.nstr(v.real, 48), mp.nstr(v.imag, 48)] for v in values]
    return {'spec': spec, 'values': encoded, 'seconds': time.monotonic()-start}


def summarize(prior_rows, rows):
    with mp.workdps(50):
        data = {tuple(r['spec']): [mp.mpc(*v) for v in r['values']] for r in prior_rows+rows}
        x = mp.mpf('.4')
        u = lambda n: mp.diff(mixed.metric.background.metric_mode, x, n)
        v = lambda n: mp.diff(mixed.metric.background.photon_mode, x, n)
        def product_derivative(i, j, n, mode, order):
            return sum(math.comb(n, k)*data['coefficient', i, j, k][0]*mode(order+n-k)
                       for k in range(n+1))
        photon = v(0)*sum((-1)**j*product_derivative(i, j, j, u, i)
                          for i in range(3) for j in (1, 2, 3))
        metric = u(0)*sum((-1)**i*product_derivative(i, j, i, v, j)
                          for i in range(3) for j in (1, 2, 3))
        divergences = []
        for spatial, outer, inner in SETTINGS:
            values = []
            for omitted in (0, 1):
                def omega(location_sign):
                    def derivative(branch):
                        prefix = ('potential', spatial, location_sign, outer, inner, branch)
                        return (data[prefix+(1,)][omitted]-data[prefix+(-1,)][omitted])/(2*mp.mpf(outer))
                    return derivative('metric')-derivative('em')
                values.append((omega(1)-omega(-1))/(2*mp.mpf(spatial)))
            divergences.append(values)
        fine = divergences[1][0]
        denom = max(1, abs(photon), abs(metric))
        errors = {'bulk_error': abs(fine-photon+metric)/denom,
                  'spatial_step_error': abs(fine-divergences[0][0])/denom,
                  'outer_step_error': abs(fine-divergences[2][0])/denom,
                  'inner_step_error': abs(fine-divergences[3][0])/denom,
                  'ordered_H_omission_error': abs(divergences[1][1]-photon+metric)/denom}
        passed = all(errors[k] < mp.mpf('1e-5') for k in
                     ('bulk_error', 'spatial_step_error', 'outer_step_error', 'inner_step_error'))
        passed = passed and errors['ordered_H_omission_error'] > mp.mpf('1e-7')
        return {'divergence': mp.nstr(fine, 40), 'photon_pairing': mp.nstr(photon, 40),
                'metric_pairing': mp.nstr(metric, 40), **{k: str(v) for k, v in errors.items()}, 'pass': bool(passed)}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    prior = verified_input()
    paths = list(prior['hashes'])+['scripts/allfield_current_divergence.py',
                                 'docs/allfield_divergence_contract_20260924.md', str(mixed.OUTPUT.relative_to(ROOT))]
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in paths}
    tasks = [('coefficient', i, j, max(i, j)) for i in range(3) for j in (1, 2, 3)]
    tasks += [('potential', spatial, location_sign, outer, inner, branch, sign)
              for spatial, outer, inner in SETTINGS for location_sign in (-1, 1)
              for branch in ('metric', 'em') for sign in (-1, 1)]
    start = time.monotonic()
    with get_context('spawn').Pool(32) as pool:
        rows = pool.map(task, tasks)
    payload = {'scope': 'Restricted Euclidean off-shell all-field Green identity at fixed proper time',
               'hashes': hashes, 'rows': rows, 'checks': summarize(prior['rows'], rows),
               'workers': 32, 'seconds': time.monotonic()-start}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        json.dump(payload, stream, indent=2)
        stream.write('\n')
    print(json.dumps({k: payload[k] for k in ('checks', 'workers', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
