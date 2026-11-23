"""Bounded selected coefficient integrations; run with python -m scripts..."""
import hashlib
import json
from multiprocessing import get_context
from pathlib import Path
import shutil
import time

import mpmath as mp
from scripts import allfield_second_derivative as second
from scripts import allfield_curvature as curvature

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT/'data/derived/allfield-propertime-v1/responses.json'
PANELS = ('0', '.01', '.1', '1', '5', '20', '60')


def task(arguments):
    scale, order, tail = arguments
    start = time.monotonic()
    with mp.workdps(50):
        field, h, _ = second.fixture(mp.mpf(scale))
        r = curvature.curvature_fixture()
        panels = list(map(mp.mpf, ('60', '90') if tail else PANELS))
        rows = []
        for lo, hi in zip(panels[:-1], panels[1:]):
            def integrand(t):
                weight = mp.exp(-t)/t**3
                return [weight*second.contract(second.coefficient(field, t), h),
                        weight*curvature.contract(curvature.coefficient(field, t), r)]
            values = second.jets.magnetic.panels_integral(integrand, [lo, hi], order)
            rows.append({'lo': str(lo), 'hi': str(hi),
                         'values': [[mp.nstr(v.real, 48), mp.nstr(v.imag, 48)] for v in values]})
    return {'scale': scale, 'order': order, 'tail': tail, 'panels': rows,
            'seconds': time.monotonic()-start}


def totals(row):
    return [sum(mp.mpc(*values[k]) for panel in row['panels'] for values in [panel['values']]) for k in range(2)]


def summarize(rows):
    checks = []
    with mp.workdps(50):
        for scale in ('1e-6', '1'):
            selected = {(row['order'], row['tail']): totals(row) for row in rows if row['scale'] == scale}
            coarse, fine, tail = selected[16, False], selected[24, False], selected[24, True]
            for k, name in enumerate(('QH', 'ZR')):
                denom = max(abs(fine[k]), mp.mpf('1e-40'))
                order_error = abs(fine[k]-coarse[k])/denom
                tail_fraction = abs(tail[k])/denom
                imaginary = abs(fine[k].imag)/denom
                checks.append({'scale': scale, 'coefficient': name,
                               'integral': mp.nstr(fine[k].real, 40),
                               'order_error': str(order_error), 'tail_fraction': str(tail_fraction),
                               'imaginary_fraction': str(imaginary),
                               'pass': bool(order_error < mp.mpf('1e-7') and tail_fraction < mp.mpf('1e-18')
                                            and imaginary < mp.mpf('1e-35'))})
            if scale == '1e-6':
                field, h, _ = second.fixture(mp.mpf(scale))
                expected = second.simplified_weak_response(field, h, mp.mpf(1))
                error = abs(fine[0]/expected-1)
                checks.append({'check': 'weak_Q_integral', 'relative_error': str(error),
                               'pass': bool(error < mp.mpf('1e-8'))})
    return checks


def main():
    if OUTPUT.exists():
        raise FileExistsError(f'Refusing overwrite: {OUTPUT}')
    if shutil.disk_usage(ROOT).free < 100*1024**3:
        raise RuntimeError('100 GiB disk reserve violated')
    paths = ['scripts/allfield_propertime.py', 'scripts/allfield_second_derivative.py',
             'scripts/allfield_curvature.py', 'scripts/nled_jet_response.py',
             'scripts/nled_curvature_action.py', 'docs/allfield_propertime_contract_20260924.md']
    hashes = {path: hashlib.sha256((ROOT/path).read_bytes()).hexdigest() for path in paths}
    arguments = [(scale, order, tail) for scale in ('1e-6', '1')
                 for order, tail in ((16, False), (24, False), (24, True))]
    start = time.monotonic()
    with get_context('spawn').Pool(6) as pool:
        rows = pool.map(task, arguments)
    checks = summarize(rows)
    payload = {'scope': 'Selected Euclidean raw Q and Z weighted proper-time responses; not full current',
               'hashes': hashes, 'workers': 6, 'dps': 50, 'rows': rows, 'checks': checks,
               'all_pass': all(row['pass'] for row in checks), 'seconds': time.monotonic()-start}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        json.dump(payload, stream, indent=2)
        stream.write('\n')
    print(json.dumps({key: payload[key] for key in ('checks', 'all_pass', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
