#!/usr/bin/env python3
"""Complete causal boundary flux for fixed external Laplace-Fourier probes."""

from functools import lru_cache
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.special import kv, kvp

import holographic_bulk_global as global_join

LEGS = global_join.join.LEGS
PI = global_join.PI_LONG
OUT = global_join.join.ROOT/'data/derived/holographic-bulk-boundary-v1/report.json'


@lru_cache(maxsize=2)
def angular_symbolic(euclidean=False):
    z, e, p, k, q, dq, t, y = sp.symbols('Z e p k q dq t y')
    b = sp.symbols('b0:5')
    powers = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2),
              (3, 0), (2, 1), (1, 2), (0, 3)]
    moments = sp.symbols('m0:10')
    sign = -1 if euclidean else 1
    dx = sp.Matrix([1/e-z, sign*t/e, -y/e])
    dy = sp.Matrix([1-z/e, -sign*t/e, y/e])
    mixed = sp.Matrix([[-1/e**2-1+z/e, sign*t/e, -y/e],
                       [-sign*t/e**2, sign/e, 0], [y/e**2, 0, -1/e]])
    gx = [1, -sign, 1]
    expressions = []
    for vector in (sp.Matrix([dq, 0, 0]), sp.Matrix([0, (sp.I if euclidean else 1)*p*q, sp.I*k*q])):
        qv, mv = dy.dot(vector), mixed*vector
        for i, j in LEGS:
            g, pp = (gx[i] if i == j else 0), dx[i]*dx[j]
            structures = (g*vector[0]/e**2, pp*dy[0]*qv,
                          mixed[i, 0]*mv[j]+mixed[j, 0]*mv[i],
                          g*dy[0]*qv+pp*vector[0]/e**2,
                          dx[j]*(mixed[i, 0]*qv+dy[0]*mv[i])+dx[i]*(mixed[j, 0]*qv+dy[0]*mv[j]))
            polynomial = sp.Poly(sum(c*v for c, v in zip(b, structures)), t, y)
            if polynomial.total_degree() > 3:
                raise AssertionError('Angular polynomial exceeds moment basis')
            expressions.append(sum(polynomial.coeff_monomial(t**a*y**c)*m for (a, c), m in zip(powers, moments)))
    return sp.lambdify((z, e, p, k, q, dq, *b, *moments), expressions, 'mpmath', cse=True)


def euclidean_moments(radius, p, k):
    lam = mp.sqrt(p*p+k*k)
    v = lam*radius
    a = -2*mp.pi*radius*mp.besselj(1, v)/lam
    b = 2*mp.pi*radius**2*mp.besselj(2, v)/lam**2
    c = -2*mp.pi*radius**3*mp.besselj(3, v)/lam**3
    return [2*mp.pi*mp.besselj(0, v), -1j*a*p, -1j*a*k,
            -a-b*p*p, -b*p*k, -a-b*k*k, 1j*(3*b*p+c*p**3),
            1j*(b*k+c*p*p*k), 1j*(b*p+c*p*k*k), 1j*(3*b*k+c*k**3)]


def closed_mp(x):
    d, s = x*(x-1), mp.sqrt(x)*mp.sqrt(x-1)
    r = mp.log(mp.sqrt(x)+mp.sqrt(x-1))
    return 3*(2*x-3)/(32*mp.pi*x*x*s)-3*(4*d+3)/(64*mp.pi*d*d)+9*(2*x-1)*r/(64*mp.pi*s**5)


