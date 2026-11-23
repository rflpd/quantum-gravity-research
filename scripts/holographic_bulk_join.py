#!/usr/bin/env python3
"""Actual prepared-source fixed-cap joins with explicit finite regulators."""

from functools import lru_cache
from fractions import Fraction
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os
import mpmath as mp
import numpy as np

from entropy_remainder_bounds import ROOT, sha
from holographic_moving_fourpoint import verify_report
import holographic_bulk_exchange as exchange
import holographic_bulk_metric as prepared
import holographic_bulk_surface as surface
import holographic_bulk_ward as ward

OBSERVATION = (.2, 2.4, .35)
LEGS = ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))
RECTANGLE = ((1.2, 6.), (-2., 2.))
PANELS = ((1.2, 1.5, 1.8, 2.2, 2.7, 3.5, 4.5, 6.),
          (-2., -1., -.5, -.1, .1, .35, .6, .9, 1.3, 2.))
OUT = ROOT/'data/derived/holographic-bulk-join-v2/report.json'


@lru_cache(maxsize=16)
def source_nodes(order):
    prepared.order_check(order)
    q, w = np.polynomial.legendre.leggauss(order)
    s = q+1
    return np.cosh(s+.5), np.sinh(s+.5), w*np.exp(-s-1/s-1/(2-s))


def source_jet(t, r, y, order=64):
    t, r, y = np.broadcast_arrays(np.asarray(t, dtype=complex), r, y)
    if np.any(r <= 1) or any(np.any(~np.isfinite(v)) for v in (t, r, y)):
        raise ValueError('Require finite interior source evaluation point')
    root = np.sqrt(r*r-1)
    a = prepared.BALL
    alpha, beta = (1+a*a)/(2*a), (1-a*a)/(2*a)
    u = alpha*r*np.cosh(y)+beta*root*np.cosh(t)
    v = root*np.sinh(t)
    du = np.stack((beta*root*np.sinh(t), alpha*np.cosh(y)+beta*r/root*np.cosh(t),
                   alpha*r*np.sinh(y)), axis=-1)
    dv = np.stack((root*np.cosh(t), r/root*np.sinh(t), np.zeros_like(t)), axis=-1)
    spatial = u*u+v*v-1
    ds = 2*u[..., None]*du+2*v[..., None]*dv
    ch, sh, weights = source_nodes(order)
    value, gradient = np.zeros_like(u), np.zeros_like(du)
    for sign in (-1, 1):
        aa = u[..., None]*ch+sign*1j*v[..., None]*sh
        da = du[..., None, :]*ch[:, None]+sign*1j*dv[..., None, :]*sh[:, None]
        d = aa*aa-spatial[..., None]
        n = 2*aa*aa+spatial[..., None]
        value += np.sum(weights*n/d**2.5, axis=-1)/16
        dn = 4*aa[..., None]*da+ds[..., None, :]
        dd = 2*aa[..., None]*da-ds[..., None, :]
        gradient += np.sum(weights[:, None]*(dn/d[..., None]**2.5
                              -2.5*n[..., None]*dd/d[..., None]**3.5), axis=-2)/16
    return value, gradient


