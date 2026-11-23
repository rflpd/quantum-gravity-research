"""Projected scalar P response with separately controlled u and t integrals."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
import numpy as np
from scripts import allfield_first_gradient as first
from scripts import allfield_second_derivative as second
from scripts.allfield_propertime import ROOT, PANELS

OUTPUT = ROOT/'data/derived/allfield-nested-v1/responses.json'
jets = first.jets


def prepare(field, gradient, variation):
    frequencies, basis = jets.field_blocks(field)
    definitions = ('abc,mnd,ian,jbm,kcd->ijk', 'abc,mnd,ian,jbd,kcm->ijk',
                   'abc,mnd,icd,jam,kbn->ijk')
    terms = []
    for labels in definitions:
        derivative = (jets.einsum(labels, gradient, variation, basis, basis, basis)
                      +jets.einsum(labels, variation, gradient, basis, basis, basis))
        terms.append([(i, derivative[i]) for i in np.ndindex(derivative.shape) if derivative[i] != 0])
    return frequencies, terms


def weighted_response(prepared, t, order):
    frequencies, terms = prepared
    points = {mp.mpf(0), mp.mpf(1)}
    for frequency in frequencies:
        if frequency:
            for point in (1/(t*frequency), 10/(t*frequency)):
                if 0 < point < 1:
                    points.update((point, 1-point))
    def integrand(u):
        b, db, gf = jets.green_vectors(frequencies, t, u)
        evaluate = jets.magnetic.evaluate
        return [evaluate(terms[0], db, db, b)+evaluate(terms[1], db, b, db)
                +mp.mpf('1.5')*evaluate(terms[2], b, gf, gf)]
    # Cancel the exact t^3 factor before multiplying the proper-time weight.
    return (-mp.exp(-t)*jets.determinant(frequencies, t)/6
            *jets.magnetic.panels_integral(integrand, sorted(points), order)[0])


def task(arguments):
    scale, t_order, u_order, tail = arguments
    start = time.monotonic()
    with mp.workdps(50):
        field = second.fixture(mp.mpf(scale))[0]
        gradient, variation = first.fixture()
        prepared = prepare(field, gradient, variation)
        points = list(map(mp.mpf, ('60', '90') if tail else PANELS))
        rows = []
        for lo, hi in zip(points[:-1], points[1:]):
            value = jets.magnetic.panels_integral(lambda t: [weighted_response(prepared, t, u_order)],
                                                 [lo, hi], t_order)[0]
            rows.append({'lo': str(lo), 'hi': str(hi), 'value': [mp.nstr(value.real, 48), mp.nstr(value.imag, 48)]})
    return {'scale': scale, 't_order': t_order, 'u_order': u_order, 'tail': tail,
            'panels': rows, 'seconds': time.monotonic()-start}


def summarize(rows):
    checks = []
    with mp.workdps(50):
        for scale in ('1e-6', '1'):
            values = {(r['t_order'], r['u_order'], r['tail']): sum(mp.mpc(*p['value']) for p in r['panels'])
                      for r in rows if r['scale'] == scale}
            fine = values[24, 24, False]
            denom = max(abs(fine), mp.mpf('1e-40'))
            errors = {'t_error': abs(fine-values[16, 24, False])/denom,
                      'u_error': abs(fine-values[24, 16, False])/denom,
                      'tail_fraction': abs(values[24, 24, True])/denom,
                      'imaginary_fraction': abs(fine.imag)/denom}
            passed = all(errors[key] < mp.mpf(limit) for key, limit in
                         (('t_error', '1e-7'), ('u_error', '1e-7'), ('tail_fraction', '1e-18'), ('imaginary_fraction', '1e-35')))
            checks.append({'scale': scale, 'integral': mp.nstr(fine.real, 40),
                           **{key: str(value) for key, value in errors.items()}, 'pass': passed})
            if scale == '1e-6':
                d, v = first.fixture()
                error = abs(fine/(-first.contract(d, v)/90)-1)
                checks.append({'check': 'weak_P_integral', 'relative_error': str(error),
                               'pass': bool(error < mp.mpf('1e-8'))})
    return checks


def main():
    if OUTPUT.exists():
        raise FileExistsError(f'Refusing overwrite: {OUTPUT}')
    if shutil.disk_usage(ROOT).free < 100*1024**3:
        raise RuntimeError('100 GiB reserve violated')
    paths = ['scripts/allfield_nested.py', 'scripts/allfield_propertime.py',
             'scripts/allfield_first_gradient.py', 'scripts/allfield_second_derivative.py',
             'scripts/nled_jet_response.py', 'scripts/nled_curvature_action.py',
             'docs/allfield_nested_contract_20260924.md']
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in paths}
    arguments = [(scale, t, u, tail) for scale in ('1e-6', '1')
                 for t, u, tail in ((16, 24, False), (24, 16, False), (24, 24, False), (24, 24, True))]
    start = time.monotonic()
    with get_context('spawn').Pool(8) as pool:
        rows = pool.map(task, arguments)
    checks = summarize(rows)
    payload = {'scope': 'Selected Euclidean P contraction; no full tensor/current or physical flux',
               'hashes': hashes, 'rows': rows, 'checks': checks, 'workers': 8, 'dps': 50,
               'all_pass': all(row['pass'] for row in checks), 'seconds': time.monotonic()-start}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        json.dump(payload, stream, indent=2)
        stream.write('\n')
    print(json.dumps({key: payload[key] for key in ('checks', 'all_pass', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