def euclidean_flux(cutoff, p=1., k=0., order=32, dps=40):
    with mp.workdps(dps):
        e, pp, kk = map(lambda v: mp.mpf(str(v)), (cutoff, p, k))
        q, dq, _ = profile_mp(e, pp, kk)
        nodes, weights = global_join.join.composite_nodes(order, (0., 1., 2., 4., 8., 16., 32., 64.))
        v, w = global_join.join.surface.quadrature(order, (0., 1.))
        nodes = np.concatenate((nodes, 64+v/(1-v)))
        weights = np.concatenate((weights, w/(1-v)**2))
        value = mp.matrix([0]*12)
        for radius, weight in zip(nodes, weights):
            radius, weight = mp.mpf(float(radius)), mp.mpf(float(weight))
            z = (1+e*e+radius*radius)/(2*e)
            x = (1+z)/2
            coefficients = global_join.raw_coefficients(z, *[mp.diff(closed_mp, x, n) for n in range(3)])
            angular = angular_symbolic(True)(z, e, pp, kk, q, dq, *coefficients,
                                             *euclidean_moments(radius, pp, kk))
            value += weight*e*radius*mp.matrix(angular)
        wick = [1, 1j, 1, -1, 1j, 1]
        continued = [-wick[i]*(value[i]+value[i+6]) for i in range(6)]
        pair = lambda a: [[float(mp.re(v)), float(mp.im(v))] for v in a]
        return dict(cutoff=cutoff, p=p, k=k, order=order, dps=dps,
                    euclidean=pair(value), components=pair(continued))


def angular_moments(radius, p, k):
    lam = mp.sqrt(p*p+k*k)
    v = lam*radius
    k0, k1 = mp.besselk(0, v), mp.besselk(1, v)
    k2, k3 = k0+2*k1/v, k1+4*(k0+2*k1/v)/v
    a, b, c = -2*radius*k1/lam, 2*radius**2*k2/lam**2, -2*radius**3*k3/lam**3
    return [2*k0, -a*p, -1j*a*k, a+b*p*p, 1j*b*p*k, -a-b*k*k,
            -3*b*p-c*p**3, -1j*(b*k+c*p*p*k), b*p+c*p*k*k, 1j*(3*b*k+c*k**3)]


def profile_mp(z, p, k):
    lam = mp.sqrt(p*p+k*k)
    v = lam*z
    k0, k1 = mp.besselk(0, v), mp.besselk(1, v)
    k2 = k0+2*k1/v
    factor = -mp.pi*lam*lam/4
    q = factor*z*k2
    dq = factor*(-k2-v*k1)
    ddq = dq/z+(lam*lam+3/z**2)*q
    return q, dq, ddq


def angular_exact(z, e, p, k, sector):
    radius = mp.sqrt(1+e*e-2*e*z)
    q, dq, _ = profile_mp(e, p, k)
    coefficients = list(global_join.smooth_polynomials(z, sector))
    if sector == 'direct':
        coefficients = [v*mp.mpf(np.pi)/mp.pi for v in coefficients]
    return mp.matrix([-e*e*v for v in angular_symbolic()(z, e, p, k, q, dq, *coefficients,
                                                       *angular_moments(radius, p, k))])


def exact_spectral(values, moments):
    degree = len(values)-1
    result = mp.matrix([0]*len(values[0]))
    for n, moment in enumerate(moments):
        coefficient = mp.matrix([0]*len(values[0]))
        for j, value in enumerate(values):
            coefficient += (mp.mpf('.5') if j in (0, degree) else 1)*mp.cos(mp.pi*n*j/degree)*value
        coefficient *= mp.mpf(2)/degree*(mp.mpf('.5') if n in (0, degree) else 1)
        result += moment*coefficient
    return result


