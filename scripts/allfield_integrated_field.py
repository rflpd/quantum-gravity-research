"""Controlled integrated raw F-direction response, with separate errors."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
import numpy as np
from scripts import allfield_matrix_response as response
from scripts.allfield_propertime import ROOT, PANELS

OUTPUT = ROOT/'data/derived/allfield-integrated-field-v1/checks.json'
SETTINGS = ((16, 16, '1e-4'), (24, 16, '1e-4'), (24, 16, '5e-5'), (24, 24, '5e-5'))


def task(spec):
    case, sign, lo, hi = spec
    t_order, u_order, step = SETTINGS[case]
    start = time.monotonic()
    with mp.workdps(50):
        field, d, h, r, direction = response.fixture()
        field += sign*mp.mpf(step)*direction
        jets = response.jets
        ric = jets.einsum('abad->bd', r)
        jet = {'F': field, 'D': d, 'H': h, 'R': r, 'Ricci': ric,
               'scalar_R': np.asarray(jets.einsum('aa->', ric)).item(), 'sqrtg': mp.mpf(1)}
        prepared = jets.coefficients(jet)
        def integrand(t):
            return [mp.exp(-t)/t**3*jets.renormalized_kernel(jet, prepared, t, u_order)[0]]
        value = jets.magnetic.panels_integral(integrand, list(map(mp.mpf, (lo, hi))), t_order)[0]
        encoded = [mp.nstr(value.real, 48), mp.nstr(value.imag, 48)]
    return {'spec': spec, 'value': encoded, 'seconds': time.monotonic()-start}


def summarize(rows):
    with mp.workdps(50):
        values = {tuple(row['spec']): mp.mpc(*row['value']) for row in rows}
        derivatives = []
        for case, (_, _, step) in enumerate(SETTINGS):
            integrated = {sign: sum(values[case, sign, lo, hi] for lo, hi in zip(PANELS[:-1], PANELS[1:]))
                          for sign in (-1, 1)}
            derivatives.append((integrated[1]-integrated[-1])/(2*mp.mpf(step)))
        fine = derivatives[3]
        tail = (values[3, 1, '60', '90']-values[3, -1, '60', '90'])/(2*mp.mpf(SETTINGS[3][2]))
        denom = max(1, abs(fine))
        errors = {'t_error': abs(derivatives[1]-derivatives[0])/denom,
                  'field_step_error': abs(derivatives[2]-derivatives[1])/denom,
                  'u_error': abs(derivatives[3]-derivatives[2])/denom,
                  'tail_error': abs(tail)/denom, 'imaginary_error': abs(fine.imag)/denom}
        passed = all(errors[k] < mp.mpf('1e-6') for k in ('t_error', 'field_step_error', 'u_error'))
        passed = passed and errors['tail_error'] < mp.mpf('1e-18') and errors['imaginary_error'] < mp.mpf('1e-30')
        return {'response': mp.nstr(fine, 40), 'estimates': [mp.nstr(v, 40) for v in derivatives],
                **{k: str(v) for k, v in errors.items()}, 'pass': bool(passed)}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    names = ['scripts/allfield_integrated_field.py', 'scripts/allfield_matrix_response.py',
             'scripts/allfield_propertime.py', 'scripts/allfield_second_derivative.py',
             'scripts/allfield_first_gradient.py', 'scripts/allfield_curvature.py',
             'scripts/nled_jet_response.py', 'scripts/nled_curvature_action.py',
             'docs/allfield_integrated_field_contract_20260924.md']
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names}
    tasks = [(case, sign, lo, hi) for case in range(4) for sign in (-1, 1)
             for lo, hi in zip(PANELS[:-1], PANELS[1:])]
    tasks += [(3, sign, '60', '90') for sign in (-1, 1)]
    start = time.monotonic()
    with get_context('spawn').Pool(32) as pool:
        rows = pool.map(task, tasks)
    payload = {'scope': 'One integrated Euclidean raw F-direction response; not full current/interchange theorem',
               'hashes': hashes, 'rows': rows, 'checks': summarize(rows), 'workers': 32,
               'seconds': time.monotonic()-start}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        json.dump(payload, stream, indent=2)
        stream.write('\n')
    print(json.dumps({k: payload[k] for k in ('checks', 'workers', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