def source_hessian(t, r, y, order=64):
    t, r, y = np.broadcast_arrays(np.asarray(t, complex), r, y)
    root = np.sqrt(r*r-1)
    a = prepared.BALL
    alpha, beta = (1+a*a)/(2*a), (1-a*a)/(2*a)
    u = alpha*r*np.cosh(y)+beta*root*np.cosh(t)
    v = root*np.sinh(t)
    du = np.stack((beta*root*np.sinh(t), alpha*np.cosh(y)+beta*r/root*np.cosh(t), alpha*r*np.sinh(y)), axis=-1)
    dv = np.stack((root*np.cosh(t), r/root*np.sinh(t), np.zeros_like(t)), axis=-1)
    ddu, ddv = np.zeros(t.shape+(3, 3), complex), np.zeros(t.shape+(3, 3), complex)
    ddu[..., 0, 0], ddv[..., 0, 0] = beta*root*np.cosh(t), v
    ddu[..., 0, 1] = ddu[..., 1, 0] = beta*r/root*np.sinh(t)
    ddv[..., 0, 1] = ddv[..., 1, 0] = r/root*np.cosh(t)
    ddu[..., 1, 1], ddv[..., 1, 1] = -beta/root**3*np.cosh(t), -np.sinh(t)/root**3
    ddu[..., 1, 2] = ddu[..., 2, 1] = alpha*np.sinh(y)
    ddu[..., 2, 2] = alpha*r*np.cosh(y)
    spatial = u*u+v*v-1
    ds = 2*u[..., None]*du+2*v[..., None]*dv
    dds = 2*(ward.outer(du, du)+u[..., None, None]*ddu
             +ward.outer(dv, dv)+v[..., None, None]*ddv)
    ch, sh, weights = source_nodes(order)
    value, gradient = np.zeros_like(u), np.zeros_like(du)
    hessian = np.zeros_like(ddu)
    for sign in (-1, 1):
        aa = u[..., None]*ch+sign*1j*v[..., None]*sh
        da = du[..., None, :]*ch[:, None]+sign*1j*dv[..., None, :]*sh[:, None]
        dda = ddu[..., None, :, :]*ch[:, None, None]+sign*1j*ddv[..., None, :, :]*sh[:, None, None]
        d, n = aa*aa-spatial[..., None], 2*aa*aa+spatial[..., None]
        dd, dn = 2*aa[..., None]*da-ds[..., None, :], 4*aa[..., None]*da+ds[..., None, :]
        ddd = 2*ward.outer(da, da)+2*aa[..., None, None]*dda-dds[..., None, :, :]
        ddn = 4*ward.outer(da, da)+4*aa[..., None, None]*dda+dds[..., None, :, :]
        value += np.sum(weights*n/d**2.5, axis=-1)/16
        gradient += np.sum(weights[:, None]*(dn/d[..., None]**2.5
                              -2.5*n[..., None]*dd/d[..., None]**3.5), axis=-2)/16
        term = (ddn/d[..., None, None]**2.5
                -2.5*(ward.outer(dn, dd)+ward.outer(dd, dn)+n[..., None, None]*ddd)/d[..., None, None]**3.5
                +8.75*n[..., None, None]*ward.outer(dd, dd)/d[..., None, None]**4.5)
        hessian += np.sum(weights[:, None, None]*term, axis=-3)/16
    for (c, i, j), connection in ward.connection(r).items():
        hessian[..., i, j] -= connection*gradient[..., c]
    hessian -= ward.metric(r)[..., :, None]*np.eye(3)*value[..., None, None]
    return value, gradient, hessian


def plane_source_jet(t, r, y, ns=64, nphi=128):
    aa, ay, c, weights = surface.source_data(y, ns, nphi)
    root = np.sqrt(r*r-1)
    value, gradient = 0j, np.zeros(3, complex)
    for cc in (c, c.conjugate()):
        q = cc*np.exp(t)+cc.conjugate()*np.exp(-t)
        d = r*aa+root*q
        dd = np.stack((root*(cc*np.exp(t)-cc.conjugate()*np.exp(-t)),
                       aa+r/root*q, r*ay), axis=-1)
        value += prepared.BALL**3*np.sum(weights/d**3)
        gradient -= 3*prepared.BALL**3*np.sum(weights[:, None]*dd/d[:, None]**4, axis=0)
    return value, gradient


def invariant_geometry(point, epsilon, observation=OBSERVATION, euclidean_cap=False):
    t, r, y = np.broadcast_arrays(*map(np.asarray, point))
    if (epsilon <= 0 and not (euclidean_cap and epsilon == 0)) or not np.isfinite(epsilon) or np.any(r <= 1):
        raise ValueError('Require positive regulator and interior Rindler point')
    tx, rx, yx = observation
    if rx <= 1:
        raise ValueError('Observation must be interior')
    ax, ay = np.sqrt(rx*rx-1), np.sqrt(r*r-1)
    q, v = tx-t-1j*epsilon, yx-y
    cq, sq, cv, sv = np.cosh(q), np.sinh(q), np.cosh(v), np.sinh(v)
    zeta = rx*r*cv-ax*ay*cq
    dx = np.stack((-ax*ay*sq, r*cv-rx/ax*ay*cq, rx*r*sv), axis=-1)
    dy = np.stack((ax*ay*sq, rx*cv-ax*r/ay*cq, -rx*r*sv), axis=-1)
    zero = np.zeros_like(zeta)
    mixed = np.stack((np.stack((ax*ay*cq, -ax*r/ay*sq, zero), axis=-1),
                      np.stack((rx/ax*ay*sq, cv-rx*r/(ax*ay)*cq, -r*sv), axis=-1),
                      np.stack((zero, rx*sv, -rx*r*cv), axis=-1)), axis=-2)
    return zeta, dx, dy, mixed, ward.metric(np.asarray(rx)), ward.metric(r)


