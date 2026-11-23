#!/usr/bin/env python3
"""Bulk quadratic relative entropy, Barnes controls and an unfitted R^8 test."""

import argparse
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
import platform

import mpmath as mp
import numpy as np
import scipy
from scipy.special import loggamma, gammaln
import sympy as sp

import holographic_relative_sources as source
import holographic_quantum_static as static
import holographic_quench_control as quench

ROOT = source.ROOT
PROTOCOL = ROOT/'docs/holographic_relative_protocol_20260930.md'
OUT = source.DERIVED/'report.json'
GRIDS = ((96, 192, 12., 20.), (160, 320, 12., 20.), (192, 384, 16., 26.))


def coefficient(delta):
    if not np.isfinite(delta) or delta <= 1:
        raise ValueError('Require standard-quantized Delta>1')
    return float(mp.gamma(1.5)*mp.gamma(2*delta+1)/mp.gamma(2*delta+1.5))


def thermal_kernel(value):
    value = np.asarray(value, dtype=float)
    return np.divide(np.pi*value, np.sinh(np.pi*value),
                     out=np.ones_like(value), where=value != 0)


def divided_factor(value):
    value = np.asarray(value, dtype=float)
    return np.divide(value, -np.expm1(-value), out=np.ones_like(value), where=value != 0)


def spectral_density(delta, frequency, momentum):
    coefficient(delta)
    a = delta/2+1j*(frequency+momentum)/2
    b = delta/2+1j*(frequency-momentum)/2
    return np.exp(2*(loggamma(a).real+loggamma(b).real-gammaln(delta)))


def momentum_closed(delta, frequency):
    return 4*np.pi*np.exp(2*loggamma(delta+1j*np.asarray(frequency)).real-gammaln(2*delta))


@lru_cache(maxsize=32)
def spectral_grid(delta, grid):
    nf, nk, wf, kf = grid
    u, weights = np.polynomial.legendre.leggauss(nf)
    v, vk = np.polynomial.legendre.leggauss(nk)
    w, ww, k, kw = wf*(u+1)/2, wf*weights/2, kf*v, kf*vk
    integrated = spectral_density(delta, w[:, None], k[None, :]) @ kw
    return w, ww, integrated


def bulk_quadratic(delta, angle, grid=GRIDS[0], channel='both'):
    coefficient(delta)
    if not np.isfinite(angle) or angle < 0 or angle >= .5:
        raise ValueError('Require 0<=half-angle<.5')
    if channel not in ('both', 'sum', 'difference'):
        raise ValueError('Unknown contraction channel')
    w, weights, integrated = spectral_grid(delta, grid)
    plus, minus = w[:, None]+w[None, :], w[:, None]-w[None, :]
    kernel = np.zeros_like(plus)
    if channel in ('both', 'difference'):
        kernel += thermal_kernel(minus)*np.cosh(angle*plus)**2
    if channel in ('both', 'sum'):
        kernel += thermal_kernel(plus)*np.cosh(angle*minus)**2
    weighted = weights*integrated
    integral = float(np.sum(weighted[:, None]*weighted[None, :]*kernel))
    scaled = 2**(4*delta)/(32*np.pi**4)*integral
    return dict(scaled=scaled, relative_entropy=np.sin(angle)**(4*delta)*scaled)


def barnes_control(delta):
    with mp.workdps(40):
        d = mp.mpf(str(delta))
        kernel = lambda y: mp.pi*y/mp.sinh(mp.pi*y) if y else mp.mpf(1)
        integral = 2*mp.quad(lambda y: abs(mp.gamma(2*d+1j*y))**2*kernel(y),
                            [0, 1, 3, 8, mp.inf])
        value = 2**(4*d)/(2*mp.pi*mp.gamma(4*d))*integral
        exact = mp.gamma(mp.mpf('1.5'))*mp.gamma(2*d+1)/mp.gamma(2*d+mp.mpf('1.5'))
        barnes = 2**(4*d)*mp.gamma(2*d+1)**2/mp.gamma(4*d+2)
        return dict(delta=delta, integral=mp.nstr(value, 32),
                    integral_relative_error=float(abs(value/exact-1)),
                    analytic_relative_error=float(abs(barnes/exact-1)))