def precise_flux(cutoff, p=1., k=0., degree=24, tail_order=96, dps=40):
    if not np.all(np.isfinite([cutoff, p, k])) or not 0 < cutoff < 1 or p <= 0 or degree < 2 or dps < 20:
        raise ValueError('Require finite 0 < cutoff < 1, p > 0, degree >= 2 and dps >= 20')
    with mp.workdps(dps):
        e, pp, kk = map(lambda v: mp.mpf(str(v)), (cutoff, p, k))
        nodes = [mp.cos(mp.pi*j/degree) for j in range(degree+1)]
        direct_values = [angular_exact(z, e, pp, kk, 'direct') for z in nodes]
        reflected_values = [angular_exact(-1-(z+1)/2, e, pp, kk, 'reflected')/(2+(z+1)/2)**mp.mpf('4.5') for z in nodes]
        rational = lambda q: mp.mpf(q.numerator)/q.denominator
        direct = exact_spectral(direct_values, [rational(q)*mp.pi for q in global_join.jacobi_moments_over_pi(degree)])
        near = exact_spectral(reflected_values, [rational(q) for q in global_join.halfline_moments(degree)])
        tail = mp.matrix([0]*12)
        r0 = mp.sqrt(1+e*e+4*e)
        for node, weight in zip(*global_join.join.surface.quadrature(tail_order, (0., 1.))):
            v, weight = mp.mpf(float(node)), mp.mpf(float(weight))
            radius = r0+v/(1-v)
            z = (1+e*e-radius*radius)/(2*e)
            tail += weight*radius/(e*(1-v)**2)/(z*z-1)**mp.mpf('4.5')*angular_exact(z, e, pp, kk, 'reflected')
        values = direct+near+tail
        total = mp.matrix([values[i]+values[i+6] for i in range(6)])
        q, dq, ddq = profile_mp(mp.mpf(1), pp, kk)
        target = mp.matrix([ddq+dq-q, -pp*(dq+q), 1j*kk*(dq+q),
                            pp*pp*q+dq+q, -1j*pp*kk*q, -kk*kk*q-dq-q])
        pair = lambda a: [[float(mp.re(v)), float(mp.im(v))] for v in a]
        return dict(cutoff=cutoff, p=p, k=k, degree=degree, tail_order=tail_order, dps=dps,
                    radial=pair(values[:6]), mixed=pair(values[6:]), components=pair(total), target=pair(target),
                    direct=pair(direct), reflected_near=pair(near), tail=pair(tail),
                    relative_error=float(mp.norm(total-target)/mp.norm(target)),
                    trace_relative_error=float(abs(total[0]-total[3]+total[5])/mp.norm(total)))


def profile_jet(z, p=1., k=0.):
    if z <= 0 or p <= 0 or not np.all(np.isfinite([z, p, k])):
        raise ValueError('Require z,p > 0 and finite profile parameters')
    lam = np.sqrt(p*p+k*k)
    v = lam*z
    scale = np.pi*lam*lam/4
    return -scale*np.array([z*kv(2, v), kv(2, v)+z*lam*kvp(2, v),
                            2*lam*kvp(2, v)+z*lam*lam*kvp(2, v, 2)])


def target_hessian(z=1., p=1., k=0.):
    q, dq, ddq = profile_jet(z, p, k)
    return np.array([ddq+dq/z-q/z**2, -p*(dq+q/z), 1j*k*(dq+q/z),
                     p*p*q+dq/z+q/z**2, -1j*p*k*q, -k*k*q-dq/z-q/z**2])


def poincare_geometry(invariant, time, spatial, cutoff, anchor=1.):
    z = np.asarray(invariant)
    t, x, z = np.broadcast_arrays(time, spatial, z)
    a, e = anchor, cutoff
    zero = np.zeros_like(z)
    one = np.ones_like(z)/(a*e)
    p = np.stack((1/e-z/a, t/(a*e), -x/(a*e)), axis=-1)
    q = np.stack((1/a-z/e, -t/(a*e), x/(a*e)), axis=-1)
    mixed = np.stack((np.stack((-one*(a/e+e/a)+z/(a*e), t/(a*a*e), -x/(a*a*e)), axis=-1),
                      np.stack((-t/(a*e*e), one, zero), axis=-1),
                      np.stack((x/(a*e*e), zero, -one), axis=-1)), axis=-2)
    gx, gy = np.array([1, -1, 1])/a**2, np.array([1, -1, 1])/e**2
    return z, p, q, mixed, gx, gy