def kernel_geometry(point, epsilon, observation=OBSERVATION, euclidean_cap=False):
    geometry = invariant_geometry(point, epsilon, observation, euclidean_cap)
    return ward.coefficients((1+geometry[0])/2), *geometry


def join_density(r, y, epsilon, observation=OBSERVATION, source_order=64):
    r, y = np.broadcast_arrays(r, y)
    geometry = kernel_geometry((np.zeros_like(r), r, y), epsilon, observation)
    inverse = 1/ward.metric(r)
    grad_initial = source_jet(0, r, y, source_order)[1]
    grad_endpoint = source_jet(1j*epsilon, r, y, source_order)[1]
    initial, endpoint = [], []
    for leg in LEGS:
        tensor = ward.bitensor(*geometry, leg)
        raised_time = tensor[..., 0, :]*inverse[..., 0, None]*inverse
        initial.append(-2*np.sum(raised_time*grad_initial, axis=-1).imag*r)
        endpoint.append(-2*np.sum(raised_time*grad_endpoint, axis=-1).imag*r)
    return np.stack(initial, axis=-1), np.stack(endpoint, axis=-1)


def rectangle_join(order, epsilon, bounds=RECTANGLE, source_order=64, observation=OBSERVATION):
    rn, rw = surface.quadrature(order, bounds[0])
    yn, yw = surface.quadrature(order, bounds[1])
    initial, endpoint = np.zeros(6), np.zeros(6)
    for r, w in zip(rn, rw):
        ii, ee = join_density(r, yn, epsilon, observation, source_order)
        initial += w*np.einsum('i,ij->j', yw, ii)
        endpoint += w*np.einsum('i,ij->j', yw, ee)
    return dict(order=order, epsilon=epsilon, bounds=[list(b) for b in bounds],
                initial=initial.tolist(), endpoint=endpoint.tolist())


def composite_nodes(order, edges):
    pairs = [surface.quadrature(order, (lo, hi)) for lo, hi in zip(edges, edges[1:])]
    return tuple(np.concatenate([pair[i] for pair in pairs]) for i in (0, 1))


def composite_join(order, epsilon, panels=PANELS, source_order=64, observation=OBSERVATION):
    rn, rw = composite_nodes(order, panels[0])
    yn, yw = composite_nodes(order, panels[1])
    initial, endpoint = np.zeros(6), np.zeros(6)
    for r, w in zip(rn, rw):
        ii, ee = join_density(r, yn, epsilon, observation, source_order)
        initial += w*np.einsum('i,ij->j', yw, ii)
        endpoint += w*np.einsum('i,ij->j', yw, ee)
    return dict(order=order, epsilon=epsilon, panels=[list(p) for p in panels],
                initial=initial.tolist(), endpoint=endpoint.tolist())


