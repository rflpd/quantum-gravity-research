#!/usr/bin/env python3
"""Prospective free-scalar spectral pilot; preserves all reports and input snapshots."""
import os
for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
             'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS'):
    os.environ[name] = '1'
import argparse
import hashlib
import json
import math
from pathlib import Path
import time
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.special import k0, log_ndtr
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_heat_preparation import GAP, cap_filter
from holographic_bulk_metric import source_grid
from holographic_bulk_regulated_coincidence_refined import RefinedPreparation

ROOT = Path(__file__).resolve().parents[1]
POINTS = ((.1, 0.), (.4, .2), (1., -.3))
RULES = ((12, 96, 64), (18, 160, 96))
ELL = .16
EPS = .04
R = .4


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path, data):
    with path.open('x') as f:
        json.dump(data, f, indent=2)
        f.write('\n')


def wc(nu, normalization):
    """Exact elementary transform of the declared piecewise quintic profile."""
    lam = 1/EPS - 1j*np.asarray(nu)
    q = lam*R/2
    exponential = np.exp(-q)
    moments = [-np.expm1(-q)/q]
    for n in range(1, 6):
        moments.append((n*moments[-1]-exponential)/q)
    result = (1-exponential)/lam + exponential*(R/2)*(
        moments[0]-10*moments[3]+15*moments[4]-6*moments[5])
    return np.sqrt(2/np.pi)*result.real/(EPS*normalization)


def cap_laplace(energy, by, order):
    """Same original cap as cap_leg, with log CDF to avoid overflow at large E."""
    energy = np.asarray(energy)[:, None]
    by = np.asarray(by)[None, :]
    full = np.exp(energy*by + .5*ELL**2*energy**2 +
                  log_ndtr((-GAP-by-energy*ELL**2)/ELL))
    nodes, weights = leggauss(order)
    y = -GAP + (nodes+1)*GAP/4
    weights = weights*GAP/4
    gaussian = np.exp(-(y[:, None]-by)**2/(2*ELL**2))/(np.sqrt(2*np.pi)*ELL)
    return full + (np.exp(energy*y[None, :])*(weights*cap_filter(y)))@gaussian


def energy_grid(order):
    nodes, weights = leggauss(order)
    left = np.arange(0., 256., 2.)
    return (left[:, None]+nodes[None, :]+1).ravel(), np.tile(weights, len(left))


def spectral_jet(z, x, rule, normalization):
    ne, nt, nc = rule
    energy, we = energy_grid(ne)
    theta, wt = leggauss(nt)
    theta, wt = theta*np.pi/2, wt*np.pi/2
    bx, by, _ = source_grid(8, 16)
    cap = cap_laplace(energy, by, nc)
    result = np.zeros((4, len(bx)), dtype=complex)
    for start in range(0, len(energy), 16):
        sl = slice(start, start+16)
        e = energy[sl, None]
        nu, k = e*np.cos(theta), e*np.sin(theta)
        base = nu*wc(nu, normalization)*np.exp(-.5*ELL**2*k*k)*we[sl, None]*wt/(2*np.pi)
        phases = np.exp(1j*k[:, :, None]*(x-bx))*cap[sl, None, :]
        sine, cosine = np.sin(nu*z), np.cos(nu*z)
        for j, multiplier in enumerate((sine, nu*cosine, 1j*k*sine, -1j*e*sine)):
            result[j] += np.einsum('et,etb->b', base*multiplier, phases, optimize=True)
    result[1] += result[0]/(2*z)
    return math.sqrt(z)*result