def angular_flux(invariant, cutoff, p, k, angular, limit, sector, wrong_time_sign=False):
    dtype = np.longdouble
    z, e, p, k = map(dtype, (invariant, cutoff, p, k))
    theta, weights = (np.asarray(v, dtype=dtype) for v in global_join.join.surface.quadrature(angular, (-limit, limit)))
    radius = np.sqrt(1+e*e-2*e*z)
    time, spatial = radius*np.cosh(theta), radius*np.sinh(theta)
    _, dx, dy, mixed, gx, gy = poincare_geometry(z, time, spatial, e)
    q, dq, _ = map(dtype, profile_jet(float(e), float(p), float(k)))
    vectors = [np.array([dq, 0, 0], dtype=np.clongdouble),
               np.array([0, (-1 if wrong_time_sign else 1)*p*q, 1j*k*q], dtype=np.clongdouble)]
    phase = np.exp(-p*time+1j*k*spatial)
    coefficients = np.asarray(global_join.smooth_polynomials(z, sector), dtype=dtype)
    if sector == 'direct':
        coefficients *= dtype(np.pi)/PI
    result = []
    for vector in vectors:
        qv = dy @ vector
        mv = mixed @ vector
        values = []
        for i, j in LEGS:
            g = gx[i] if i == j else 0
            pp = dx[:, i]*dx[:, j]
            structures = (g*gy[0]*vector[0], pp*dy[:, 0]*qv,
                          mixed[:, i, 0]*mv[:, j]+mixed[:, j, 0]*mv[:, i],
                          g*dy[:, 0]*qv+pp*gy[0]*vector[0],
                          dx[:, j]*(mixed[:, i, 0]*qv+dy[:, 0]*mv[:, i])
                          +dx[:, i]*(mixed[:, j, 0]*qv+dy[:, 0]*mv[:, j]))
            density = sum(c*v for c, v in zip(coefficients, structures))
            values.append(-e*e*np.sum(weights*phase*density))
        result.append(values)
    return np.array(result, dtype=np.clongdouble).reshape(12)


def boundary_flux(cutoff, p=1., k=0., degree=36, angular=144, limit=6., wrong_time_sign=False,
                  split_reflected=False, tail_order=96):
    if not 0 < cutoff < 1 or p <= 0 or degree < 2:
        raise ValueError('Require 0 < cutoff < 1, p > 0 and degree >= 2')
    nodes = np.cos(PI*np.arange(degree+1, dtype=np.longdouble)/degree)
    direct_values = [angular_flux(z, cutoff, p, k, angular, limit, 'direct', wrong_time_sign) for z in nodes]
    reflected_values = []
    for node in nodes:
        v = (node+1)/2
        if split_reflected:
            z = -1-v
            value = angular_flux(z, cutoff, p, k, angular, limit, 'reflected', wrong_time_sign)/(2+v)**np.longdouble('4.5')
        elif v == 1:
            value = np.zeros(12, dtype=np.clongdouble)
        else:
            z = -1/(1-v)
            value = (1-v)**7/(2-v)**np.longdouble('4.5')*angular_flux(z, cutoff, p, k, angular, limit, 'reflected', wrong_time_sign)
        reflected_values.append(value)
    direct = np.array([global_join.rational_long(q)*PI for q in global_join.jacobi_moments_over_pi(degree)]) @ global_join.cosine_coefficients(np.array(direct_values))
    reflected = np.array([global_join.rational_long(q) for q in global_join.halfline_moments(degree)]) @ global_join.cosine_coefficients(np.array(reflected_values))
    tail = np.zeros(12, dtype=np.clongdouble)
    if split_reflected:
        points, weights = global_join.join.surface.quadrature(tail_order, (0., 1.))
        for v, weight in zip(points, weights):
            v = np.longdouble(v)
            z = -2-v/(1-v)
            tail += weight/(1-v)**2/(z*z-1)**np.longdouble('4.5')*angular_flux(z, cutoff, p, k, angular, limit, 'reflected', wrong_time_sign)
        reflected += tail
    radial, mixed = (direct+reflected).reshape(2, 6)
    total = radial+mixed
    target = target_hessian(1., p, k)
    pair = lambda a: [[float(v.real), float(v.imag)] for v in a]
    return dict(cutoff=cutoff, p=p, k=k, degree=degree, angular=angular, limit=limit,
                split_reflected=split_reflected, tail_order=tail_order, tail=pair(tail),
                radial=pair(radial), mixed=pair(mixed), components=pair(total), target=pair(target),
                direct=pair(direct), reflected=pair(reflected),
                relative_error=float(np.linalg.norm(total-target)/np.linalg.norm(target)),
                trace_relative_error=float(abs(total[0]-total[3]+total[5])/max(np.linalg.norm(total), 1e-30)))


