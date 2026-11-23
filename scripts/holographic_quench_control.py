#!/usr/bin/env python3
"""Independent scalar, metric and boundary modular-energy calculations."""

import argparse
from functools import lru_cache
import itertools
import json
from pathlib import Path
import platform

import mpmath as mp
import numpy as np
import sympy as sp

import holographic_quench_sources as source


ROOT = source.ROOT
PROTOCOL = ROOT / 'docs/holographic_quench_protocol_20260930.md'
OUT = source.DERIVED / 'report.json'
POINTS = ((0., .2, .3), (.3, .4, .5), (.5, -.7, .2),
          (1., .3, .7), (1.5, -.4, .4), (2., 1.1, .3))


def validate(delta, t, center, radius, alpha):
    if not all(np.isfinite(v) for v in (delta, t, center, radius, alpha)):
        raise ValueError('Finite parameters required')
    if delta <= 1 or alpha <= 0 or radius <= 0 or radius >= alpha/2:
        raise ValueError('Require Delta>1 and 0<R<alpha/2')


@lru_cache(maxsize=8)
def gauss(order):
    if not isinstance(order, int) or order < 8:
        raise ValueError('Require at least eight quadrature nodes')
    return np.polynomial.legendre.leggauss(order)


def boundary_density(x, t, delta, alpha=1.):
    return delta*alpha**2/np.pi * (((x-t)**2+alpha**2)**-2 + ((x+t)**2+alpha**2)**-2)


def scalar_density(x, z, t, delta, alpha=1., simplified=False):
    denominator = x*x+z*z+(alpha+1j*t)**2
    abs_f_squared = (2*alpha*z)**(2*delta)/(2*np.pi*abs(denominator)**(2*delta))
    if simplified:
        return abs_f_squared*(2*delta*(delta-1)/z**2 + 8*delta**2*t*t/abs(denominator)**2)
    dt = -2j*delta*(alpha+1j*t)/denominator
    dx = -2*delta*x/denominator
    dz = delta*(1/z-2*z/denominator)
    return abs_f_squared*(abs(dt)**2+abs(dx)**2+abs(dz)**2+delta*(delta-2)/z**2)


def boundary_modular(delta, t, center, radius, alpha=1., order=64):
    validate(delta, t, center, radius, alpha)
    u, w = gauss(order)
    x = center+radius*u
    return float(np.pi*radius**2*np.dot(w, (1-u*u)*boundary_density(x, t, delta, alpha)))


def geometric_area(delta, t, center, radius, alpha=1., order=64):
    validate(delta, t, center, radius, alpha)
    u, w = gauss(order)
    theta = np.pi*u/2
    cosine, sine = np.cos(theta), np.sin(theta)
    x, z = center+radius*sine, radius*cosine
    dx, dz = radius*cosine, -radius*sine
    a = alpha*alpha+x*x+z*z-t*t
    a_prime = 2*(x*dx+z*dz)
    b = 2*alpha*t
    f = a*a+b*b
    r_squared = f/(4*alpha*alpha*z*z)-1
    if np.min(r_squared) <= 0:
        raise ValueError('Global-origin coordinate singularity outside this protocol')
    r_squared_prime = (2*a*a_prime-2*f*dz/z)/(4*alpha*alpha*z*z)
    tau_prime = -b*a_prime/f
    h_rr = -np.expm1((1-delta)*np.log1p(r_squared))/(1+r_squared)**2
    integrand = delta*cosine*(tau_prime**2+h_rr*r_squared_prime**2/(4*r_squared))
    return float(np.pi/2*np.dot(w, integrand))


def bulk_modular(delta, t, center, radius, alpha=1., order=64):
    validate(delta, t, center, radius, alpha)
    u, w = gauss(order)
    rho, wr = radius*(u+1)/2, radius*w/2
    phi, wp = np.pi*(u+1)/2, np.pi*w/2
    sine, cosine = np.sin(phi)[None, :], np.cos(phi)[None, :]
    x, z = center+rho[:, None]*cosine, rho[:, None]*sine
    stress = scalar_density(x, z, t, delta, alpha)
    integrand = np.pi/radius*(radius*radius-rho[:, None]**2)*stress/sine
    return float(np.sum(wr[:, None]*wp[None, :]*integrand))


def boundary_closed(delta, t, center, radius, alpha=1.):
    validate(delta, t, center, radius, alpha)
    with mp.workdps(50):
        d, t, c, r, a = map(mp.mpf, map(str, (delta, t, center, radius, alpha)))
        eta = [2*a*r/(r*r-(c+s*t)**2-a*a) for s in (-1, 1)]
        return float(d*(2-sum(mp.atan(v)/v for v in eta)))


