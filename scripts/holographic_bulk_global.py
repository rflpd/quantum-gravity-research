#!/usr/bin/env python3
"""Complete post-boundary TT continuation and two-sector isolated join."""

from fractions import Fraction
from functools import lru_cache
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import math
import os

import mpmath as mp
import numpy as np
import sympy as sp

import holographic_bulk_join as join
import holographic_bulk_ward as ward

OBSERVATION = (.6, 2.4, .35)
OUT = join.ROOT/'data/derived/holographic-bulk-global-v1/report.json'


@lru_cache(maxsize=1)
def closed_functions():
    x, s, r = sp.symbols('x s r')
    d = x*(x-1)
    g = 3*(2*x-3)/(32*sp.pi*x*x*s)-3*(4*d+3)/(64*sp.pi*d*d)+9*(2*x-1)*r/(64*sp.pi*s**5)
    derivative = lambda f: sp.diff(f, x)+sp.diff(f, s)*(2*x-1)/(2*s)+sp.diff(f, r)/(2*s)
    gp = derivative(g)
    return sp.lambdify((x, s, r), (g, gp, derivative(gp)), 'numpy', cse=True)


def closed_derivatives(x):
    x = np.asarray(x, complex)
    root, other = np.sqrt(x), np.sqrt(x-1)
    return closed_functions()(x, root*other, np.log(root+other))


def raw_coefficients(z, g, gp, gpp):
    d = (z*z-1)/4
    return ((d*d*gpp+4*d*z*gp+(12*d+1)*g)/3,
            -(96*g+32*gp*z+(2*z*z-1)*gpp)/48,
            -(2*d*d*gpp/3+8*d*z*gp/3+(8*d+1)*g)/2,
            -(48*g+16*gp*z+(z*z-1)*gpp)/48,
            (48*g*z+(16*z*z-4)*gp+(z**3-z)*gpp)/48)


def raw_tensor(coefficients, geometry, leg):
    _, p, q, mixed, gx, gy = geometry
    i, j = leg
    mi, mj = mixed[..., i, :], mixed[..., j, :]
    xij = gx[i] if i == j else 0.
    yy = gy[..., :, None]*np.eye(3)
    pp = p[..., i]*p[..., j]
    structures = (xij*yy, pp[..., None, None]*ward.outer(q, q),
                  ward.outer(mi, mj)+ward.outer(mj, mi),
                  xij*ward.outer(q, q)+pp[..., None, None]*yy,
                  p[..., j, None, None]*(ward.outer(mi, q)+ward.outer(q, mi))
                  +p[..., i, None, None]*(ward.outer(mj, q)+ward.outer(q, mj)))
    return sum(np.asarray(c)[..., None, None]*v for c, v in zip(coefficients, structures))


def fermi_point(z, theta, observation=OBSERVATION):
    t, rx, yx = observation
    ax = np.sqrt(rx*rx-1)
    k2 = ax*ax*np.sinh(t)**2-1
    if k2 <= 0 or t <= 0:
        raise ValueError('Require positive post-boundary observation time')
    k, b = np.sqrt(k2), ax*np.cosh(t)
    root = np.sqrt(k2+z*z)
    x0 = (b*root*np.cosh(theta)-rx*z)/k2
    x2 = (rx*root*np.cosh(theta)-b*z)/k2
    x1 = root*np.sinh(theta)/k
    r = np.sqrt(1+x2*x2)
    return r, yx+np.arctanh(x1/x0), x2/k


def smooth_polynomials(z, sector):
    d = z*z-1
    if sector == 'direct':
        return np.array([d*d*(2*z**3+4*z*z-3*z-2),
                         -(4*z**5+8*z**4-12*z**3-32*z*z+59*z-30),
                         -d*d*(2*z**3+4*z*z-z-6),
                         -d*(2*z**3+4*z*z-7*z+6),
                         d*(2*z**4+4*z**3-3*z*z-10*z+10)])/(8*np.pi)
    if sector == 'reflected':
        return np.array([-3*z*d*d, -15*z*(2*z*z+5), -3*z*d*d,
                         15*z*d, 3*d*(3*z*z+2)])/8
    raise ValueError('Unknown causal sector')


