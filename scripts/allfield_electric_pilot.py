"""Spherical electric-slot Hessian: nonzero matrix limit versus zero-block route."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_mode_inventory as inventory
from scripts import allfield_matrix_response as matrix

ROOT = inventory.ROOT
OUTPUT = ROOT/'data/derived/allfield-electric-pilot-v1/checks.json'
MU = '1000'


def primitive(amplitude, scale=1):
    modes = inventory.gravity.modes
    units = inventory.unit_map()
    number = lambda f: mp.mpf(f.numerator)/f.denominator
    conversion, charge = number(units['gauge_jet_scale']), number(units['canonical_charge'])
    profiles = {name: modes.profile(order) for name, order in modes.FIELDS.items()}
    # Amplitude is in kernel-normalized units; canonical p0,r = amplitude/conversion.
    profiles['p0'][0, 1] = amplitude/conversion
    result = modes.mode_primitive('2', '.5', charge, '1', profiles, 'euclidean')
    for name in ('a1', 'a2', 'a3'):
        result[name] *= conversion*scale
    return result


def jet(amplitude, scale=1):
    return matrix.jets.covariant_jet(primitive(amplitude, scale), MU)


def density(amplitude, scale, route, order, omitted=False):
    values = jet(amplitude, scale)
    d, h = values['D'], values['H']
    if omitted:
        d, h = d*0, h*0
    evaluate = matrix.matrix_kernel if route == 'matrix' else matrix.projected_kernel
    return values['sqrtg']*evaluate(values['F'], d, h, values['R'], mp.mpf('.7'), order)


def tasks():
    result = []
    for scale in ('1', '.001'):
        for step, order in (('.001', 12), ('.0005', 12), ('.0005', 20)):
            result.append({'scale': scale, 'route': 'matrix', 'step': step, 'order': order, 'omitted': False})
        for order, omitted in ((12, False), (20, False), (20, True)):
            result.append({'scale': scale, 'route': 'projected', 'step': None, 'order': order, 'omitted': omitted})
    return result


def task(spec):
    started = time.monotonic()
    with mp.workdps(60):
        scale = mp.mpf(spec['scale'])
        evaluate = lambda a: density(a, scale, spec['route'], spec['order'], spec['omitted'])
        samples = []
        if spec['route'] == 'matrix':
            h = mp.mpf(spec['step'])
            samples = [evaluate(k*h) for k in (-2, -1, 1, 2)]
            value = (samples[0]+samples[3]-samples[1]-samples[2])/(3*h*h)
        else:
            value = mp.diff(evaluate, mp.mpf(0), 2)
        encode = lambda v: [mp.nstr(v.real, 55), mp.nstr(v.imag, 55)]
        return {'spec': spec, 'value': encode(value), 'samples': [encode(v) for v in samples],
                'seconds': time.monotonic()-started}


def weak_reference():
    with mp.workdps(60):
        base, varied = jet(mp.mpf(0)), jet(mp.mpf(1))
        direction = dict(base)
        for name in ('F', 'D', 'H'):
            direction[name] = varied[name]-base[name]
        return 2*mp.mpf('.7')**3*base['sqrtg']*matrix.jets.weak_invariants(direction)['SI']


def summarize(rows):
    with mp.workdps(60):
        lookup = {(r['spec']['scale'], r['spec']['route'], r['spec']['step'],
                   r['spec']['order'], r['spec']['omitted']): mp.mpc(*r['value']) for r in rows}
        reference = weak_reference()
        results = []
        for scale in ('1', '.001'):
            p = lookup[scale, 'projected', None, 20, False]/mp.mpf(scale)**2
            m = lookup[scale, 'matrix', '.0005', 20, False]/mp.mpf(scale)**2
            denom = max(abs(p), abs(reference), mp.mpf('1e-60'))
            get = lambda route, step, order, omit=False: lookup[scale, route, step, order, omit]/mp.mpf(scale)**2
            errors = {'route_error': abs(m-p)/denom,
                      'step_error': abs(get('matrix', '.001', 12)-get('matrix', '.0005', 12))/denom,
                      'matrix_order_error': abs(m-get('matrix', '.0005', 12))/denom,
                      'projected_order_error': abs(p-get('projected', None, 12))/denom,
                      'weak_difference': abs(p-reference)/max(abs(reference), mp.mpf('1e-60')),
                      'gradient_omission': abs(p-get('projected', None, 20, True))/denom,
                      'imaginary_error': max(abs(m.imag), abs(p.imag))/denom}
            passed = all(errors[k] < mp.mpf('1e-5') for k in
                         ('route_error', 'step_error', 'matrix_order_error', 'projected_order_error'))
            passed = passed and errors['imaginary_error'] < mp.mpf('1e-30')
            passed = passed and errors['gradient_omission'] > mp.mpf('1e-4')
            if scale == '.001':
                passed = passed and errors['weak_difference'] < mp.mpf('1e-4')
            results.append({'scale': scale, 'normalized_hessian': mp.nstr(p, 45),
                            **{key: str(value) for key, value in errors.items()}, 'pass': bool(passed)})
        return {'weak_reference': mp.nstr(reference, 45), 'cases': results,
                'pass': all(r['pass'] for r in results)}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    if shutil.disk_usage(ROOT).free-1024**2 < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    prior = json.loads(inventory.OUTPUT.read_text())
    names = set(prior['hashes']) | {'scripts/allfield_electric_pilot.py',
        'scripts/allfield_matrix_response.py', 'docs/allfield_electric_pilot_contract_20260924.md',
        str(inventory.OUTPUT.relative_to(ROOT))}
    for name, digest in prior['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Inventory dependency changed: {name}')
    previous = json.loads((ROOT/'data/derived/allfield-integrated-action-v1/checks.json').read_text())
    for name, digest in previous['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Kernel dependency changed: {name}')
    names |= set(previous['hashes'])
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(names)}
    todo = tasks()
    started = time.monotonic()
    with get_context('spawn').Pool(min(32, len(todo))) as pool:
        rows = pool.map(task, todo)
    result = {'scope': 'Local real Euclidean spherical electric Hessian; not Lorentzian flux',
              'hashes': hashes, 'rows': rows, 'checks': summarize(rows),
              'workers': min(32, len(todo)), 'seconds': time.monotonic()-started}
    encoded = json.dumps(result, indent=2)+'\n'
    if len(encoded.encode()) > 1024**2:
        raise RuntimeError('Output budget exceeded')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        stream.write(encoded)
    print(json.dumps({k: result[k] for k in ('checks', 'workers', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
