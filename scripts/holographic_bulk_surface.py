#!/usr/bin/env python3
"""Bare descendant Einstein charge for the fixed compact source, not a diagram."""

import mpmath as mp
import numpy as np

import holographic_bulk_metric as prepared
from holographic_bulk_ward import connection, metric

GRIDS = ((24, 48, 64, 6), (40, 80, 96, 8), (64, 128, 128, 10))
SHELL = ((1.05, 2.5), (-2., 2.))


def source_data(y, ns, nphi):
    b, eta, weight = prepared.source_grid(ns, nphi)
    y = np.asarray(y)[..., None]
    a = prepared.BALL
    scale = a*a+b*b+eta*eta
    aa = np.cosh(y)*scale-2*a*b*np.sinh(y)
    ay = np.sinh(y)*scale-2*a*b*np.cosh(y)
    c = (b*b+eta*eta-a*a)/2-1j*a*eta
    return aa, ay, c, weight


def bifurcation_jets(y, ns=64, nphi=128):
    a, ay, c, weight = source_data(y, ns, nphi)
    factor = 24*prepared.BALL**3
    fpp = factor*np.sum(weight*(c*c).real/a**5, axis=-1)
    fpy = factor*np.sum(weight*c.real*ay/a**5, axis=-1)
    return fpp, fpy


def charge_density(y, ns=64, nphi=128):
    fpp, fpy = bifurcation_jets(y, ns, nphi)
    return -4.5*(fpp*fpp+fpy*fpy/4)


def quadrature(order, bounds):
    x, w = np.polynomial.legendre.leggauss(order)
    lo, hi = bounds
    return (lo+hi)/2+(hi-lo)*x/2, (hi-lo)*w/2


def charge_integral(ns, nphi, ny, limit):
    y, w = quadrature(ny, (-limit, limit))
    return float(np.dot(w, charge_density(y, ns, nphi)))


def scalar_jets(r, y, ns=64, nphi=128):
    r, y = np.broadcast_arrays(np.asarray(r), np.asarray(y))
    a, ay, c, weight = source_data(y, ns, nphi)
    rr = r[..., None]
    root = np.sqrt(rr*rr-1)
    b, e = 2*c.real, 2*c.imag
    d = rr*a+b*root
    dr, dy = a+b*rr/root, rr*ay
    drr, dry, dyy = -b/root**3, ay, rr*a
    factor = 2*prepared.BALL**3

    def average(values):
        return np.stack([factor*np.sum(weight*v, axis=-1) for v in values], axis=-1)

    def term(amp, ar, arr, n):
        v = d**(-n)
        vp, vpp = -n*d**(-n-1), n*(n+1)*d**(-n-2)
        return (amp*v, ar*v+amp*vp*dr, amp*vp*dy,
                arr*v+2*ar*vp*dr+amp*(vpp*dr*dr+vp*drr),
                ar*vp*dy+amp*(vpp*dr*dy+vp*dry),
                amp*(vpp*dy*dy+vp*dyy))

    f = average(term(1, 0, 0, 3))
    one = term(-12*e*e*(rr*rr-1), -24*e*e*rr, -24*e*e, 5)
    two = term(-3*b*root, -3*b*rr/root, 3*b/root**3, 4)
    tt = average([u+v for u, v in zip(one, two)])
    er, br = e*root, b*root
    fourth = factor*np.sum(weight*(360*er**4/d**7+360*er*er*br/d**6
                       +(36*br*br-48*er*er)/d**5-3*br/d**4), axis=-1)

    def third(di, dj, dk, dij, dik, djk, dijk):
        return -60*di*dj*dk/d**6+12*(dij*dk+dik*dj+djk*di)/d**5-3*dijk/d**4

    thirds = average((third(dr, dr, dr, drr, drr, drr, 3*b*rr/root**5),
                      third(dr, dr, dy, drr, dry, dry, 0),
                      third(dr, dy, dy, dry, dry, dyy, a),
                      third(dy, dy, dy, dyy, dyy, dyy, rr*ay)))
    return f, tt, fourth, thirds