def oscillator_control(angle, occupancy):
    omega, f, amplitude = np.array([.7, 1.1]), np.array([.3, .2]), .2
    q = np.exp(-2*np.pi*omega)
    u = (1-q)*amplitude*np.exp(angle*omega)*f
    v = (1-q)/q*amplitude*np.exp(-angle*omega)*f
    lowering = np.diag(np.sqrt(np.arange(1, occupancy)), 1)
    operators = [np.kron(lowering, np.eye(occupancy)), np.kron(np.eye(occupancy), lowering)]
    energy = (omega[0]*np.arange(occupancy)[:, None]+omega[1]*np.arange(occupancy)[None, :]).ravel()
    probability = np.exp(-2*np.pi*energy)
    probability /= probability.sum()
    x = sum(u[i]*op.T+v[i]*op for i, op in enumerate(operators))
    rho1 = (x*probability[None, :]) @ x.T
    perturbation = rho1-np.diag(probability*rho1.trace())
    log_ratio = np.log(probability)[None, :]-np.log(probability)[:, None]
    matrix_value = .5*np.sum(perturbation**2/probability[None, :]*divided_factor(log_ratio))
    wi, wj = omega[:, None], omega[None, :]
    qi, qj = q[:, None], q[None, :]
    measure = f[:, None]**2*f[None, :]**2*(1-qi)*(1-qj)
    predicted = 2*amplitude**4*np.sum(measure*(
        np.cosh(angle*(wi+wj))**2/qj*divided_factor(2*np.pi*(wi-wj))
        +np.cosh(angle*(wi-wj))**2*divided_factor(2*np.pi*(wi+wj))))
    return dict(angle=angle, occupancy=occupancy, direct=float(matrix_value),
                thermal_contractions=float(predicted), relative_error=float(abs(matrix_value/predicted-1)),
                trace_error=float(abs(perturbation.trace())))


def boundary_coefficients():
    n = static.N
    s3, s4 = static.replica_polynomial(3), static.replica_polynomial(4)
    c0 = sp.diff(n**(-5)*s3, n).subs(n, 1)
    c_s2 = sp.diff(n**(-7)*(-s3+sp.Rational(3, 2)*s4), n).subs(n, 1)/c0
    # s=2 atan(r): s^6=(2r)^6(1-2r^2+...), s^2=4r^2+...
    c_r2 = sp.simplify(-2+4*c_s2)
    return dict(s3=str(s3), s4=str(s4), leading=str(c0),
                s_relative_coefficient=str(c_s2), radius_relative_coefficient=str(c_r2))


def pair_sum(n, angle):
    s = mp.mpf(str(angle))
    small = mp.sin(s/n)**2
    return mp.mpf(n)/2*mp.fsum(
        small**3/mp.sin(mp.pi*j/n)**6
        +(small/(mp.sin(mp.pi*j/n)**2-small))**3 for j in range(1, n))


def replica_controls():
    rows, scaling = [], []
    with mp.workdps(50):
        for n in (2, 3, 4, 5):
            series = []
            s3 = mp.mpf(str(static.replica_polynomial(3).subs(static.N, n)))
            s4 = mp.mpf(str(static.replica_polynomial(4).subs(static.N, n)))
            for angle in ('.08', '.04', '.02'):
                s = mp.mpf(angle)
                lead = s**6*s3/mp.mpf(n)**5
                correction = s**8*(-s3+mp.mpf('1.5')*s4)/mp.mpf(n)**7
                value = pair_sum(n, angle)
                error0 = (value-lead)/lead
                error1 = (value-lead-correction)/lead
                row = dict(n=n, angle=angle, relative_remainder=float(error1),
                           improvement=float(abs(error0/error1)), resolved=bool(abs(error1)>mp.mpf('1e-20')))
                series.append(row)
                rows.append(row)
            scaling.extend(abs(a['relative_remainder']/b['relative_remainder'])
                           for a, b in zip(series, series[1:]))
    return rows, scaling