def angular_smooth(z, angular, limit, sector, observation=OBSERVATION):
    theta, weights = join.surface.quadrature(angular, (-limit, limit))
    r, y, measure = fermi_point(z, theta, observation)
    geometry = list(join.invariant_geometry((np.zeros_like(r), r, y), 0,
                                            observation, euclidean_cap=True))
    _, rx, yx = observation
    geometry[0] = np.full_like(r, z)
    # The invariant fixes these otherwise cancelling large-radius differences.
    geometry[1][..., 1] = (rx*z-r*np.cosh(y-yx))/(rx*rx-1)
    geometry[2][..., 1] = (r*z-rx*np.cosh(y-yx))/(r*r-1)
    gradient = join.source_jet(0, r, y)[1]
    inverse = 1/ward.metric(r)
    polynomial = smooth_polynomials(z, sector)
    values = []
    for leg in join.LEGS:
        tensor = raw_tensor(polynomial, geometry, leg)
        density = np.sum(tensor[..., 0, :]*inverse[..., 0, None]*inverse*gradient, axis=-1)
        values.append(float(np.sum(weights*measure*density).real))
    return np.array(values)


@lru_cache(maxsize=16)
def shifted_polynomials(degree):
    polynomials = [[1], [-1, 2]]
    for _ in range(1, degree):
        old, current = polynomials[-2:]
        new = [0]*(len(current)+1)
        for k, c in enumerate(current):
            new[k] -= 2*c
            new[k+1] += 4*c
        for k, c in enumerate(old):
            new[k] -= c
        polynomials.append(new)
    return tuple(tuple(p) for p in polynomials[:degree+1])


def half_gamma(n):
    if n >= 0:
        return Fraction(math.factorial(2*n), 4**n*math.factorial(n))
    return Fraction(1)/math.prod(Fraction(2*k+1, 2) for k in range(n, 0))


@lru_cache(maxsize=32)
def jacobi_moments_over_pi(degree, left=4, right=2):
    values = []
    for p in shifted_polynomials(degree):
        moment = Fraction(0)
        for k, c in enumerate(p):
            total = k+1-left-right
            if total > 0:
                moment += c*half_gamma(k-left)*half_gamma(-right)/math.factorial(total-1)
        values.append(moment*Fraction(1, 2**(left+right)))
    return tuple(values)


@lru_cache(maxsize=16)
def halfline_moments(degree, power=4):
    return tuple(sum((Fraction(2*c, 2*k+1-2*power) for k, c in enumerate(p)), Fraction(0))
                 for p in shifted_polynomials(degree))


def original_post_boundary_join(degree, angular, limit=8., observation=OBSERVATION):
    nodes = np.cos(np.pi*np.arange(degree+1)/degree)
    direct_values = np.array([angular_smooth(z, angular, limit, 'direct', observation) for z in nodes])
    reflected_values = []
    for x in nodes:
        v = (x+1)/2
        if v == 1:
            value = np.zeros(6)
        else:
            z = -1/(1-v)
            value = (1-v)**7/(2-v)**4.5*angular_smooth(z, angular, limit, 'reflected', observation)
        reflected_values.append(value)
    c_direct = np.polynomial.chebyshev.chebfit(nodes, direct_values, degree)
    c_reflected = np.polynomial.chebyshev.chebfit(nodes, reflected_values, degree)
    moments = np.array([float(q)*np.pi for q in jacobi_moments_over_pi(degree)])
    other_moments = np.array([float(q) for q in halfline_moments(degree)])
    direct, reflected = moments @ c_direct, other_moments @ c_reflected
    total = direct+reflected
    return dict(degree=degree, angular=angular, limit=limit, observation=list(observation),
                direct=direct.tolist(), reflected=reflected.tolist(), components=total.tolist(),
                trace_relative_error=join.observation_trace(total, observation))


PI_LONG = np.longdouble('3.141592653589793238462643383279502884')


def angular_extended(z, angular, limit, sector, observation=OBSERVATION, wrong_y_parity=False):
    dtype = np.longdouble
    z = dtype(z)
    t, rx, yx = map(dtype, observation)
    theta, weights = (np.asarray(v, dtype=dtype) for v in join.surface.quadrature(angular, (-limit, limit)))
    ax = np.sqrt(rx*rx-1)
    k2, b = ax*ax*np.sinh(t)**2-1, ax*np.cosh(t)
    if not np.isfinite(k2) or k2 <= 0 or t <= 0:
        raise ValueError('Require positive post-boundary observation time')
    k, rootz = np.sqrt(k2), np.sqrt(k2+z*z)
    x0 = (b*rootz*np.cosh(theta)-rx*z)/k2
    x2 = (rx*rootz*np.cosh(theta)-b*z)/k2
    x1 = rootz*np.sinh(theta)/k
    r, relative_y = np.sqrt(1+x2*x2), np.arctanh(x1/x0)
    return contract_extended(z, r, yx+relative_y, x2, x2/k, weights, sector,
                             observation, wrong_y_parity)