def direct_covariance(radius, order):
    profile = CollarWeight(EPS, R, order)
    z, weights = profile.z, profile.measure
    density = weights*profile.base(z)[1]
    a = radius**2+(z[:, None]-z[None, :])**2
    b = a+4*z[:, None]*z[None, :]
    # Stable Dirichlet image difference, including the factor 1/2.
    kernel = 2*z[:, None]*z[None, :]/(np.sqrt(a*b)*(np.sqrt(a)+np.sqrt(b)))
    return float(density@kernel@density)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='data/derived/holographic-bulk-scalar-spectral-v1')
    args = parser.parse_args()
    out = ROOT / args.output
    out.mkdir(exist_ok=False)
    start = time.monotonic()
    names = ['scripts/holographic_bulk_scalar_spectral.py',
             'docs/holographic_bulk_scalar_spectral_argument_20261024.md',
             'docs/holographic_bulk_scalar_spectral_protocol_20261024.md',
             'scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_continuum_collar.py',
             'scripts/holographic_bulk_continuum_preparation.py',
             'scripts/holographic_bulk_regulated_quantum_ward.py',
             'scripts/holographic_bulk_regulated_coincidence.py',
             'scripts/holographic_bulk_regulated_coincidence_refined.py',
             'docs/holographic_bulk_regulated_gaussian_ledger_review_20261024.md']
    inputs = {p: sha(ROOT/p) for p in names}
    (out/'script.py').write_bytes(Path(__file__).read_bytes())
    profile = CollarWeight(EPS, R, 96)
    frequencies = np.array([0., 1., 5., 20., 80., 160.])
    analytic = wc(frequencies, profile.normalization)
    direct = np.sqrt(2/np.pi)*(np.cos(frequencies[:, None]*profile.z) @
                                (profile.measure*profile.base(profile.z)[0]))
    cosine = dict(frequencies=frequencies.tolist(), analytic=analytic.tolist(),
                  direct=direct.tolist(), max_absolute_error=float(np.max(abs(analytic-direct))))
    covariance = []
    for radius in (.1, .3, 1.):
        value, error = quad(lambda nu: nu*nu*float(wc(nu, profile.normalization))**2*k0(nu*radius),
                            0., np.inf, epsabs=1e-10, epsrel=1e-10, limit=300)
        low, high = direct_covariance(radius, 48), direct_covariance(radius, 72)
        covariance.append(dict(radius=radius, spectral=value, adaptive_error_estimate=error,
                               radial48=low, radial72=high,
                               relative_difference=abs(value-high)/abs(high),
                               radial_refinement=abs(low-high)/abs(high)))
    record(out/'covariance.json', dict(cosine=cosine, covariance=covariance))
    print(json.dumps({'stage': 'covariance', 'max_relative_error': max(r['relative_difference'] for r in covariance)}), flush=True)
    reference = RefinedPreparation(source=8, order=16, radial_order=36, transition=64)
    rows = []
    arrays = []
    for index, (z, x) in enumerate(POINTS):
        field, grad = reference.legs(z, x, 0.)
        ref = np.stack((field[:128], grad[0, :128], grad[1, :128], 1j*grad[2, :128]))
        low, high = [spectral_jet(z, x, rule, profile.normalization) for rule in RULES]
        scale = float(np.max(abs(ref)))
        forbidden = max(float(np.max(abs(high[:3].imag))), float(np.max(abs(high[3].real))))/scale
        row = dict(index=index, point=[z,x], scale=scale,
                   refinement=float(np.max(abs(low-high))/scale),
                   reference_difference=float(np.max(abs(high-ref))/scale),
                   reference_difference_by_jet=(np.max(abs(high-ref), axis=1)/scale).tolist(),
                   reality_error=forbidden, number_of_ket_centers=high.shape[1],
                   finite=bool(np.all(np.isfinite(high)) and np.all(np.isfinite(low)) and np.all(np.isfinite(ref))))
        with (out/f'jets-{index:02}.npz').open('xb') as f:
            np.savez(f, point=[z,x], low=low, high=high, reference=ref,
                     bx=reference.bx[:128], by=reference.by[:128], weights=reference.weights[:128])
        record(out/f'case-{index:02}.json', row)
        rows.append(row)
        print(json.dumps({'stage': 'leg', **row}), flush=True)
    gates = dict(cosine_transform=cosine['max_absolute_error']<1e-10,
                 covariance_agreement=max(r['relative_difference'] for r in covariance)<1e-7,
                 covariance_radial_refinement=max(r['radial_refinement'] for r in covariance)<1e-7,
                 covariance_positive=all(r['spectral']>0 and r['radial72']>0 for r in covariance),
                 leg_reference=max(r['reference_difference'] for r in rows)<5e-5,
                 leg_rule_refinement=max(r['refinement'] for r in rows)<1e-6,
                 finite=all(r['finite'] for r in rows),
                 reality=max(r['reality_error'] for r in rows)<1e-10,
                 all_ket_centers=all(r['number_of_ket_centers']==128 for r in rows),
                 inputs_unchanged=all(sha(ROOT/p)==v for p,v in inputs.items()))
    artifacts = {p.name: sha(p) for p in out.iterdir() if p.is_file()}
    report = dict(inputs=inputs, artifacts=artifacts, cosine=cosine, covariance=covariance,
                  rows=rows, rules=RULES, gates=gates, all_pass=all(gates.values()),
                  seconds=time.monotonic()-start, workers=1, threads_per_worker=1,
                  normalization=profile.normalization,
                  scope='Free scalar spectral and sampled initial-jet comparison at fixed preparation regulators.',
                  gravitational_covariance_identified=False, regulator_removed=False,
                  global_numerical_error_certified=False, entropy_complete=False)
    record(out/'report.json', report)
    print(json.dumps({'all_pass':report['all_pass'], 'gates':gates, 'seconds':report['seconds']}), flush=True)
    raise SystemExit(0 if report['all_pass'] else 1)


if __name__ == '__main__':
    main()