def field_and_current(r, y, ns=64, nphi=128):
    r, y = np.broadcast_arrays(np.asarray(r), np.asarray(y))
    f, t, u, thirds = scalar_jets(r, y, ns, nphi)
    fv, fr, fy, frr, fry, fyy = np.moveaxis(f, -1, 0)
    tv, tr, ty, trr, try_, tyy = np.moveaxis(t, -1, 0)
    frrr, frry, fryy, fyyy = np.moveaxis(thirds, -1, 0)
    rr = r*r-1

    def hessian(jet, time2):
        v, vr, vy, vrr, vry, vyy = np.moveaxis(jet, -1, 0)
        result = np.zeros(r.shape+(3, 3))
        result[..., 0, 0] = time2-r*rr*vr+rr*v
        result[..., 1, 1] = vrr+r/rr*vr-v/rr
        result[..., 2, 2] = vyy+r*rr*vr-r*r*v
        result[..., 1, 2] = result[..., 2, 1] = vry-vy/r
        return result

    a = hessian(f, tv)
    at = np.zeros_like(a)
    at[..., 0, 1] = at[..., 1, 0] = tr-r/rr*tv
    at[..., 0, 2] = at[..., 2, 0] = ty
    ar, ay = np.zeros_like(a), np.zeros_like(a)
    ar[..., 0, 0] = tr-2*r*r*fr-r*rr*frr+2*r*fv
    ar[..., 1, 1] = frrr+r/rr*frr-2*r*r/rr**2*fr+2*r/rr**2*fv
    ar[..., 2, 2] = fryy+(2*r*r-1)*fr+r*rr*frr-2*r*fv
    ar[..., 1, 2] = ar[..., 2, 1] = frry-fry/r+fy/r**2
    ay[..., 0, 0] = ty-r*rr*fry+rr*fy
    ay[..., 1, 1] = frry+r/rr*fry-fy/rr
    ay[..., 2, 2] = fyyy+r*rr*fry-r*r*fy
    ay[..., 1, 2] = ay[..., 2, 1] = fryy-fyy/r
    b = 2*np.pi*at
    bt = 2*np.pi*hessian(t, u)
    br, by = np.zeros_like(b), np.zeros_like(b)
    br[..., 0, 1] = br[..., 1, 0] = 2*np.pi*(trr+(r*r+1)/rr**2*tv-r/rr*tr)
    br[..., 0, 2] = br[..., 2, 0] = 2*np.pi*try_
    by[..., 0, 1] = by[..., 1, 0] = 2*np.pi*(try_-r/rr*ty)
    by[..., 0, 2] = by[..., 2, 0] = 2*np.pi*tyy

    def covariant(tensor, derivatives):
        answer = np.stack(derivatives, axis=-3)
        for (e, d, i), value in connection(r).items():
            for j in range(3):
                answer[..., d, i, j] -= value*tensor[..., e, j]
                answer[..., d, j, i] -= value*tensor[..., j, e]
        return answer

    da, db = covariant(a, (at, ar, ay)), covariant(b, (bt, br, by))
    inv = 1/metric(r)

    def p(tensor, derivative):
        return sum(inv[..., 0]*inv[..., i]*inv[..., j]*(
            tensor[..., i, j]*derivative[..., j, 0, i]
            -tensor[..., i, j]*derivative[..., 0, i, j]/2
            -tensor[..., 0, i]*derivative[..., i, j, j]/2
            -tensor[..., i, i]*derivative[..., j, 0, j]/2
            +tensor[..., i, i]*derivative[..., 0, j, j]/2)
            for i in range(3) for j in range(3))

    full = p(a, db)-p(b, da)
    raw = sum(inv[..., 0]*inv[..., i]*inv[..., j]*(a[..., i, j]*db[..., 0, i, j]
              -b[..., i, j]*da[..., 0, i, j]) for i in range(3) for j in range(3))
    au = a*inv[..., :, None]*inv[..., None, :]
    bu = b*inv[..., :, None]*inv[..., None, :]
    s = np.einsum('...af,...bf->...ab', au, b*inv[..., :, None]) \
        -np.einsum('...af,...bf->...ab', bu, a*inv[..., :, None])
    chi_y = -4.5*r/(32*np.pi)*s[..., 0, 1]
    chi_r = 4.5*r/(32*np.pi)*s[..., 0, 2]
    return dict(density=4.5*r/(16*np.pi)*full, chi_y=chi_y, chi_r=chi_r,
                codazzi_current_error=np.abs(full-raw/2)/np.maximum(np.abs(full), 1e-30),
                scalar_error=np.abs(-tv/rr+rr*frr+(3*r-1/r)*fr+fyy/r**2-3*fv),
                scalar_time_error=np.abs(-u/rr+rr*trr+(3*r-1/r)*tr+tyy/r**2-3*tv))