def contract_extended(z, r, y, x2, measure, weights, sector, observation, wrong_y_parity=False):
    dtype = np.longdouble
    t, rx, yx = map(dtype, observation)
    ax = np.sqrt(rx*rx-1)
    relative_y, n = y-yx, x2*x2
    cv = np.cosh(relative_y)
    sv = np.sinh(relative_y)*(1 if wrong_y_parity else -1)
    a = dtype(join.prepared.BALL)
    alpha, beta = (1+a*a)/(2*a), (1-a*a)/(2*a)
    u = alpha*r*np.cosh(y)+beta*x2
    ch, sh, source_weights = (np.asarray(v, dtype=dtype) for v in join.source_nodes(64))
    den = 1+u[:, None]**2*sh**2
    num = u[:, None]**2*(2*ch**2+1)-1
    fu = np.sum(source_weights*(2*u[:, None]*(2*ch**2+1)/den**dtype('2.5')
                   -5*u[:, None]*sh**2*num/den**dtype('3.5')), axis=-1)/8
    fr, fy = fu*(alpha*np.cosh(y)+beta*r/x2), fu*alpha*r*np.sinh(y)
    qt, qr, qy = ax*x2*np.sinh(t), (r*z-rx*cv)/n, -rx*r*sv
    qtime, qgradient = -qt/n, n*qr*fr+qy/(r*r)*fy
    p = np.stack((-qt, (rx*z-r*cv)/(ax*ax), -qy), axis=-1)
    zero = np.zeros_like(r)
    mt = np.stack((ax*x2*np.cosh(t), rx/ax*x2*np.sinh(t), zero), axis=-1)
    mr = np.stack((-ax*r/x2*np.sinh(t), cv-rx*r/(ax*x2)*np.cosh(t), rx*sv), axis=-1)
    my = np.stack((zero, -r*sv, -rx*r*cv), axis=-1)
    mtime, mgradient = -mt/n[:, None], mr*(n*fr)[:, None]+my*(fy/(r*r))[:, None]
    coefficient = np.asarray(smooth_polynomials(z, sector), dtype=dtype)
    if sector == 'direct':
        coefficient *= dtype(np.pi)/PI_LONG
    gx = (-(rx*rx-1), 1/(rx*rx-1), rx*rx)
    result = []
    for i, j in join.LEGS:
        pp = p[:, i]*p[:, j]
        t2 = pp*qtime*qgradient
        t3 = mtime[:, i]*mgradient[:, j]+mtime[:, j]*mgradient[:, i]
        t4 = (gx[i] if i == j else 0)*qtime*qgradient
        t5 = p[:, j]*(mtime[:, i]*qgradient+mgradient[:, i]*qtime) \
              +p[:, i]*(mtime[:, j]*qgradient+mgradient[:, j]*qtime)
        density = coefficient[1]*t2+coefficient[2]*t3+coefficient[3]*t4+coefficient[4]*t5
        result.append(np.sum(weights*measure*density))
    return np.array(result, dtype=dtype)


def rational_long(q):
    return np.longdouble(q.numerator)/np.longdouble(q.denominator)


def cosine_coefficients(values):
    degree = len(values)-1
    indices = np.arange(degree+1, dtype=np.longdouble)
    cosine = np.cos(PI_LONG*indices[:, None]*indices[None, :]/degree)
    weight = np.ones(degree+1, dtype=np.longdouble)
    weight[[0, -1]] = .5
    result = 2/np.longdouble(degree)*(cosine @ (weight[:, None]*values))
    result[[0, -1]] /= 2
    return result


