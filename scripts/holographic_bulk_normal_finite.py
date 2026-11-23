#!/usr/bin/env python3
"""Heat versus canonical bulk finite parts for independent normal jets."""

import argparse
import json
import mpmath as mp
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-normal-finite-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_normal_finite_protocol_20261013.md'


def derivative(order, n, beta):
    if order < n:
        return mp.mpf(0)
    return mp.factorial(order)/mp.factorial(order-n)*(-beta)**(order-n)


def coefficient(j, n, beta, wall):
    result = derivative(j+1, n, beta)/mp.mpf(2)**(j+1)
    if j:
        b = sum(mp.binomial(j-1, k)*derivative(k+1, n, beta)
                *(-1)**(j-1-k)*mp.factorial(j-1-k)/wall**(j-k)
                for k in range(j))
        result -= b/mp.mpf(2)**j
    return result


def born(r, n, beta, wall):
    q = 2*r+beta
    integrals = [mp.exp(q*wall)*mp.e1(q*wall)]
    for j in range(1, n+1):
        integrals.append(mp.factorial(j-1)/q**j-wall*integrals[-1])
    return 2*r*r*mp.factorial(n)/q**(n+1)-n*integrals[n-1]+beta*integrals[n]


def boundary_conversion(n, beta, wall):
    a1, a2, a3 = [derivative(j, n, beta) for j in (1, 2, 3)]
    c2 = coefficient(2, n, beta, wall)
    return ((mp.log(2)+mp.euler/2)*c2/(2*mp.pi)-11*a3/(96*mp.pi)
            +3*a2/(16*mp.pi*wall)-a1/(4*mp.pi*wall**2))


def power_finite_part(power, beta, mu):
    if power >= 0:
        return mp.factorial(power)/beta**(power+1)
    k = -power
    harmonic = sum(mp.mpf(1)/j for j in range(1, k))
    return (-beta)**(k-1)/mp.factorial(k-1)*(harmonic-mp.euler-mp.log(beta/mu))


def canonical_finite(n, beta, wall, mu=mp.mpf(1)):
    regular = mp.quad(lambda s: s**n*mp.exp(-beta*s)/(s+wall)**2,
                      [0, wall, 1, mp.inf])
    return (mp.mpf(3)/4*power_finite_part(n-4, beta, mu)
            -power_finite_part(n-3, beta, mu)/(2*wall)
            +power_finite_part(n-2, beta, mu)/(4*wall**2)
            -regular/(4*wall**2))/(2*mp.pi)


def spectral_finite(n, beta, wall, radius=2000, order=12, mu=mp.mpf(1)):
    radius = mp.mpf(radius)
    c0, c1, c2 = [coefficient(j, n, beta, wall) for j in range(3)]
    integrand = lambda r: r*born(r, n, beta, wall)-c0*r-c1-c2*r/(r*r+1)
    edges = sorted(set([mp.mpf(0), mp.mpf(1), beta, 1/wall, mp.mpf(100), radius]))
    value = mp.quad(integrand, edges)
    tail = sum(coefficient(j, n, beta, wall)*radius**(2-j)/(j-2)
               for j in range(3, order+1))
    tail += c2*mp.log(1+1/radius**2)/2
    return (value+tail)/(2*mp.pi)-mp.euler*c2/(4*mp.pi)+c2*mp.log(mu)/(2*mp.pi)


def heat_finite(ell, n, beta, wall, mu=mp.mpf(1)):
    c0, c1, c2 = [coefficient(j, n, beta, wall) for j in range(3)]
    edges = sorted(set([mp.mpf(0), ell*beta, ell/wall, mp.mpf('.1'),
                        mp.mpf(1), mp.mpf(5), mp.mpf(12)]))
    value = mp.quad(lambda u: u*mp.exp(-u*u)*born(u/ell, n, beta, wall), edges)
    return (value/(2*mp.pi*ell*ell)-c0/(4*mp.pi*ell*ell)
            -c1/(4*mp.sqrt(mp.pi)*ell)-c2*mp.log(1/(mu*ell))/(2*mp.pi))


def make_report():
    rows = []
    with mp.workdps(50):
        cases = [(n, '3', '.04') for n in (1, 2, 3, 4)]+[(1, '1', '.08')]
        for n, beta_text, wall_text in cases:
            beta, wall = mp.mpf(beta_text), mp.mpf(wall_text)
            spectral = spectral_finite(n, beta, wall)
            coarse = spectral_finite(n, beta, wall, radius=1000, order=10)
            canonical = canonical_finite(n, beta, wall)
            contact = boundary_conversion(n, beta, wall)
            normalization = max(mp.mpf(1), abs(spectral))
            heat = []
            for ell_text in ('.001', '.0003', '.0001', '.00003'):
                ell = mp.mpf(ell_text)
                value = heat_finite(ell, n, beta, wall)
                heat.append(dict(ell=float(ell), value=float(value),
                    error=float(abs(value-spectral)/normalization)))
            shift = canonical_finite(n, beta, wall, mu=mp.mpf(2))-canonical
            expected_shift = coefficient(2, n, beta, wall)*mp.log(2)/(2*mp.pi)
            rows.append(dict(n=n, beta=float(beta), wall=float(wall),
                jets=[float(derivative(j, n, beta)) for j in (1, 2, 3)],
                coefficients=[float(coefficient(j, n, beta, wall)) for j in range(3)],
                spectral=float(spectral), canonical=float(canonical), contact=float(contact),
                observed_difference=float(spectral-canonical),
                conversion_error=float(abs(spectral-canonical-contact)/normalization),
                tail_error=float(abs(coarse-spectral)/normalization), heat=heat,
                scale_shift=float(shift), scale_error=float(abs(shift-expected_shift))))
            print(f'Completed normal finite profile n={n}, beta={beta_text}, wall={wall_text}', flush=True)
    gates = dict(spectral_tail=max(r['tail_error'] for r in rows) < 1e-7,
        boundary_conversion=max(r['conversion_error'] for r in rows) < 1e-8,
        heat_limit=all(r['heat'][-1]['error'] < 1e-3
            and all(b['error'] < a['error'] for a, b in zip(r['heat'][:-1], r['heat'][1:]))
            for r in rows),
        zero_jet_bulk=abs(rows[3]['observed_difference']) < 1e-8
            and rows[3]['contact'] == 0. and abs(rows[3]['canonical']) > 1e-5,
        common_scale=max(r['scale_error'] for r in rows) < 1e-30)
    paths = [PROTOCOL, 'scripts/holographic_bulk_normal_finite.py',
        'tests/test_holographic_bulk_normal_finite.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-normal-jet-v1/report.json']
    return dict(rows=rows, gates=gates, all_gates_pass=all(gates.values()),
        precision=50, provenance={p: sha(ROOT/p) for p in paths},
        scope='Linear uniform-warp finite scheme conversion and canonical bulk pairing; not full coupled stationarity or nonuniform boundary completion.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full finite normal-jet replay matches')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()
