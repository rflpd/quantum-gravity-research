"""Bounded parallel all-field covariant/current-Hessian comparison."""
import hashlib
import json
import math
from multiprocessing import get_context
from pathlib import Path
import shutil
import time

import mpmath as mp
from scripts import allfield_em_potential as em
from scripts import allfield_metric_potential as metric

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT/'data/derived/allfield-mixed-current-v1/checks.json'
SETTINGS = (('.002', '5e-5'), ('.001', '1e-4'), ('.001', '5e-5'))


def mixed_coefficient(x, i, j):
    values = metric.values(x, mp.mpf(1))
    def changed(a, b):
        v = [row.copy() for row in values]
        v[i][0] += a
        v[j][3] += b
        return metric.density(v, mp.mpf('.7'))
    return mp.diff(changed, (mp.mpf(0), mp.mpf(0)), (1, 1))


def task(spec):
    start = time.monotonic()
    with mp.workdps(50):
        x = mp.mpf('.4')
        if spec[0] == 'coefficient':
            _, i, j, n = spec
            value = mp.diff(lambda y: mixed_coefficient(y, i, j), x, n)
            values = [value]
        else:
            _, outer, inner, branch, sign = spec
            base = metric.background.primitive(metric.values(x, mp.mpf(1)))
            h, a = metric.background.tangent(x, True), metric.background.tangent(x, False)
            if branch == 'metric':
                point = metric.geometry.shift(base, a, sign*mp.mpf(outer))
                value = metric.metric_potential(point, h, mp.mpf('.7'), mp.mpf(inner))[1]
                values = [value, value]
            else:
                point = metric.geometry.shift(base, h, sign*mp.mpf(outer))
                values = em.em_potential(point, a, mp.mpf('.7'), mp.mpf(inner))
        encoded = [[mp.nstr(v.real, 48), mp.nstr(v.imag, 48)] for v in values]
    return {'spec': spec, 'values': encoded, 'seconds': time.monotonic()-start}


def summarize(rows):
    with mp.workdps(50):
        data = {tuple(row['spec']): [mp.mpc(*v) for v in row['values']] for row in rows}
        x = mp.mpf('.4')
        u = lambda n: mp.diff(metric.background.metric_mode, x, n)
        v = lambda n: mp.diff(metric.background.photon_mode, x, n)
        def product_derivative(i, j, k, field, field_order):
            return sum(math.comb(k, l)*data['coefficient', i, j, l][0]*field(field_order+k-l)
                       for l in range(k+1))
        metric_part = sum((-1)**k*product_derivative(i, j, k, v, j)*u(i-1-k)
                          for i in (1, 2) for k in range(i) for j in (1, 2, 3))
        em_part = sum((-1)**k*product_derivative(i, j, k, u, i)*v(j-1-k)
                      for j in (1, 2, 3) for k in range(j) for i in (0, 1, 2))
        canonical = metric_part-em_part
        results = []
        for outer, inner in SETTINGS:
            pair = []
            for index in (0, 1):
                derivative = lambda branch: (data['potential', outer, inner, branch, 1][index]
                                              -data['potential', outer, inner, branch, -1][index])/(2*mp.mpf(outer))
                pair.append(derivative('metric')-derivative('em'))
            results.append(pair)
        fine, wrong = results[-1]
        denom = max(1, abs(canonical))
        errors = {'action_error': abs(fine-canonical)/denom,
                  'outer_step_error': abs(fine-results[0][0])/denom,
                  'inner_step_error': abs(fine-results[1][0])/denom,
                  'ordered_H_omission_error': abs(wrong-canonical)/denom}
        passed = all(errors[key] < mp.mpf('1e-5') for key in ('action_error', 'outer_step_error', 'inner_step_error'))
        passed = passed and errors['ordered_H_omission_error'] > mp.mpf('1e-7')
        return {'canonical': mp.nstr(canonical, 40), 'covariant': mp.nstr(fine, 40),
                **{key: str(value) for key, value in errors.items()}, 'pass': bool(passed)}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free < 100*1024**3:
        raise RuntimeError('100GiB disk reserve violated')
    sources = ['scripts/allfield_mixed_current.py', 'scripts/allfield_em_potential.py',
               'scripts/allfield_metric_potential.py', 'scripts/weak_loop_curved_bulk.py',
               'scripts/weak_loop_curved_current.py', 'scripts/allfield_first_gradient.py',
               'scripts/allfield_second_derivative.py', 'scripts/allfield_curvature.py',
               'scripts/allfield_matrix_response.py', 'scripts/nled_jet_response.py',
               'scripts/nled_curvature_action.py', 'docs/allfield_mixed_contract_20260924.md']
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sources}
    tasks = [('coefficient', i, j, n) for i in range(3) for j in (1, 2, 3)
             for n in range(max(i-1, j-1)+1)]
    tasks += [('potential', outer, inner, branch, sign) for outer, inner in SETTINGS
              for branch in ('metric', 'em') for sign in (-1, 1)]
    start = time.monotonic()
    with get_context('spawn').Pool(min(32, len(tasks))) as pool:
        rows = pool.map(task, tasks)
    result = {'scope': 'Fixed-proper-time restricted curved mixed current; not bulk-divergence or flux',
              'hashes': hashes, 'rows': rows, 'checks': summarize(rows), 'workers': min(32, len(tasks)),
              'seconds': time.monotonic()-start}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps({key: result[key] for key in ('checks', 'workers', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