def post_boundary_join(degree, angular, limit=8., observation=OBSERVATION):
    if degree < 2 or not np.isfinite(limit) or limit <= 0:
        raise ValueError('Require degree >= 2 and finite positive angular limit')
    nodes = np.cos(PI_LONG*np.arange(degree+1, dtype=np.longdouble)/degree)
    direct_values = np.array([angular_extended(z, angular, limit, 'direct', observation) for z in nodes])
    reflected_values = []
    for x in nodes:
        v = (x+1)/2
        if v == 1:
            value = np.zeros(6, dtype=np.longdouble)
        else:
            z = -1/(1-v)
            value = (1-v)**7/(2-v)**np.longdouble('4.5')*angular_extended(z, angular, limit, 'reflected', observation)
        reflected_values.append(value)
    direct = np.array([rational_long(q)*PI_LONG for q in jacobi_moments_over_pi(degree)]) @ cosine_coefficients(direct_values)
    reflected = np.array([rational_long(q) for q in halfline_moments(degree)]) @ cosine_coefficients(np.array(reflected_values))
    total = direct+reflected
    return dict(degree=degree, angular=angular, limit=limit, observation=list(observation),
                direct=[float(v) for v in direct], reflected=[float(v) for v in reflected],
                components=[float(v) for v in total], trace_relative_error=join.observation_trace(total, observation))


def critical_endpoint(rx=2.4, yx=.35, order=64):
    dtype = np.longdouble
    rx, yx, a = map(dtype, (rx, yx, join.prepared.BALL))
    ch, sh, weights = (np.asarray(v, dtype=dtype) for v in join.source_nodes(order))
    source = np.sum(weights*(2*ch*ch+1)/(8*sh**5))
    scale = ((1+a*a)*np.cosh(yx)+1-a*a)/(2*a)
    tt, n = -15*source/(rx*scale**3), rx*rx-1
    return tt*np.array([1, 1/n, 0, 1/n**2, 0, 0], dtype=dtype)


def critical_angular(z, angular, rx=2.4, yx=.35, wrong_zero_endpoint=False):
    dtype = np.longdouble
    z, rx, yx = map(dtype, (z, rx, yx))
    if not np.all(np.isfinite([z, rx, yx])) or rx <= 1 or not 0 <= z <= 1:
        raise ValueError('Require 0 <= Z <= 1, rx > 1 and finite coordinates')
    if z == 0:
        return np.zeros(6, dtype=dtype) if wrong_zero_endpoint else critical_endpoint(rx, yx)
    v, weights = (np.asarray(a, dtype=dtype) for a in join.surface.quadrature(angular, (-1., 1.)))
    w, jac = v/(1-v*v), (1+v*v)/(1-v*v)**2
    x0 = (rx*rx*(1+w*w)+z*z)/(2*rx*z)
    x2 = (rx*rx*(1+w*w)-z*z)/(2*rx*z)
    r, y = np.sqrt(1+x2*x2), yx+np.arctanh(w/x0)
    observation = (np.arctanh(1/rx), rx, yx)
    return contract_extended(z, r, y, x2, x2/z, weights*jac, 'direct', observation)/(1+z)**dtype('4.5')


def critical_join(degree, angular, rx=2.4, yx=.35, wrong_zero_endpoint=False):
    if degree < 2:
        raise ValueError('Require degree >= 2')
    nodes = np.cos(PI_LONG*np.arange(degree+1, dtype=np.longdouble)/degree)
    values = np.array([critical_angular((1-x)/2, angular, rx, yx, wrong_zero_endpoint) for x in nodes])
    coefficients = cosine_coefficients(values)
    moments = np.array([rational_long(q) for q in halfline_moments(degree, 2)])
    result = moments @ coefficients
    observation = (float(np.arctanh(1/np.longdouble(rx))), rx, yx)
    return dict(degree=degree, angular=angular, observation=list(observation),
                components=[float(v) for v in result], trace_relative_error=join.observation_trace(result, observation))


def strip_density(z, theta, epsilon, observation=OBSERVATION):
    r, y, measure = fermi_point(z, theta, observation)
    geometry = list(join.invariant_geometry((np.zeros_like(r), r, y), epsilon, observation))
    t, rx, yx = observation
    ax, root = np.sqrt(rx*rx-1), np.sqrt(r*r-1)
    zz = z+ax*root*(2*np.cosh(t)*np.sin(epsilon/2)**2+1j*np.sinh(t)*np.sin(epsilon))
    geometry[0] = zz
    geometry[1][..., 1] = (rx*zz-r*np.cosh(y-yx))/(rx*rx-1)
    geometry[2][..., 1] = (r*zz-rx*np.cosh(y-yx))/(r*r-1)
    coefficients = raw_coefficients(zz, *closed_derivatives((1+zz)/2))
    gradient = join.source_jet(0, r, y)[1]
    inverse = 1/ward.metric(r)
    result = []
    for leg in join.LEGS:
        tensor = raw_tensor(coefficients, geometry, leg)
        value = np.sum(tensor[..., 0, :]*inverse[..., 0, None]*inverse*gradient, axis=-1)
        result.append(-2*measure*value.imag)
    return np.stack(result, axis=-1)