def shell_integral(order):
    rn, rw = quadrature(order, SHELL[0])
    yn, yw = quadrature(order, SHELL[1])
    volume, transverse, max_error = 0., 0., 0.
    for r, weight in zip(rn, rw):
        values = field_and_current(r, yn)
        volume += weight*np.dot(yw, values['density'])
        max_error = max(max_error, float(np.max(values['codazzi_current_error'])))
        side = field_and_current(r, np.array(SHELL[1]))['chi_r']
        transverse += weight*(side[0]-side[1])
    inner = -np.dot(yw, field_and_current(SHELL[0][0], yn)['chi_y'])
    outer = np.dot(yw, field_and_current(SHELL[0][1], yn)['chi_y'])
    boundary = inner+outer+transverse
    return dict(order=order, volume=float(volume), inner=float(inner), outer=float(outer),
                transverse=float(transverse), boundary=float(boundary),
                relative_error=float(abs(volume-boundary)/abs(volume)),
                max_codazzi_current_relative_error=max_error)


def source_jet_controls():
    rows = []
    b, eta, weights = prepared.source_grid(24, 48)
    with mp.workdps(40):
        a = mp.mpf(prepared.BALL)
        data = [(mp.mpf(bb), mp.mpf(ee), mp.mpf(w)) for bb, ee, w in zip(b, eta, weights)]

        def source(p, m, y):
            answer = 0
            for bb, ee, w in data:
                aa = mp.cosh(y)*(a*a+bb*bb+ee*ee)-2*a*bb*mp.sinh(y)
                c = (bb*bb+ee*ee-a*a)/2-1j*a*ee
                answer += w*a**3/(mp.sqrt(1+p*m)*aa+p*c+m*mp.conj(c))**3
            return 2*mp.re(answer)

        for y in (0., .5, 1.):
            yy = mp.mpf(y)
            fpp = mp.diff(lambda p: source(p, 0, yy), mp.mpf(0), 2)
            fmm = mp.diff(lambda m: source(0, m, yy), mp.mpf(0), 2)
            fpy = mp.diff(lambda y: mp.diff(lambda p: source(p, 0, y), mp.mpf(0)), yy)
            fmy = mp.diff(lambda y: mp.diff(lambda m: source(0, m, y), mp.mpf(0)), yy)
            actual = bifurcation_jets(y, 24, 48)
            expected = np.array([float(fpp), float(fpy)])
            rows.append(dict(y=y, fpp=float(fpp), fpy=float(fpy),
                             relative_error=float(np.linalg.norm(np.array(actual)-expected)/np.linalg.norm(expected)),
                             reflection_error=float(max(abs(fpp-fmm), abs(fpy-fmy)))))
    return rows


def controls():
    grids = [dict(grid=list(grid), increasing_y_charge_over_G=charge_integral(*grid)) for grid in GRIDS]
    tails = [dict(limit=limit, increasing_y_charge_over_G=charge_integral(64, 128, 128, limit))
             for limit in (6, 8, 10)]
    shells = [shell_integral(n) for n in (16, 24, 36)]
    local = field_and_current(np.array([1.15, 1.8, 2.3]), np.array([.3, -.5, .8]))
    y = np.array([0., .5, 1.])
    target = charge_density(y)
    inner, outer = [], []
    for delta in (1e-2, 1e-4, 1e-6):
        value = field_and_current(1+delta, y)['chi_y']
        inner.append(dict(delta=delta, values=value.tolist(),
                          relative_error=float(np.linalg.norm(value-target)/np.linalg.norm(target))))
    for r in (8., 16., 32.):
        value = field_and_current(r, y)['chi_y']
        outer.append(dict(r=r, values=value.tolist(),
                          relative_norm=float(np.linalg.norm(value)/np.linalg.norm(target))))
    return dict(source_jets=source_jet_controls(), charge_grids=grids, tails=tails, shells=shells,
                inner_limit=inner, outer_decay=outer,
                scalar_equation_max_error=float(np.max(local['scalar_error'])),
                time_scalar_equation_max_error=float(np.max(local['scalar_time_error'])),
                charge_last_relative_change=abs(grids[-1]['increasing_y_charge_over_G']
                    /grids[-2]['increasing_y_charge_over_G']-1))