def source_controls():
    rows = []
    for t, r, y in ((0., 1.4, -.3), (.08j, 2.1, .2), (.2, 2.4, .35)):
        actual, gradient = source_jet(t, r, y)
        plane, plane_gradient = plane_source_jet(t, r, y)
        coarse, coarse_gradient = source_jet(t, r, y, 32)
        fine, fine_gradient = source_jet(t, r, y, 96)
        with mp.workdps(40):
            ch, sh, weights = ([mp.mpf(float(v)) for v in row] for row in source_nodes(64))
            a = mp.mpf(prepared.BALL)

            def reference(tt, rr, yy):
                root = mp.sqrt(rr*rr-1)
                u = ((1+a*a)*rr*mp.cosh(yy)+(1-a*a)*root*mp.cosh(tt))/(2*a)
                v = root*mp.sinh(tt)
                spatial = u*u+v*v-1
                return sum(w*(2*(u*c+sign*1j*v*s)**2+spatial)
                           /(16*((u*c+sign*1j*v*s)**2-spatial)**mp.mpf('2.5'))
                           for c, s, w in zip(ch, sh, weights) for sign in (-1, 1))

            coords = [mp.mpc(t), mp.mpf(r), mp.mpf(y)]
            derived = np.array([complex(ward.causal.derivative(reference, coords, i)) for i in range(3)])
        rows.append(dict(point=[str(t), r, y], value=float(actual.real),
                         plane_value_relative_error=float(abs(actual/plane-1)),
                         plane_gradient_relative_error=float(np.linalg.norm(gradient-plane_gradient)/np.linalg.norm(gradient)),
                         differentiated_gradient_relative_error=float(np.linalg.norm(gradient-derived)/np.linalg.norm(gradient)),
                         global32_relative_error=float(max(abs(coarse/actual-1), np.linalg.norm(coarse_gradient-gradient)/np.linalg.norm(gradient))),
                         global96_relative_error=float(max(abs(fine/actual-1), np.linalg.norm(fine_gradient-gradient)/np.linalg.norm(gradient)))))
    return rows


def kernel_controls():
    rows = []
    for point in ((0., 1.7, -.2), (0., 2.5, .4)):
        geometry = kernel_geometry(point, .08)
        shifted = (point[0]-OBSERVATION[0], point[1], point[2]-OBSERVATION[2]+ward.EXTERNAL[2])
        for leg in ((0, 0), (0, 1), (1, 1)):
            actual = ward.bitensor(*geometry, leg)
            reference = ward.high_precision_kernel(shifted, .08, leg)
            trace = np.sum(np.diag(actual)/ward.metric(np.asarray(point[1])))
            rows.append(dict(point=list(point), leg=list(leg),
                             relative_error=float(np.linalg.norm(actual-reference)/np.linalg.norm(reference)),
                             trace_relative_error=float(abs(trace)/np.linalg.norm(actual))))
    return rows


def causal_box(observation=OBSERVATION):
    t, r, y = observation
    radius_time = np.arctanh(1/r)
    if not 0 < abs(t) < radius_time:
        raise ValueError('Require nonzero time before the boundary null arrival')
    dy = np.arcsinh(np.sqrt(r*r-1)/r*np.sinh(abs(t)))
    return ((float(1/np.tanh(radius_time+abs(t))), float(1/np.tanh(radius_time-abs(t)))),
            (float(y-dy), float(y+dy)))


def refinement(coarse, fine, key):
    a, b = np.asarray(coarse[key]), np.asarray(fine[key])
    return float(np.linalg.norm(a-b)/max(np.linalg.norm(b), 1e-12))


def observation_trace(components, observation=OBSERVATION):
    value = np.asarray(components)
    inverse = 1/ward.metric(np.asarray(observation[1]))
    return float(abs(np.dot(inverse, value[[0, 3, 5]]))/max(np.linalg.norm(value), 1e-30))


def polar_point(chi, theta, observation=OBSERVATION):
    t, r, y = observation
    ax = np.sqrt(r*r-1)
    k = np.sqrt(1-ax*ax*np.sinh(t)**2)
    aa, bb = r/k, ax*np.cosh(t)/k
    x0 = aa*np.cosh(chi)+bb*np.sinh(chi)*np.cos(theta)
    x2 = bb*np.cosh(chi)+aa*np.sinh(chi)*np.cos(theta)
    x1 = np.sinh(chi)*np.sin(theta)
    rr = np.sqrt(1+x2*x2)
    return rr, y+np.arctanh(x1/x0), x2*np.sinh(chi)/rr


def polar_window(chi, inner=.55, outer=.8):
    if chi <= inner:
        return 1.
    if chi >= outer:
        return 0.
    u = (chi-inner)/(outer-inner)
    a, b = np.exp(-1/u), np.exp(-1/(1-u))
    return float(b/(a+b))