def regulated_strip(order, angular, epsilon, limit=4., observation=OBSERVATION):
    theta, weights = join.surface.quadrature(angular, (-limit, limit))
    zn, zw = join.composite_nodes(order, (-1.2, -1., -.8, 0., .8, 1., 1.2, 1.3))
    u, w = join.surface.quadrature(order, (0., 1.))
    zn = np.concatenate((zn, -1.2-u/(1-u)))
    zw = np.concatenate((zw, w/(1-u)**2))
    result = np.zeros(6)
    for z, w in zip(zn, zw):
        result += w*np.einsum('i,ij->j', weights, strip_density(z, theta, epsilon, observation))
    return dict(order=order, angular=angular, epsilon=epsilon, limit=limit,
                components=result.tolist(), trace_relative_error=join.observation_trace(result, observation))


def scalar_controls():
    rows = []
    with mp.workdps(50):
        def closed(x):
            d, s = x*(x-1), mp.sqrt(x)*mp.sqrt(x-1)
            r = mp.log(mp.sqrt(x)+mp.sqrt(x-1))
            return 3*(2*x-3)/(32*mp.pi*x*x*s)-3*(4*d+3)/(64*mp.pi*d*d)+9*(2*x-1)*r/(64*mp.pi*s**5)

        def original(x):
            return 3*(2*x-3)/(32*mp.pi*x**mp.mpf('2.5')*mp.sqrt(x-1))-3/(10*mp.pi)*mp.hyp2f1(2, 4, mp.mpf('3.5'), 1-x)

        for real, imag in [('1.2', '0'), ('2', '0'), ('.2', '.1'), ('-.5', '.01'), ('-2', '-.02')]:
            x = mp.mpc(real, imag)
            expected = [mp.diff(original, x, n) for n in range(3)]
            actual = [mp.diff(closed, x, n) for n in range(3)]
            floating = closed_derivatives(complex(x))
            rows.append(dict(x=[real, imag], exact_relative_errors=[float(abs(a/b-1)) for a, b in zip(actual, expected)],
                             floating_relative_errors=[float(abs(mp.mpc(complex(a))/b-1)) for a, b in zip(floating, expected)]))
    return rows


def kernel_controls():
    rows = []
    for observation, point, epsilon in [((.2, 2.4, .35), (0., 2.1, .2), .08),
                                        ((.8, 2.4, .35), (0., 5., .4), .02),
                                        ((1.2, 2.4, .35), (0., 3., .35), .02)]:
        geometry = join.invariant_geometry(point, epsilon, observation)
        z = geometry[0]
        coefficients = raw_coefficients(z, *closed_derivatives((1+z)/2))
        shifted = (point[0]-observation[0], point[1], point[2]-observation[2]+ward.EXTERNAL[2])
        for leg in ((0, 0), (0, 1), (1, 1)):
            expected = ward.high_precision_kernel(shifted, epsilon, leg)
            actual = raw_tensor(coefficients, geometry, leg)
            old = ward.bitensor(ward.coefficients((1+z)/2), *geometry, leg)
            rows.append(dict(observation=list(observation), point=list(point), epsilon=epsilon, leg=list(leg),
                             closed_relative_error=float(np.linalg.norm(actual-expected)/np.linalg.norm(expected)),
                             old_relative_error=float(np.linalg.norm(old-expected)/np.linalg.norm(expected))))
    return rows


def contraction_controls():
    rows = []
    for z in (-3., -.5, .5):
        sector = 'reflected' if z < -1 else 'direct'
        reference = angular_smooth(z, 64, 4., sector)
        actual = angular_extended(z, 64, 4., sector)
        wrong = angular_extended(z, 64, 4., sector, wrong_y_parity=True)
        rows.append(dict(z=z, relative_error=float(np.linalg.norm(actual-reference)/np.linalg.norm(reference)),
                         wrong_parity_relative_error=float(np.linalg.norm(wrong-reference)/np.linalg.norm(reference))))
    return rows