def unpack(values):
    a = np.asarray(values)
    return a[:, 0]+1j*a[:, 1]


def refinement(a, b):
    aa, bb = unpack(a['components']), unpack(b['components'])
    return float(np.linalg.norm(aa-bb)/max(np.linalg.norm(bb), 1e-12))


def local_controls():
    profiles, angles, geometries, tensors = [], [], [], []
    with mp.workdps(50):
        for e, p, k in [(.25, 1., 0.), (.0625, 1., .4), (1., .7, .9)]:
            ee, pp, kk = map(mp.mpf, (e, p, k))
            lam = mp.sqrt(pp*pp+kk*kk)
            f = lambda z: -mp.pi*z*lam*lam*mp.besselk(2, lam*z)/4
            expected = np.array([float(mp.diff(f, ee, n)) for n in range(3)])
            actual = profile_jet(e, p, k)
            profiles.append(dict(z=e, p=p, k=k, relative_error=float(np.linalg.norm(actual-expected)/np.linalg.norm(expected)),
                                 scalar_error=float(abs(actual[2]-actual[1]/e-(p*p+k*k+3/e**2)*actual[0])/np.linalg.norm(actual))))
        for z, sector in [(-.3, 'direct'), (-1.5, 'reflected'), (-5., 'reflected')]:
            value = np.array([complex(v) for v in angular_exact(mp.mpf(z), mp.mpf('.25'), mp.mpf(1), mp.mpf('.4'), sector)])
            quadrature = angular_flux(z, .25, 1., .4, 216, 6., sector)
            angles.append(dict(z=z, sector=sector, relative_error=float(np.linalg.norm(value-quadrature)/np.linalg.norm(value))))
        for time in (.4, .9, 1.4):
            coords = list(map(mp.mpf, [1., 0., 0., .2, time, .3]))
            eta = mp.mpf('.04')

            def invariant(*c):
                a, t0, y0, e, t, y = c
                return (a*a+e*e+(y0-y)**2-(t0-t-1j*eta)**2)/(2*a*e)

            z = invariant(*coords)
            derivative = global_join.ward.causal.derivative
            dx = mp.matrix([derivative(invariant, coords, i) for i in range(3)])
            dy = mp.matrix([derivative(invariant, coords, i+3) for i in range(3)])
            mixed = mp.matrix([[derivative(invariant, coords, i, j+3) for j in range(3)] for i in range(3)])
            reference = [np.array(dx, complex).reshape(3), np.array(dy, complex).reshape(3), np.array(mixed.tolist(), complex)]
            geometry = poincare_geometry(complex(z), time+.04j, .3, .2)
            geometries.append(dict(time=time, relative_errors=[float(np.linalg.norm(a-b)/np.linalg.norm(b)) for a, b in zip(geometry[1:4], reference)]))
            x = (1+z)/2
            algebraic = lambda v: 3*(2*v-3)/(32*mp.pi*v**mp.mpf('2.5')*mp.sqrt(v-1))
            g, gp, gpp = [mp.diff(algebraic, x, n)-3/(10*mp.pi)*(-1)**n*mp.rf(2, n)*mp.rf(4, n)/mp.rf(mp.mpf('3.5'), n)*mp.hyp2f1(2+n, 4+n, mp.mpf('3.5')+n, 1-x) for n in range(3)]
            d = x*(x-1)
            g1 = (d*d*gpp+4*d*(2*x-1)*gp+(12*d+1)*g)/3
            g3 = -(2*d*d*gpp/3+8*d*(2*x-1)*gp/3+(8*d+1)*g)/2
            g4 = -4*d/3*(d*gpp/4+(2*x-1)*gp+3*g)
            g5 = -(x-1)*(x*x*(x-1)*gpp/3+x*(8*x-5)*gp/3+(4*x-1)*g)
            parallel_coefficients = np.array([complex(v) for v in (g1, 4*g5-3*g4, g3, g4, g5)])
            independent_geometry = (np.asarray(complex(z)), *reference, geometry[4], geometry[5])
            raw = global_join.raw_coefficients(complex(z), *global_join.closed_derivatives(complex(x)))
            for leg in ((0, 0), (0, 1), (1, 1)):
                expected = global_join.ward.bitensor(parallel_coefficients, *independent_geometry, leg)
                actual = global_join.raw_tensor(raw, geometry, leg)
                tensors.append(dict(time=time, leg=list(leg), relative_error=float(np.linalg.norm(actual-expected)/np.linalg.norm(expected))))
    return dict(profiles=profiles, angular=angles, geometry=geometries, tensors=tensors)