def polar_join(order, angular, epsilon, inner=.55, outer=.8, observation=OBSERVATION):
    t, rx, _ = observation
    k = np.sqrt(1-(rx*rx-1)*np.sinh(t)**2)
    null = np.arccosh(1/k)
    edges = sorted(set([0., .2, null-.1, null, null+.1, inner, outer]))
    cn, cw = composite_nodes(order, edges)
    theta = 2*np.pi*np.arange(angular)/angular
    initial, endpoint = np.zeros(6), np.zeros(6)
    for chi, w in zip(cn, cw):
        r, y, jacobian = polar_point(chi, theta, observation)
        ii, ee = join_density(r, y, epsilon, observation)
        weights = w*polar_window(chi, inner, outer)*jacobian*2*np.pi/angular
        initial += np.einsum('i,ij->j', weights, ii)
        endpoint += np.einsum('i,ij->j', weights, ee)
    return dict(order=order, angular=angular, epsilon=epsilon, inner=inner, outer=outer,
                initial=initial.tolist(), endpoint=endpoint.tolist())


def polar_controls():
    rows = []
    t, rx, yx = OBSERVATION
    k = np.sqrt(1-(rx*rx-1)*np.sinh(t)**2)
    for chi, theta in ((.3, .7), (.6, 2.2)):
        r, y, jac = polar_point(chi, theta)
        zeta = rx*r*np.cosh(y-yx)-np.sqrt((rx*rx-1)*(r*r-1))*np.cosh(t)
        with mp.workdps(40):
            tt, rr = mp.mpf(t), mp.mpf(rx)
            kk = mp.sqrt(1-(rr*rr-1)*mp.sinh(tt)**2)
            aa, bb = rr/kk, mp.sqrt(rr*rr-1)*mp.cosh(tt)/kk

            def chart(c, h):
                x0 = aa*mp.cosh(c)+bb*mp.sinh(c)*mp.cos(h)
                x2 = bb*mp.cosh(c)+aa*mp.sinh(c)*mp.cos(h)
                x1 = mp.sinh(c)*mp.sin(h)
                return mp.sqrt(1+x2*x2), mp.mpf(yx)+mp.atanh(x1/x0)

            coords = [mp.mpf(chi), mp.mpf(theta)]
            derivatives = mp.matrix([[ward.causal.derivative(lambda c, h: chart(c, h)[i], coords, j)
                                      for j in range(2)] for i in range(2)])
            determinant = float(mp.det(derivatives))
        rows.append(dict(chi=chi, theta=theta, invariant_error=float(abs(zeta-k*np.cosh(chi))),
                         jacobian_relative_error=abs(jac/determinant-1)))
    return rows


def cap_ward(order):
    bounds = ((.12, 2*np.pi-.12), (1.8, 3.), (.1, .6))
    nodes = [surface.quadrature(order, b) for b in bounds]

    def fields(tau, r, y):
        t = -1j*np.asarray(tau)
        geometry = kernel_geometry((t, r, y), 0, euclidean_cap=True)
        inverse = 1/ward.metric(np.asarray(r))
        tensor = ward.bitensor(*geometry, (1, 1))*ward.outer(inverse, inverse)
        value, gradient, hessian = source_hessian(t, r, y)
        density = r*np.sum(tensor*hessian, axis=(-2, -1))
        flux = np.asarray(r)[..., None]*np.einsum('...ab,...b->...a', tensor, gradient)
        flux[..., 0] *= 1j
        return density, flux

    volume = 0j
    for tau, wt in zip(*nodes[0]):
        for r, wr in zip(*nodes[1]):
            volume += wt*wr*np.dot(nodes[2][1], fields(tau, r, nodes[2][0])[0])
    faces = {}
    for axis, name in enumerate(('time', 'radial', 'transverse')):
        for side in (0, 1):
            other = [a for a in range(3) if a != axis]
            total = 0j
            for q, w in zip(*nodes[other[0]]):
                coords = [None, None, None]
                coords[axis], coords[other[0]], coords[other[1]] = bounds[axis][side], q, nodes[other[1]][0]
                # All coordinates must broadcast to the same face quadrature.
                coords = np.broadcast_arrays(*coords)
                flux = fields(*coords)[1][..., axis]
                total += (2*side-1)*w*np.dot(nodes[other[1]][1], flux)
            faces[name+('_lower' if side == 0 else '_upper')] = total
    boundary = sum(faces.values())
    rn, rw = nodes[1]
    yn, yw = nodes[2]
    frozen = 0.
    for r, w in zip(rn, rw):
        frozen += w*np.dot(yw, join_density(r, yn, .12)[0][..., 3])
    exact = faces['time_lower']+faces['time_upper']
    return dict(order=order, volume=float(volume.real), boundary=float(boundary.real),
                faces={k: float(v.real) for k, v in faces.items()},
                imaginary_residue=float(max(abs(volume.imag), abs(boundary.imag))),
                relative_error=float(abs(volume-boundary)/abs(volume)),
                exact_join=float(exact.real), frozen_initial_join=float(frozen),
                frozen_join_relative_error=float(abs(frozen-exact)/abs(exact)))


