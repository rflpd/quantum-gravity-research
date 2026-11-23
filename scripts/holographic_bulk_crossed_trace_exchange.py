#!/usr/bin/env python3
"""Specified crossed trace representative and its boundary; not full entropy."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import hashlib
import json
import time

import mpmath as mp
import numpy as np

from holographic_json_records import write, show

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-bulk-crossed-trace-exchange-v1'
INPUTS = ('scripts/holographic_bulk_crossed_trace_exchange.py',
          'scripts/holographic_json_records.py',
          'docs/holographic_bulk_crossed_trace_exchange_argument_20261024.md',
          'docs/holographic_bulk_crossed_trace_exchange_protocol_20261024.md',
          'docs/holographic_bulk_crossed_trace_mesh_20261024.md',
          'docs/holographic_bulk_two_stress_review_20261024.md',
          'data/derived/holographic-bulk-source-v1/report.json')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def moments(s):
    def j(x):
        a = mp.sqrt(1+4*x)
        return 4*mp.atanh(1/a)/a
    return [mp.mpf(0)]+[(-1)**(n-1)*mp.diff(j, s, n-1)/mp.factorial(n-1)
                         for n in range(1, 7)]


def closed(delta):
    s = delta*delta
    i = moments(s)
    h = (i[1]+s*i[2]-5*s*s*i[3]+3*s**3*i[4])/(16*mp.pi)
    b = -mp.mpf(3)/16*(i[1]+s*i[2]+s*s*i[3]-19*s**3*i[4]
                         +26*s**4*i[5]-10*s**5*i[6])
    flux = -3/(2*mp.pi)*(6*s*s*i[3]-22*s**3*i[4]
                         +26*s**4*i[5]-10*s**5*i[6])
    return b, h, flux


def parameter_integrals(delta):
    s = delta*delta
    panels = sorted(set([mp.mpf(0), s, 10*s, delta, mp.mpf('.01'),
                         mp.mpf('.1'), mp.mpf('.5')]))
    panels = [v for v in panels if v <= mp.mpf('.5')]
    def values(t):
        w = t*(1-t)
        q = s+w
        return (-mp.mpf(45)/2*w**3*(1/(8*q**4)-w/(5*q**5)+w*w/(12*q**6)),
                3/(2*mp.pi)*w*w*(1/(6*q**3)-w/(8*q**4)),
                -3/(2*mp.pi)*w*w*(6*s*s/q**5-10*s**3/q**6))
    return tuple(2*mp.quad(lambda t: values(t)[k], panels) for k in range(3))


def parameter_case(delta_string, digits):
    mp.mp.dps = digits
    d = mp.mpf(delta_string)
    c, q = closed(d), parameter_integrals(d)
    errors = [float(abs(a/b-1)) for a, b in zip(c, q)]
    identity = c[0]+3*mp.pi*c[1]-mp.pi*c[2]/8
    return dict(delta=delta_string, digits=digits,
                closed=[mp.nstr(x, digits-2) for x in c],
                parameter=[mp.nstr(x, digits-2) for x in q],
                relative_errors=errors,
                finite_identity_relative_error=float(abs(identity)/max(abs(v) for v in c)),
                finite_boundary_conversion=mp.nstr(mp.pi*c[2]/8, digits-2),
                logarithm_subtracted_B=mp.nstr(c[0]+mp.mpf('.75')*mp.log(1/d), digits-2),
                boundary_limit_absolute_error=float(abs(mp.pi*c[2]/8+mp.mpf(1)/16)),
                B_finite_part_absolute_error=float(abs(c[0]+mp.mpf('.75')*mp.log(1/d)-mp.mpf(1)/8)))


def planar_flux(epsilon, order):
    xcuts = [0.]
    for center in (-.5, .5):
        xcuts.extend(center+k*epsilon for k in (-4, -1, 0, 1, 4))
    xp = [-np.pi/2]+sorted(set(np.arctan(xcuts)))+[np.pi/2]
    yp = [0.]+sorted(set(np.arctan([epsilon, 4*epsilon, 1.])))+[np.pi/2]
    base, weights = np.polynomial.legendre.leggauss(order)
    answer = 0.
    for xl, xr in zip(xp[:-1], xp[1:]):
        theta = (xl+xr)/2+(xr-xl)*base/2
        x = np.tan(theta)[:, None]
        wx = (xr-xl)*weights/2/np.cos(theta)**2
        for yl, yr in zip(yp[:-1], yp[1:]):
            eta = (yl+yr)/2+(yr-yl)*base/2
            y = np.tan(eta)[None, :]
            wy = (yr-yl)*weights/2/np.cos(eta)**2
            a, b = epsilon**2+(x+.5)**2+y*y, epsilon**2+(x-.5)**2+y*y
            f2 = epsilon**6/(4*np.pi**2*a**3*b**3)
            integrand = -6*f2*(1/epsilon**2-1/a-1/b)
            answer += 2*float(wx@integrand@wy)
    return dict(epsilon=epsilon, order=order, flux=answer)


def reduced_source(order, angles):
    x, w = np.polynomial.legendre.leggauss(order)
    s = x+1
    measure = w*np.exp(-s-1/s-1/(2-s))
    t = 1+s[:, None]+s[None, :]
    theta = 2*np.pi*np.arange(angles)/angles
    d = 2*(np.cosh(t[..., None])-np.cos(theta))
    k = d**(-3)
    averaged_norm = np.mean(k, axis=-1)
    averaged_log = np.mean(k*(np.log(d)/2+np.log(2)-t[..., None]/2), axis=-1)
    n = float(measure@averaged_norm@measure)
    ell = float(measure@averaged_log@measure)
    return dict(time_order=order, angles=angles, norm=n, log_distance_moment=ell,
                log_inverse_epsilon_coefficient=-1.5*n,
                finite_part_in_declared_plane=-1.5*ell+n/4,
                trace_minus_local_contact_limit=-n/8)


def cayley_source(order, angles):
    x, weights = np.polynomial.legendre.leggauss(order)
    s = x+1
    times = np.repeat(s+.5, angles)
    phi = np.tile(2*np.pi*np.arange(angles)/angles, order)
    weight = np.repeat(weights*np.exp(-s-1/s-1/(2-s))/angles, angles)
    def mapped(sign):
        z = np.exp(sign*times+1j*phi)
        point = -1j*(1+z)/(1-z)
        omega = 2*np.abs(z)/np.abs(1-z)**2
        return point, weight*omega**3
    minus, wm = mapped(-1)
    plus, wp = mapped(1)
    norm, logarithm = 0., 0.
    for start in range(0, len(minus), 128):
        sl = slice(start, start+128)
        distance = np.abs(minus[sl, None]-plus[None, :])
        term = wm[sl, None]*distance**(-6)*wp[None, :]
        norm += float(term.sum())
        logarithm += float((term*np.log(distance)).sum())
    return dict(time_order=order, angles=angles, norm=norm, log_distance_moment=logarithm)


def main():
    if OUT.exists():
        raise FileExistsError('Exclusive output already exists: '+str(OUT))
    OUT.mkdir(parents=True)
    start = time.monotonic()
    inputs = {p: sha(ROOT/p) for p in INPUTS}
    jobs = [(d, 50) for d in ('.2', '.05', '.01', '.001', '.00001')]
    jobs += [(d, 80) for d in ('.01', '.00001')]
    with ProcessPoolExecutor(max_workers=7) as pool:
        futures = [pool.submit(parameter_case, *job) for job in jobs]
        parameters = [future.result() for future in futures]
    write(OUT/'parameter-cases.json', parameters)
    mp.mp.dps = 50
    inverse = mp.mpf(9)/4*mp.quad(lambda r: mp.exp(-2*r)*mp.sinh(r)
                    *(1+mp.sinh(r)**2/3)/mp.cosh(r)**4, [0, 1, 3, 6, mp.inf])
    flux_cases = [planar_flux(e, n) for e in (.2, .05) for n in (64, 96)]
    flux_checks = []
    for e in (.2, .05):
        expected = float(closed(mp.mpf(str(e)))[2])
        rows = [r for r in flux_cases if r['epsilon'] == e]
        flux_checks.append(dict(epsilon=e, expected=expected,
                   direct_relative_error=abs(rows[1]['flux']/expected-1),
                   refinement_relative_error=abs(rows[0]['flux']/rows[1]['flux']-1)))
    write(OUT/'surface-inverse-checks.json', dict(flux_cases=flux_cases, checks=flux_checks,
               scalar_inverse_ratio=mp.nstr(inverse, 48),
               scalar_inverse_relative_error=float(abs(4*inverse-1))))
    source = [reduced_source(*pair) for pair in ((32, 64), (48, 64), (64, 96))]
    coarse, direct = reduced_source(24, 32), cayley_source(24, 32)
    old = json.loads((ROOT/'data/derived/holographic-bulk-source-v1/report.json').read_text())
    old_norm = float(old['compact']['norm_to_32'])
    source_checks = dict(norm_against_frozen=abs(source[-1]['norm']/old_norm-1),
                        norm_refinement=abs(source[-2]['norm']/source[-1]['norm']-1),
                        log_moment_refinement=abs(source[-2]['log_distance_moment']/source[-1]['log_distance_moment']-1),
                        direct_cayley_norm=abs(direct['norm']/coarse['norm']-1),
                        direct_cayley_log=abs(direct['log_distance_moment']/coarse['log_distance_moment']-1))
    write(OUT/'source-projection.json', dict(cases=source, coarse_reduced=coarse,
                 coarse_cayley=direct, frozen_norm=old_norm, checks=source_checks))
    precision = []
    for delta in ('.01', '.00001'):
        low = next(r for r in parameters if r['delta'] == delta and r['digits'] == 50)
        high = next(r for r in parameters if r['delta'] == delta and r['digits'] == 80)
        precision.extend(float(abs(mp.mpf(a)/mp.mpf(b)-1)) for a, b in zip(low['closed'], high['closed']))
    fine = next(r for r in parameters if r['delta'] == '.00001' and r['digits'] == 80)
    gates = dict(
        parameter_vs_closed=max(max(r['relative_errors']) for r in parameters) < 1e-35,
        finite_boundary_identity=max(r['finite_identity_relative_error'] for r in parameters) < 1e-35,
        precision_comparison=max(precision) < 1e-35,
        direct_planar_flux=max(r['direct_relative_error'] for r in flux_checks) < 1e-6,
        planar_flux_refinement=max(r['refinement_relative_error'] for r in flux_checks) < 1e-8,
        scalar_inverse=abs(4*inverse-1) < mp.mpf('1e-40'),
        predicted_finite_limits=max(fine['boundary_limit_absolute_error'],fine['B_finite_part_absolute_error']) < 1e-7,
        source_norm_and_refinement=max(source_checks[k] for k in ('norm_against_frozen','norm_refinement','log_moment_refinement')) < 1e-8,
        direct_cayley_projection=max(source_checks[k] for k in ('direct_cayley_norm','direct_cayley_log')) < 1e-10,
        inputs_unchanged=all(sha(ROOT/p) == h for p, h in inputs.items()))
    report = dict(inputs=inputs, gates=gates, all_pass=all(gates.values()),
        maximum_parameter_relative_error=max(max(r['relative_errors']) for r in parameters),
        maximum_precision_difference=max(precision), finite_limit_check=fine,
        source_projection=source[-1], source_checks=source_checks,
        flux_checks=flux_checks, scalar_inverse_ratio=mp.nstr(inverse, 48),
        workers=7, seconds=time.monotonic()-start,
        artifacts={p.name: sha(p) for p in sorted(OUT.glob('*.json'))},
        scope='Specified scalar trace response and boundary conversion; no full physical metric exchange or entropy',
        physical_full_graviton_identified=False,
        common_source_regulator_removed=False,
        complete_renormalized_composite_defined=False,
        selected_modular_volume_and_surface_complete=False,
        independent_bulk_entropy_complete=False,
        new_physics_established=False)
    write(OUT/'report.json', report)
    show(report)
    return 0 if report['all_pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