def endpoint_controls():
    target = critical_endpoint()
    rows = []
    for z in (.1, .03, .01, .003):
        value, fine = critical_angular(z, 216), critical_angular(z, 288)
        rows.append(dict(z=z, components=[float(v) for v in fine],
                         endpoint_relative_error=float(np.linalg.norm(fine-target)/np.linalg.norm(target)),
                         angular_relative_error=float(np.linalg.norm(fine-value)/np.linalg.norm(fine))))
    return dict(components=[float(v) for v in target], samples=rows,
                source_refinement=float(np.linalg.norm(critical_endpoint(order=96)-target)/np.linalg.norm(target)))


def chart_controls():
    rows = []
    with mp.workdps(40):
        rx, yx = mp.mpf('2.4'), mp.mpf('.35')
        for critical, z, angle in [(False, '-2', '.7'), (False, '.5', '-.4'),
                                    (True, '.2', '.8'), (True, '.7', '-.3')]:
            t = mp.atanh(1/rx) if critical else mp.mpf('.6')
            b = mp.sqrt(rx*rx-1)*mp.cosh(t)
            k2 = (rx*rx-1)*mp.sinh(t)**2-1

            def chart(z, angle):
                if critical:
                    x0 = (rx*rx*(1+angle*angle)+z*z)/(2*rx*z)
                    x2 = (rx*rx*(1+angle*angle)-z*z)/(2*rx*z)
                    x1 = angle
                else:
                    root = mp.sqrt(k2+z*z)
                    x0 = (b*root*mp.cosh(angle)-rx*z)/k2
                    x2 = (rx*root*mp.cosh(angle)-b*z)/k2
                    x1 = root*mp.sinh(angle)/mp.sqrt(k2)
                return mp.sqrt(1+x2*x2), yx+mp.atanh(x1/x0), x0, x1, x2

            zz, aa = mp.mpf(z), mp.mpf(angle)
            r, y, x0, x1, x2 = chart(zz, aa)
            derivative = mp.matrix([[mp.diff(lambda u: chart(u, aa)[i], zz),
                                     mp.diff(lambda v: chart(zz, v)[i], aa)] for i in range(2)])
            expected_measure = x2/zz if critical else x2/mp.sqrt(k2)
            rows.append(dict(critical=critical, z=z, angle=angle,
                             embedding_error=float(abs(x0*x0-x1*x1-x2*x2-1)),
                             invariant_error=float(abs(rx*x0-b*x2-zz)),
                             jacobian_relative_error=float(abs(r*abs(mp.det(derivative))/expected_measure-1)),
                             inside_wedge=bool(x2 > 0)))
    return rows


def run_task(task):
    group, function, args = task
    return group, {'original': original_post_boundary_join, 'post': post_boundary_join,
                   'critical': critical_join, 'strip': regulated_strip}[function](*args)