@lru_cache(maxsize=32)
def finite_part_moments(degree, j):
    if j not in (0, 1, 2) or degree < 0:
        raise ValueError('Require nonnegative degree and j=0,1,2')
    polynomials = [[1], [-1, 2]]
    for n in range(1, degree):
        old, current = polynomials[-2:]
        new = [0]*(len(current)+1)
        for k, c in enumerate(current):
            new[k] -= 2*c
            new[k+1] += 4*c
        for k, c in enumerate(old):
            new[k] -= c
        polynomials.append(new)
    return tuple(sum((Fraction(2*c, 2*k+1-2*j) for k, c in enumerate(p)), Fraction(0))
                 for p in polynomials[:degree+1])


def smooth_discontinuity_coefficients(z):
    return ((2*z**3+4*z*z-3*z-2)/(8*np.pi*(1+z)**2.5),
            -(z-2)*(2*z*z+1)/(8*np.pi*(1+z)**4.5),
            -(2*z**3+4*z*z-z-6)/(8*np.pi*(1+z)**2.5),
            (2*z**3+4*z*z-7*z+6)/(8*np.pi*(1+z)**3.5),
            (2*z**3+2*z*z-5*z+4)/(8*np.pi*(1+z)**3.5))


def angular_finite_part(z, angular, observation=OBSERVATION):
    t, rx, _ = observation
    k = np.sqrt(1-(rx*rx-1)*np.sinh(t)**2)
    chi = np.arccosh(max(1., z/k))
    theta = 2*np.pi*np.arange(angular)/angular
    r, y, _ = polar_point(chi, theta, observation)
    _, p, q, mixed, gx, gy = invariant_geometry((np.zeros_like(r), r, y), 0,
                                                observation, euclidean_cap=True)
    parallel = -mixed+ward.outer(p, q)/(1+z)
    inverse = 1/gy
    gradient = source_jet(0, r, y)[1]
    measure = np.sqrt(r*r-1)/k*2*np.pi/angular
    a1, a2, a3, a4, a5 = smooth_discontinuity_coefficients(z)
    output = np.zeros((3, 6))
    for index, (i, j) in enumerate(LEGS):
        pi, pj = parallel[..., i, :], parallel[..., j, :]
        xij = gx[i] if i == j else 0.
        yy = gy[..., :, None]*np.eye(3)
        pp = p[..., i]*p[..., j]
        t1, t2 = xij*yy, pp[..., None, None]*ward.outer(q, q)
        t3 = ward.outer(pi, pj)+ward.outer(pj, pi)
        t4 = xij*ward.outer(q, q)+pp[..., None, None]*yy
        t5 = p[..., j, None, None]*(ward.outer(pi, q)+ward.outer(q, pi)) \
             +p[..., i, None, None]*(ward.outer(pj, q)+ward.outer(q, pj))
        for power, tensor in enumerate((a1*t1+a3*t3, a4*t4+a5*t5, a2*t2)):
            density = np.sum(tensor[..., 0, :]*inverse[..., 0, None]*inverse*gradient, axis=-1)
            output[power, index] = np.sum(measure*density).real
    return output