def centered_closed(delta, t, radius, alpha=1.):
    validate(delta, t, 0., radius, alpha)
    with mp.workdps(50):
        d, t, r, a = map(mp.mpf, map(str, (delta, t, radius, alpha)))
        distance = mp.sqrt(r*r+(a*a+t*t-r*r)**2/(4*a*a))
        q = r/distance
        universal = 2*d*(1-mp.asin(q)*mp.sqrt(1/q**2-1))
        bulk = mp.gamma(mp.mpf('1.5'))*mp.gamma(d+1)/mp.gamma(d+mp.mpf('1.5'))
        bulk *= q**(2*d)*mp.hyp2f1(1, d, d+mp.mpf('1.5'), q*q)
        return dict(area=float(universal-bulk), bulk=float(bulk))


def small_interval_prediction(delta, t, center, radius, alpha=1.):
    validate(delta, t, center, radius, alpha)
    a0 = alpha*alpha+center*center-t*t
    p = a0*a0+4*alpha*alpha*t*t
    prefactor = float(mp.gamma(1.5)*mp.gamma(delta+1)/mp.gamma(delta+1.5))
    leading = prefactor*(2*alpha*radius)**(2*delta)/p**delta
    c2 = delta/(2*delta+3)*((-(4*delta-2)*a0-4*center**2+8*t*t)/p
                          +8*(delta+1)*center**2*a0*a0/p**2)
    return dict(leading=leading, c2=c2, corrected=leading*(1+c2*radius**2))


@lru_cache(maxsize=1)
def coefficient_algebra():
    d, x, t, a, q = sp.symbols('d x t a q', positive=True)
    p = (a*a+x*x+q-t*t)**2+4*a*a*t*t
    # Drop the constant common normalization before taking the moment ratios.
    density = 2*d*(d-1)*p**(-d)+8*d*d*t*t*q*p**(-d-1)
    b0 = density.subs(q, 0)
    derived = (sp.diff(density, x, 2).subs(q, 0)/2
               +(2*d-2)*sp.diff(density, q).subs(q, 0))/((2*d+3)*b0)
    a0, p0 = a*a+x*x-t*t, p.subs(q, 0)
    predicted = d/(2*d+3)*((-(4*d-2)*a0-4*x*x+8*t*t)/p0+8*(d+1)*x*x*a0*a0/p0**2)
    return str(sp.simplify(derived-predicted))


def wave_controls():
    rows = []
    with mp.workdps(50):
        d, alpha = mp.mpf('1.5'), mp.mpf(1)
        def wave(t, x, z):
            return (2*alpha*z/(x*x+z*z+(alpha+1j*t)**2))**d/mp.sqrt(2*mp.pi)
        for point in POINTS:
            t, x, z = map(mp.mpf, map(str, point))
            value = wave(t, x, z)
            tt = mp.diff(lambda v: wave(v, x, z), t, 2)
            xx = mp.diff(lambda v: wave(t, v, z), x, 2)
            zz = mp.diff(lambda v: wave(t, x, v), z, 2)
            zd = mp.diff(lambda v: wave(t, x, v), z)
            residual = z*z*(-tt+xx+zz)-z*zd-d*(d-2)*value
            direct = scalar_density(float(x), float(z), float(t), float(d))
            alternate = scalar_density(float(x), float(z), float(t), float(d), simplified=True)
            rows.append(dict(point=point, wave_relative_residual=float(abs(residual/value)),
                             stress_relative_difference=abs(direct/alternate-1)))
    return rows


def state_controls():
    rows = []
    with mp.workdps(50):
        for delta, time in itertools.product(('1.5', '2'), ('0', '.5', '1.5')):
            d, t, a = mp.mpf(delta), mp.mpf(time), mp.mpf(1)
            kg_norm = 2*d*mp.quad(lambda r: r*(1+r*r)**(-d-1), [0, 1, mp.inf])
            density = lambda x: d*a*a/mp.pi*(((x-t)**2+a*a)**-2+((x+t)**2+a*a)**-2)
            energy = mp.quad(density, [-mp.inf, -4, -2, 0, 2, 4, mp.inf])
            boundary_norm = (2*a)**(2*d)*(2*a)**(-2*d)
            rows.append(dict(delta=delta, time=time, kg_norm_error=float(abs(kg_norm-1)),
                boundary_norm_error=float(abs(boundary_norm-1)), energy=float(energy),
                energy_error=float(abs(energy-d/a))))
    return rows


def observables(delta, t, center, radius, alpha=1., order=64):
    return dict(boundary=boundary_modular(delta, t, center, radius, alpha, order),
                area=geometric_area(delta, t, center, radius, alpha, order),
                bulk=bulk_modular(delta, t, center, radius, alpha, order))


def relative_change(left, right):
    return max(abs(left[k]-right[k])/max(abs(right[k]), 1e-14) for k in left)