def make_report(workers):
    tasks = [('original', 'original', (d, a, 8.)) for d, a in [(12, 64), (20, 96), (32, 144)]]
    tasks += [('original', 'original', (d, 288, 16.)) for d in (48, 64)]
    for group, obs in [('post', OBSERVATION), ('second', (.8, 2.4, .35))]:
        tasks += [(group, 'post', (d, a, limit, obs)) for d, a, limit in
                  [(32, 288, 16.), (48, 288, 16.), (64, 288, 16.), (48, 384, 16.), (48, 288, 12.)]]
    tasks += [('critical', 'critical', (d, a)) for d, a in [(16, 96), (24, 144), (36, 216), (36, 288)]]
    tasks += [('wrong_endpoint', 'critical', (d, a, 2.4, .35, True)) for d, a in [(16, 96), (24, 144), (36, 216)]]
    tasks += [('strip', 'strip', (n, 96, epsilon)) for epsilon in (.02, .01, .005, .0025) for n in (32, 48, 72)]
    tasks += [('strip_target', 'post', (48, 144, 4.))]
    groups = {name: [] for name in ('original', 'post', 'second', 'critical', 'wrong_endpoint', 'strip', 'strip_target')}
    with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
        for group, row in pool.map(run_task, tasks):
            groups[group].append(row)
    scalar, kernels, contractions = scalar_controls(), kernel_controls(), contraction_controls()
    endpoint, charts = endpoint_controls(), chart_controls()
    refine = lambda a, b: join.refinement(a, b, 'components')
    limits = [dict(epsilon=row['epsilon'], relative_error=refine(row, groups['strip_target'][0]))
              for row in groups['strip'] if row['order'] == 72]
    gates = dict(
        closed_exact_formula=all(e < 1e-45 for row in scalar for e in row['exact_relative_errors']),
        closed_floating_formula=all(e < 1e-9 for row in scalar for e in row['floating_relative_errors']),
        full_bitensor=all(row['closed_relative_error'] < 1e-9 for row in kernels),
        old_post_antipodal_failure_retained=max(row['old_relative_error'] for row in kernels) > 1e-5,
        chart_invariant=all(row['embedding_error'] < 1e-30 and row['invariant_error'] < 1e-30 for row in charts),
        chart_measure=all(row['jacobian_relative_error'] < 1e-30 and row['inside_wedge'] for row in charts),
        collapsed_contraction=all(row['relative_error'] < 1e-12 for row in contractions),
        wrong_parity_retained=all(row['wrong_parity_relative_error'] > .01 for row in contractions),
        original_degree_failure_retained=refine(groups['original'][1], groups['original'][2]) > 1e-4,
        original_trace_failure_retained=groups['original'][-1]['trace_relative_error'] > 1e-7,
        critical_degree=refine(groups['critical'][1], groups['critical'][2]) < 1e-4,
        critical_angular=refine(groups['critical'][2], groups['critical'][3]) < 1e-4,
        critical_trace=all(row['trace_relative_error'] < 1e-7 for row in groups['critical']),
        wrong_zero_endpoint_failure_retained=refine(groups['wrong_endpoint'][1], groups['wrong_endpoint'][2]) > .1,
        endpoint_approach=all(a['endpoint_relative_error'] > b['endpoint_relative_error'] for a, b in zip(endpoint['samples'], endpoint['samples'][1:])),
        endpoint_angular=all(row['angular_relative_error'] < 1e-10 for row in endpoint['samples']),
        endpoint_source_refinement=endpoint['source_refinement'] < 1e-7,
        regulator_quadrature=all(refine(groups['strip'][i+1], groups['strip'][i+2]) < 1e-4 for i in (0, 3, 6, 9)),
        regulator_trace=all(row['trace_relative_error'] < 1e-7 for row in groups['strip']),
        regulator_approach=all(a['relative_error'] > b['relative_error'] for a, b in zip(limits, limits[1:])))
    for group in ('post', 'second'):
        rows = groups[group]
        gates[group+'_degree'] = refine(rows[1], rows[2]) < 1e-4
        gates[group+'_angular'] = refine(rows[1], rows[3]) < 1e-4
        gates[group+'_tail'] = refine(rows[1], rows[4]) < 1e-4
        gates[group+'_trace'] = all(row['trace_relative_error'] < 1e-7 for row in rows)
    paths = ['docs/holographic_bulk_global_protocol_20261004.md',
             'docs/holographic_bulk_global_argument_20261004.md',
             'docs/holographic_bulk_global_review_20261004.md',
             'scripts/holographic_bulk_global.py', 'tests/test_holographic_bulk_global.py',
             'scripts/holographic_bulk_join.py', 'scripts/holographic_bulk_ward.py',
             'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_surface.py',
             'data/derived/holographic-bulk-join-v2/report.json']
    return dict(schema='holographic-bulk-global-v1', provenance={p: join.sha(join.ROOT/p) for p in paths},
                primary_sources=join.exchange.sources(), longdouble_precision=int(np.finfo(np.longdouble).precision),
                scalar=scalar, kernels=kernels, contractions=contractions, endpoint=endpoint, charts=charts,
                quadrature=groups, regulator_comparison=limits, gates=gates, all_gates_pass=all(gates.values()),
                scope=dict(actual_source=True, post_boundary_isolated_join=True, critical_isolated_join=True,
                           certified_error_bounds=False, uniform_time_control=False, selected_causal_fold=False,
                           selected_diagram=False, renormalized_entropy=False, full_order_G=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=min(32, os.cpu_count() or 1))
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('workers must be in[1,32]')
    result = make_report(args.workers)
    if args.verify:
        join.verify_report(json.loads(OUT.read_text()), result)
        print('Global isolated join report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(result, handle, indent=2, sort_keys=True)
            handle.write('\n')
        print(OUT)
    print(json.dumps(result['gates'], indent=2))
    if not result['all_gates_pass']:
        raise SystemExit('A frozen global join gate failed; report retained')


if __name__ == '__main__':
    main()