def finite_part_join(degree, angular, observation=OBSERVATION):
    t, r, _ = observation
    causal_box(observation)
    if t < 0:
        raise ValueError('Finite-part coefficient convention currently requires T>0')
    k = np.sqrt(1-(r*r-1)*np.sinh(t)**2)
    length = 1-k
    nodes = np.cos(np.pi*np.arange(degree+1)/degree)
    values = np.array([angular_finite_part(1-length*(x+1)/2, angular, observation) for x in nodes])
    coefficients = np.polynomial.chebyshev.chebfit(nodes, values.reshape(degree+1, 18), degree).reshape(degree+1, 3, 6)
    moments = np.stack([[float(v) for v in finite_part_moments(degree, j)] for j in range(3)], axis=-1)
    pieces = np.sum(coefficients*moments[..., None], axis=0)*length**(.5-np.arange(3))[:, None]
    total = np.sum(pieces, axis=0)
    return dict(degree=degree, angular=angular, observation=list(observation),
                components=total.tolist(), pieces=pieces.tolist(), trace_relative_error=observation_trace(total, observation))


def small_time_controls():
    _, r, y = OBSERVATION
    h = source_hessian(0, r, y)[2].real
    n = r*r-1
    trace = n*h[1, 1]+h[2, 2]/(r*r)
    prediction = -n/2*np.array([h[1, 1]-trace/(2*n), h[1, 2], h[2, 2]-trace*r*r/2])
    rows = []
    for t in (.1, .05, .025):
        value = np.array(finite_part_join(24, 128, (t, r, y))['components'])[3:]/t**2
        rows.append(dict(time=t, spatial_join_over_time_squared=value.tolist(),
                         predicted=prediction.tolist(), relative_error=float(np.linalg.norm(value-prediction)/np.linalg.norm(prediction))))
    return rows


def hessian_controls():
    rows = []
    for t in (0., .08j, .2, -1.5j):
        r, y = 2.1, .2
        f, gradient, hessian = source_hessian(t, r, y)
        coords = [t, r, y]
        step = 1e-4
        partial = np.zeros((3, 3), complex)
        for axis in range(3):
            terms = []
            for delta in (-2, -1, 1, 2):
                shifted = coords.copy()
                shifted[axis] += delta*step
                terms.append(source_jet(*shifted)[1])
            partial[axis] = (terms[0]-8*terms[1]+8*terms[2]-terms[3])/(12*step)
        for (c, i, j), gamma in ward.connection(r).items():
            partial[i, j] -= gamma*gradient[c]
        partial -= np.diag(ward.metric(np.asarray(r)))*f
        trace = np.sum(np.diag(hessian)/ward.metric(np.asarray(r)))
        rows.append(dict(time=str(t), differentiated_relative_error=float(np.linalg.norm(hessian-partial)/np.linalg.norm(hessian)),
                         scalar_relative_error=float(abs(trace)/np.linalg.norm(hessian))))
    return rows


def run_task(task):
    name, arguments = task
    function = {'rectangle': rectangle_join, 'composite': composite_join,
                'polar': polar_join, 'cap': cap_ward}[name]
    return name, function(*arguments)