def calculate():
    receipts = source.sources()
    rows = []
    for d, t, c, r in itertools.product((1.5, 2.), (0., .5, 1.5), (0., .7), (.1, .2)):
        base = observables(d, t, c, r)
        fine = observables(d, t, c, r, order=128)
        scale = observables(d, 2*t, 2*c, 2*r, alpha=2.)
        reflect = observables(d, -t, -c, r)
        centered = centered_closed(d, t, r) if c == 0 else None
        defect = base['boundary']-base['area']-base['bulk']
        rows.append(dict(delta=d, t=t, center=c, radius=r, base=base, refined=fine,
            identity_relative_error=abs(defect)/abs(base['boundary']),
            refinement_relative_change=relative_change(base, fine),
            scale_relative_change=relative_change(base, scale),
            symmetry_relative_change=relative_change(base, reflect),
            boundary_closed_relative_error=abs(base['boundary']/boundary_closed(d, t, c, r)-1),
            centered_closed=centered,
            centered_relative_error=max(abs(base[k]/centered[k]-1) for k in centered) if centered else None,
            omitted_bulk_relative_error=abs(base['boundary']-base['area'])/abs(base['boundary']),
            half_bulk_relative_error=abs(base['boundary']-base['area']-base['bulk']/2)/abs(base['boundary'])))

    predictions, scaling = [], []
    for t, c in ((0., 0.), (.5, .7), (1.5, .7)):
        series = []
        for r in (.1, .05, .025):
            prediction = small_interval_prediction(1.5, t, c, r)
            actual = bulk_modular(1.5, t, c, r, order=128)
            leading_error = actual/prediction['leading']-1
            corrected_error = actual/prediction['leading']-1-prediction['c2']*r*r
            row = dict(t=t, center=c, radius=r, **prediction, actual=actual,
                leading_relative_remainder=leading_error, corrected_relative_remainder=corrected_error,
                improvement=abs(leading_error/corrected_error), resolved=abs(corrected_error)>1e-12)
            series.append(row)
            predictions.append(row)
        scaling.extend(dict(t=t, center=c, radius_coarse=a['radius'], radius_fine=b['radius'],
            ratio=abs(a['corrected_relative_remainder']/b['corrected_relative_remainder']),
            resolved=a['resolved'] and b['resolved']) for a, b in zip(series, series[1:]))

    waves, states, algebra = wave_controls(), state_controls(), coefficient_algebra()
    checks = {
        'state_normalization_and_energy': all(max(r['kg_norm_error'], r['boundary_norm_error'], r['energy_error'])<1e-10 for r in states),
        'wave_equation': all(r['wave_relative_residual']<1e-30 for r in waves),
        'independent_stress_expression': all(r['stress_relative_difference']<1e-12 for r in waves),
        'modular_identity': all(r['identity_relative_error']<1e-9 for r in rows),
        'quadrature_refinement': all(r['refinement_relative_change']<1e-8 for r in rows),
        'boundary_primitive': all(r['boundary_closed_relative_error']<1e-10 for r in rows),
        'centered_hypergeometric_controls': all(r['centered_relative_error']<1e-9 for r in rows if r['centered_closed']),
        'dimensional_rescaling': all(r['scale_relative_change']<1e-9 for r in rows),
        'time_space_reflection': all(r['symmetry_relative_change']<1e-9 for r in rows),
        'finite_size_coefficient_algebra': algebra == '0',
        'finite_size_prediction_improves': all(r['resolved'] and r['improvement']>5 for r in predictions),
        'finite_size_remainder_order': all(r['resolved'] and 12<r['ratio']<20 for r in scaling),
        'omitting_bulk_rejected': all(r['omitted_bulk_relative_error']>1e-9 for r in rows),
        'half_normalized_particle_rejected': all(r['half_bulk_relative_error']>1e-9 for r in rows),
    }
    return dict(status='KNOWN_TIME_DEPENDENT_FIRST_LAW_AND_UNFITTED_FINITE_SIZE_CHECK',
        script_sha256=source.sha(Path(__file__)), source_script_sha256=source.sha(Path(source.__file__)),
        protocol_sha256=source.sha(PROTOCOL), sources=receipts,
        static_report_sha256=source.sha(ROOT/'data/derived/holographic-quantum-static-v1/report.json'),
        environment=dict(python=platform.python_version(), numpy=np.__version__, mpmath=mp.__version__, sympy=sp.__version__),
        rows=rows, wave_controls=waves, state_controls=states, coefficient_algebra_residual=algebra,
        finite_size_predictions=predictions, finite_size_scaling=scaling,
        checks={k: bool(v) for k, v in checks.items()}, all_checks_pass=bool(all(checks.values())),
        full_nonlinear_entropy_computed=False, full_quantum_gravity=False, novelty_established=False,
        new_physics=False, rigorous_all_error_bound=False,
        limitations=['Bulk modular energy is only the linear reduced-density entropy contribution.',
            'One-particle state is non-Gaussian; no covariance-only entropy approximation was used.',
            'Known model and identity, not empirical evidence or independent proof of holography.',
            'Finite-size c2 concerns the linear term, not the nonlinear relative entropy R^8 target.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen quench report already exists')
    report = calculate()
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Exact quench report replay differs')
        print('Exact quench report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps(dict(checks=report['checks'], all_checks_pass=report['all_checks_pass']), indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Quench gate failed; report retained')