def run_task(task):
    group, name, args = task
    return group, {'precise': precise_flux, 'floating': boundary_flux, 'euclidean': euclidean_flux}[name](*args)


def make_report(workers):
    tasks = [('whole_failure', 'floating', (.25, 1., 0., d, 144)) for d in (24, 36, 48)]
    tasks += [('split_failure', 'floating', (.0625, 1., .4, d, a, 6., False, True, n))
              for d, a, n in [(16, 96, 64), (24, 144, 96), (36, 216, 144)]]
    tasks += [('base', 'precise', (e, 1., k, d, n, 40)) for k in (0., .4) for e in (.25, .125, .0625)
              for d, n in [(16, 64), (24, 96), (36, 144)]]
    tasks += [('independent', 'precise', (.0625, 1., .4, d, n, precision))
              for d, n, precision in [(24, 144, 40), (36, 216, 40), (36, 144, 60)]]
    tasks += [('small', 'precise', (e, 1., k, 36, n, 40)) for k in (0., .4) for e in (.03125, .015625) for n in (144, 216)]
    tasks += [('wrong_time', 'floating', (.25, 1., 0., 24, 144, 6., True, True, 96))]
    tasks += [('euclidean', 'euclidean', (e, 1., k, n, 40)) for k in (0., .4) for e in (.25, .0625, .015625) for n in (16, 24, 36)]
    groups = {name: [] for name in ('whole_failure', 'split_failure', 'base', 'independent', 'small', 'wrong_time', 'euclidean')}
    with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
        for group, row in pool.map(run_task, tasks):
            groups[group].append(row)
    controls = local_controls()
    base, other = groups['base'], groups['independent']
    sequences = [[row for row in base if row['k'] == k and row['degree'] == 36]
                 +[row for row in groups['small'] if row['k'] == k and row['tail_order'] == 216] for k in (0., .4)]
    pairings = []
    for sequence in sequences:
        for row in sequence:
            target = unpack(row['target'])
            radial, mixed = unpack(row['radial']), unpack(row['mixed'])
            pairings.append(dict(cutoff=row['cutoff'], k=row['k'],
                                 radial_only_error=float(np.linalg.norm(radial-target)/np.linalg.norm(target)),
                                 mixed_relative_norm=float(np.linalg.norm(mixed)/np.linalg.norm(target)),
                                 total_error=row['relative_error']))
    contour = []
    for row in groups['euclidean']:
        if row['order'] != 36:
            continue
        reference = next(r for rows in sequences for r in rows if r['cutoff'] == row['cutoff'] and r['k'] == row['k'])
        contour.append(dict(cutoff=row['cutoff'], k=row['k'], relative_error=refinement(row, reference)))
    gates = dict(
        scalar_profile=all(r['relative_error'] < 1e-12 and r['scalar_error'] < 1e-12 for r in controls['profiles']),
        exact_angular_moments=all(r['relative_error'] < 1e-10 for r in controls['angular']),
        poincare_geometry=all(e < 1e-12 for r in controls['geometry'] for e in r['relative_errors']),
        complete_tensor=all(r['relative_error'] < 1e-10 for r in controls['tensors']),
        whole_halfline_failure_retained=refinement(groups['whole_failure'][1], groups['whole_failure'][2]) > 1e-4,
        floating_split_failure_retained=groups['split_failure'][-1]['trace_relative_error'] > 1e-7,
        combined_refinements=all(refinement(base[i+1], base[i+2]) < 1e-4 for i in range(0, 18, 3)),
        independent_degree=refinement(other[0], base[-1]) < 1e-4,
        independent_tail=refinement(other[1], base[-1]) < 1e-4,
        independent_precision=refinement(other[2], base[-1]) < 1e-12,
        euclidean_quadrature=all(refinement(groups['euclidean'][i+1], groups['euclidean'][i+2]) < 1e-4 for i in range(0, 18, 3)),
        independent_contour=all(r['relative_error'] < 1e-4 for r in contour),
        small_cutoff_tail=all(refinement(groups['small'][i], groups['small'][i+1]) < 1e-4 for i in range(0, 8, 2)),
        qualified_trace=all(r['trace_relative_error'] < 1e-7 for group in ('base', 'independent', 'small') for r in groups[group]),
        shrinking_remainder=all(a['relative_error'] > b['relative_error'] for rows in sequences for a, b in zip(rows, rows[1:])),
        nonzero_mixed_retained=all(r['mixed_relative_norm'] > .01 for r in pairings),
        wrong_time_sign_detected=refinement(groups['wrong_time'][0], base[1]) > .01,
        reversed_order_detected=all(float(np.linalg.norm(unpack(r['components'])+unpack(r['target']))/np.linalg.norm(unpack(r['target']))) > 1 for rows in sequences for r in rows))
    root = global_join.join.ROOT
    paths = ['scripts/holographic_bulk_boundary.py', 'tests/test_holographic_bulk_boundary.py',
             'docs/holographic_bulk_boundary_protocol_20261004.md', 'docs/holographic_bulk_boundary_argument_20261004.md',
             'docs/holographic_bulk_boundary_review_20261004.md', 'scripts/holographic_bulk_global.py',
             'scripts/holographic_bulk_join.py', 'scripts/holographic_bulk_ward.py',
             'data/derived/holographic-bulk-global-v1/report.json']
    return dict(schema='holographic-bulk-boundary-v1', provenance={p: global_join.join.sha(root/p) for p in paths},
                primary_sources=global_join.join.exchange.sources(), controls=controls, quadrature=groups,
                pairings=pairings, contour_comparison=contour, gates=gates, all_gates_pass=all(gates.values()),
                scope=dict(external_laplace_fourier_probe=True, fixed_prepared_state_replaced=False,
                           full_future_poincare_control=True, original_rindler_vertex_region=False,
                           finite_part_numeric_control=True, certified_error_bounds=False, compact_test_theorem_from_numerics=False,
                           selected_causal_fold=False, selected_diagram=False, renormalized_entropy=False, full_order_G=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=min(32, os.cpu_count() or 1))
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('workers must be in[1,32]')
    result = make_report(args.workers)
    if args.verify:
        global_join.join.verify_report(json.loads(OUT.read_text()), result)
        print('Boundary control report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(result, handle, indent=2, sort_keys=True)
            handle.write('\n')
        print(OUT)
    print(json.dumps(result['gates'], indent=2))
    if not result['all_gates_pass']:
        raise SystemExit('A frozen boundary gate failed; report retained')


if __name__ == '__main__':
    main()