def make_report(workers):
    tasks = [('rectangle', (n, e)) for e in (.12, .08, .04) for n in (32, 64, 96)]
    tasks += [('composite', (n, e)) for e in (.12, .08, .04) for n in (16, 24, 36)]
    tasks += [('composite', (n, e)) for e in (.02, .01) for n in (36, 54, 80)]
    tasks += [('polar', (n, 2*n, e)) for e in (.04, .02, .01, .005) for n in (16, 24, 36)]
    tasks += [('polar', (n, 2*n, e)) for e in (.0025, .00125) for n in (48, 72, 108)]
    tasks += [('polar', (108, 216, e, .65, .95)) for e in (.0025, .00125)]
    tasks += [('cap', (n,)) for n in (16, 24, 36, 54)]
    groups = {name: [] for name in ('rectangle', 'composite', 'polar', 'cap')}
    with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
        for name, row in pool.map(run_task, tasks):
            groups[name].append(row)
    sources, kernels, charts = source_controls(), kernel_controls(), polar_controls()
    hessians = hessian_controls()
    finite = [finite_part_join(n, a) for n, a in ((12, 64), (20, 96), (32, 144), (32, 216))]
    small = small_time_controls()
    target = np.asarray(finite[-1]['components'])
    limit_rows = []
    for row in groups['polar']:
        if row['order'] in (36, 108):
            errors = {key: float(np.linalg.norm(np.asarray(row[key])-target)/np.linalg.norm(target))
                      for key in ('initial', 'endpoint')}
            limit_rows.append(dict(epsilon=row['epsilon'], inner=row['inner'], outer=row['outer'],
                                   relative_errors=errors,
                                   endpoint_absolute_error_over_epsilon=float(np.linalg.norm(np.asarray(row['endpoint'])-target)/row['epsilon'])))
    qualified = [groups['composite'][i:i+3] for i in (0, 3, 6, 9)]
    polar_grids = [groups['polar'][i:i+3] for i in (0, 3, 6, 9, 12, 15)]
    cap = groups['cap'][-1]
    gates = dict(
        source_plane_value=all(r['plane_value_relative_error'] < 1e-7 for r in sources),
        source_plane_gradient=all(r['plane_gradient_relative_error'] < 1e-7 for r in sources),
        source_gradient_differentiation=all(r['differentiated_gradient_relative_error'] < 1e-12 for r in sources),
        source_refinement=all(r['global96_relative_error'] < 1e-7 for r in sources),
        coarse_source_failure_retained=sources[-1]['global32_relative_error'] > 1e-7,
        complete_kernel_precision=all(r['relative_error'] < 1e-10 for r in kernels),
        kernel_trace=all(r['trace_relative_error'] < 1e-10 for r in kernels),
        polar_invariant=all(r['invariant_error'] < 1e-13 for r in charts),
        polar_jacobian=all(r['jacobian_relative_error'] < 1e-13 for r in charts),
        source_hessian_differentiation=all(r['differentiated_relative_error'] < 1e-8 for r in hessians),
        source_scalar_equation=all(r['scalar_relative_error'] < 1e-10 for r in hessians),
        causal_support_inside_box=all(a[0] > b[0] and a[1] < b[1] for a, b in zip(causal_box(), RECTANGLE)),
        qualified_rectangle_refinements=all(refinement(rows[-2], rows[-1], key) < 1e-5 for rows in qualified for key in ('initial', 'endpoint')),
        rectangle_small_regulator_failure_retained=refinement(groups['composite'][-2], groups['composite'][-1], 'endpoint') > 1e-5,
        polar_refinements=all(refinement(rows[-2], rows[-1], key) < 1e-5 for rows in polar_grids for key in ('initial', 'endpoint')),
        finite_part_degree_refinement=refinement(finite[1], finite[2], 'components') < 1e-6,
        finite_part_angular_refinement=refinement(finite[2], finite[3], 'components') < 1e-6,
        finite_part_trace=all(r['trace_relative_error'] < 1e-8 for r in finite),
        small_time_asymptotic=all(a['relative_error'] > b['relative_error'] for a, b in zip(small, small[1:])),
        actual_cap_ward=cap['relative_error'] < 1e-5,
        cap36_failure_retained=groups['cap'][2]['relative_error'] > 1e-5)
    paths = ['docs/holographic_bulk_join_protocol_20261004.md',
             'docs/holographic_bulk_join_argument_20261004.md',
             'docs/holographic_bulk_join_review_20261004.md',
             'scripts/holographic_bulk_join.py', 'tests/test_holographic_bulk_join.py',
             'scripts/holographic_bulk_ward.py', 'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_surface.py',
             'data/derived/holographic-bulk-exchange-v1/report.json',
             'data/derived/holographic-bulk-join-v1/report.json']
    return dict(schema='holographic-bulk-join-v2', provenance={p: sha(ROOT/p) for p in paths},
                revision='JSON-native metadata; v1 numerical gates passed but tuple/list replay failed; original inputs archived',
                primary_sources=exchange.sources(), sources=sources, kernels=kernels, polar_chart=charts, hessians=hessians,
                quadrature=groups, finite_part=finite, small_time=small, limit_comparisons=limit_rows,
                gates=gates, all_gates_pass=all(gates.values()),
                scope=dict(actual_source=True, finite_regulator_join=True,
                           isolated_pre_boundary_join=True, selected_causal_fold=False,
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
        verify_report(json.loads(OUT.read_text()), result)
        print('Actual join report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(result, handle, indent=2, sort_keys=True)
            handle.write('\n')
        print(OUT)
    print(json.dumps(result['gates'], indent=2))
    if not result['all_gates_pass']:
        raise SystemExit('A frozen join gate failed; report retained')


if __name__ == '__main__':
    main()
