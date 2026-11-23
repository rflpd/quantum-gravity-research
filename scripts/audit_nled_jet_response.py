#!/usr/bin/env python3
"""Independent contraction and derivative controls for the local-jet pilot."""

import argparse
from itertools import product
import json
import multiprocessing as processes
import os
from pathlib import Path
import time

import mpmath as mp
import numpy as np

import nled_jet_response as jets


def direct_contractions():
    p = jets.combine(jets.rn_primitive('3/2', '1/2', '7'), jets.perturbations('3/2', '1/2'),
                     list(map(jets.N, ('.02', '.03', '.01'))))
    j = jets.covariant_jet(p, '1000')
    frequencies, terms = jets.coefficients(j)
    _, basis = jets.field_blocks(j['F'])
    t, u = jets.N('7/10'), jets.N('31/100')
    def matrices(position):
        return [sum((basis[k]*v for k, v in enumerate(vector)), jets.zeros(2))
                for vector in jets.green_vectors(frequencies, t, position)]
    b, db, gf, ddb, dgf = matrices(None)
    F, D, H, R, ric = (j[key] for key in ('F', 'D', 'H', 'R', 'Ricci'))
    direct = {k: mp.mpc(0) for k in ('second_derivative', 'ricci', 'field_riemann', 'riemann')}
    for a, bindex in product(range(4), repeat=2):
        direct['ricci'] += t/3*ric[a, bindex]*b[a, bindex]
    for m, n, a, bindex in product(range(4), repeat=4):
        direct['second_derivative'] += 1j*t*t/8*(H[m, n, a, bindex]*b[a, bindex]*(db[m, n]-2*gf[m, n])
            +(H[m, n, bindex, a]+H[m, n, a, bindex])*db[m, bindex]*b[n, a])
        direct['riemann'] += t/12*R[m, a, bindex, n]*(db[m, a]*db[bindex, n]+db[m, bindex]*db[a, n]
            +ddb[m, n]*b[a, bindex]+db[a, bindex]*gf[m, n]+db[n, bindex]*gf[m, a]-b[a, bindex]*dgf[m, n])
        for ell in range(4):
            direct['field_riemann'] -= 1j*t*t/24*F[ell, n]*R[ell, a, bindex, m]*(db[n, m]*b[a, bindex]
                +db[a, m]*b[n, bindex]+db[bindex, m]*b[n, a]+4*gf[m, n]*b[a, bindex])
    _, projected = jets.renormalized_kernel(j, (frequencies, terms), t, 24)
    errors = {key: abs(value-projected[key]) for key, value in direct.items()}
    b, db, gf = matrices(u)
    direct_d = mp.mpc(0)
    nonzero = [(index, D[index]) for index in np.ndindex(D.shape) if D[index]]
    for (a, bindex, c), v1 in nonzero:
        for (m, n, d), v2 in nonzero:
            direct_d += v1*v2*(db[a, n]*db[bindex, m]*b[c, d]+db[a, n]*b[bindex, d]*db[c, m]
                              +mp.mpf('1.5')*b[c, d]*gf[a, m]*gf[bindex, n])
    b, db, gf = jets.green_vectors(frequencies, t, u)
    projected_d = (jets.magnetic.evaluate(terms['d1'], db, db, b)+jets.magnetic.evaluate(terms['d2'], db, b, db)
                   +mp.mpf('1.5')*jets.magnetic.evaluate(terms['d3'], b, gf, gf))
    errors['gradient_integrand'] = abs(direct_d-projected_d)
    return {'errors': errors, 'checks_pass': bool(max(errors.values()) < mp.mpf('1e-30'))}


def derivative_control(task):
    row, c = task
    started = time.monotonic()
    mp.mp.dps = c['digits']
    s = row['spec']
    base = jets.rn_primitive(c['radius'], c['eta'], s['chi_h'])
    modes = jets.perturbations(c['radius'], c['eta'])
    def value(x, y=0):
        amplitudes = [mp.mpf(0)]*3
        amplitudes[s['i']] += x
        if s['i'] != s['j']:
            amplitudes[s['j']] += y
        j = jets.covariant_jet(jets.combine(base, modes, amplitudes), c['m_rplus'])
        return jets.renormalized_kernel(j, jets.coefficients(j), jets.N(s['t']), 40)[0].real
    if s['i'] == s['j']:
        actual = mp.diff(value, 0, 2, method='step')
    else:
        actual = mp.diff(value, (0, 0), (1, 1), method='step')
    target = mp.mpf(row['reference'])
    scale = max(abs(target), mp.mpf(row['scale_floor']))
    error = abs(actual-target)/scale
    return jets.serialize({'spec': s, 'mpmath_derivative': actual, 'pilot_reference': target,
                           'normalized_difference': error, 'checks_pass': bool(error < jets.N(c['hessian_tolerance'])),
                           'elapsed_seconds': time.monotonic()-started})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('ledger', type=Path)
    args = parser.parse_args()
    config = jets.load_config()
    data = json.loads(args.ledger.read_text())
    selected = [row for row in data['result']['entries']
                if (row['spec']['chi_h'], row['spec']['t'], row['spec']['i'], row['spec']['j'])
                in (('1/100', '7/10', 0, 0), ('100', '7/10', 1, 2))]
    if len(selected) != 2:
        raise ValueError('Missing independent derivative controls')
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[key] = '1'
    with processes.get_context('spawn').Pool(2) as pool:
        rows = pool.map(derivative_control, [(row, config['calculation']) for row in selected])
    mp.mp.dps = config['calculation']['digits']
    contractions = direct_contractions()
    report = jets.serialize({'ledger': str(args.ledger), 'ledger_sha256': jets.digest(args.ledger.read_bytes()),
                             'script_sha256': jets.digest(Path(__file__).read_bytes()),
                             'derivatives': rows, 'direct_tensor_contractions': contractions,
                             'checks_pass': bool(all(row['checks_pass'] for row in rows) and contractions['checks_pass'])})
    print(json.dumps(report, indent=2, allow_nan=False))
    if not report['checks_pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