def pairings(labels):
    if not labels:
        yield []
        return
    first = labels[0]
    for i in range(1, len(labels)):
        for rest in pairings(labels[1:i]+labels[i+1:]):
            yield [(first, labels[i])]+rest


def cycle_counts():
    result = []
    for n in (2, 3, 4):
        counts = Counter()
        triples_connected = True
        for pairs in pairings(list(range(2*n))):
            external = [(a//2, b//2) for a, b in pairs if a//2 != b//2]
            counts[len(external)] += 1
            if len(external) == 3:
                degrees = Counter(v for edge in external for v in edge)
                triples_connected &= len(degrees) == 3 and all(v == 2 for v in degrees.values())
        result.append(dict(n=n, counts={str(k): v for k, v in sorted(counts.items())},
                           minimum_external=min(k for k in counts if k),
                           three_edge_terms_are_three_cycles=bool(triples_connected)))
    return result


def calculate():
    receipt = source.source()
    quench_receipts = quench.source.sources()
    coefficients, momentum, barnes = [], [], []
    for delta in (1.25, 1.5, 2.):
        values = [bulk_quadratic(delta, 0., grid)['scaled'] for grid in GRIDS]
        target = coefficient(delta)
        coefficients.append(dict(delta=delta, target=target, values=values,
            relative_error=max(abs(v/target-1) for v in values),
            refinement=max(abs(v/values[0]-1) for v in values[1:]),
            omitted_sum_relative_error=abs(bulk_quadratic(delta, 0., channel='difference')['scaled']/target-1),
            half_normalization_relative_error=abs(.5*values[0]/target-1)))
        _, nk, _, kf = GRIDS[1]
        u, weights = np.polynomial.legendre.leggauss(nk)
        for w in (0., .7, 2.):
            numerical = float(np.dot(kf*weights, spectral_density(delta, w, kf*u)))
            target_k = float(momentum_closed(delta, w))
            momentum.append(dict(delta=delta, frequency=w, numerical=numerical,
                                 relative_error=abs(numerical/target_k-1)))
        barnes.append(barnes_control(delta))

    oscillators = [oscillator_control(s, occ) for s in (.1, .3) for occ in (8, 12)]
    algebra = boundary_coefficients()
    replicas, replica_scaling = replica_controls()
    cycles = cycle_counts()
    centered = []
    for radius in (.08, .04, .02):
        s = 2*np.arctan(radius)
        values = [bulk_quadratic(1.5, s, grid)['relative_entropy'] for grid in GRIDS]
        leading = (1024/35)*radius**6
        corrected = leading*(1-2*radius*radius/3)
        error0 = (values[1]-leading)/leading
        error1 = (values[1]-corrected)/leading
        obs = quench.observables(1.5, 0., 0., radius, order=128)
        centered.append(dict(radius=radius, half_angle=float(s), values=values, leading=leading,
            corrected=corrected, leading_relative_remainder=error0, corrected_relative_remainder=error1,
            improvement=abs(error0/error1), resolved=bool(abs(error1)>1e-12),
            refinement=max(abs(v/values[1]-1) for v in values),
            area=obs['area'], bulk_modular=obs['bulk'], boundary_modular=obs['boundary'],
            truncated_bulk_entropy=obs['bulk']-values[1], truncated_boundary_entropy=obs['boundary']-values[1],
            inherited_modular_identity_relative_error=abs(obs['area']+obs['bulk']-obs['boundary'])/obs['boundary']))
    centered_scaling = [abs(a['corrected_relative_remainder']/b['corrected_relative_remainder'])
                        for a, b in zip(centered, centered[1:])]
    checks = {
        'leading_bulk_integral': all(r['relative_error']<1e-8 for r in coefficients),
        'frequency_momentum_refinements': all(r['refinement']<1e-8 for r in coefficients+centered),
        'momentum_barnes_identity': all(r['relative_error']<1e-8 for r in momentum),
        'one_dimensional_barnes_integral': all(r['integral_relative_error']<1e-25 and r['analytic_relative_error']<1e-25 for r in barnes),
        'oscillator_divided_differences': all(r['relative_error']<1e-8 and r['trace_error']<1e-12 for r in oscillators),
        'oscillator_cutoff_refinement': all(abs(a['direct']/b['direct']-1)<1e-8 for a, b in zip(oscillators[::2], oscillators[1::2])),
        'replica_symbolic_coefficient': (algebra['leading']=='16/35' and algebra['s_relative_coefficient']=='1/3'
                                         and algebra['radius_relative_coefficient']=='-2/3'),
        'integer_replica_prediction': all(r['resolved'] and r['improvement']>5 for r in replicas),
        'integer_replica_remainder_order': all(12<r<20 for r in replica_scaling),
        'replica_sector_counting': all(r['minimum_external']==2 and r['three_edge_terms_are_three_cycles'] for r in cycles)
                                 and cycles[1]['counts'].get('3')==8,
        'centered_bulk_prediction': all(r['resolved'] and r['improvement']>5 for r in centered),
        'centered_bulk_remainder_order': all(12<r<20 for r in centered_scaling),
        'positive_quadratic_entropy': all(min(r['values'])>0 for r in centered),
        'wrong_contractions_rejected': all(min(r['omitted_sum_relative_error'], r['half_normalization_relative_error'])>1e-8 for r in coefficients),
        'same_order_geometric_combination': all(r['inherited_modular_identity_relative_error']<1e-9 for r in centered),
    }
    dependencies = [Path(__file__), Path(source.__file__), Path(quench.__file__), Path(static.__file__),
                    Path(quench.source.__file__), PROTOCOL, quench.OUT, static.OUT]
    return dict(status='KNOWN_LEADING_NONLINEAR_ENTROPY_AND_CENTERED_R8_CHALLENGE',
        hashes={str(p.relative_to(ROOT)): source.sha(p) for p in dependencies},
        source=receipt, quench_sources=quench_receipts,
        environment=dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                         mpmath=mp.__version__, sympy=sp.__version__),
        coefficients=coefficients, momentum_controls=momentum, barnes_controls=barnes,
        oscillator_controls=oscillators, boundary_algebra=algebra, replicas=replicas,
        replica_scaling=replica_scaling, cycle_counts=cycles, centered=centered, centered_scaling=centered_scaling,
        checks={k: bool(v) for k, v in checks.items()}, all_checks_pass=bool(all(checks.values())),
        full_entropy_computed=False, off_center_extension_computed=False, novelty_established=False,
        new_physics=False, rigorous_all_error_bound=False,
        limitations=['D2 is the quadratic reduced-density term, not full nonlinear D.',
                     'R^8 precedes three-cycle R^9; measured R^10 remainder belongs to D2 only.',
                     'Combining geometry and Kbulk-D2 reuses the old modular identity, not a new full FLM test.',
                     'Exact mode coefficients and replica framework are published; novelty unqualified.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen nonlinear report already exists')
    report = calculate()
    serialized = json.dumps(report, indent=2, allow_nan=False)+'\n'
    if args.verify:
        if serialized != OUT.read_text():
            raise AssertionError('Exact nonlinear report replay differs')
        print('Exact nonlinear report replay passed')
    else:
        with OUT.open('x') as stream:
            stream.write(serialized)
    print(json.dumps(dict(checks=report['checks'], all_checks_pass=report['all_checks_pass']), indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Nonlinear gate failed; report retained')
