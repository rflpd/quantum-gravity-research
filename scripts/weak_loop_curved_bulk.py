"""Curved one-coordinate action-Hessian/current Green identity.

Bulk pairings are obtained by differentiating the scalar invariant density,
not the implemented covariant potential. Euclidean off-shell calibration.
"""
import mpmath as mp
import numpy as np

from scripts import weak_loop_curved_current as current

jets = current.jets


def profiles(x):
    return (2+x+x*x/3, 1+x*x/7, 3-x/4+x*x/5, x+x**3/9)


def metric_mode(x):
    return 1+x*x/3+x**3/7


def photon_mode(x):
    return 2-x+x**3/5


def local_values(x):
    return [[mp.diff(lambda t: profiles(t)[i], x, d) for i in range(4)] for d in range(4)]


def primitive(values):
    result = {name: jets.zeros(rank) for name, rank in
              (('g', 2), ('g1', 3), ('g2', 4), ('a1', 2), ('a2', 3), ('a3', 4))}
    for i in range(3):
        result['g'][i, i] = values[0][i]
        result['g1'][i, i, 1] = values[1][i]
        result['g2'][i, i, 1, 1] = values[2][i]
    result['g'][3, 3] = mp.mpf(1)
    for d, name in enumerate(('a1', 'a2', 'a3'), 1):
        result[name][(2,)+(1,)*d] = values[d][3]
    return result


def tangent(x, metric):
    mode = metric_mode if metric else photon_mode
    value = {name: jets.zeros(rank) for name, rank in
             (('g', 2), ('g1', 3), ('g2', 4), ('a1', 2), ('a2', 3), ('a3', 4))}
    value['a0'] = np.array([mp.mpf(0)]*4, dtype=object)
    if metric:
        for d, name in enumerate(('g', 'g1', 'g2')):
            value[name][(0, 0)+(1,)*d] = mp.diff(mode, x, d)
    else:
        value['a0'][2] = mode(x)
        for d, name in enumerate(('a1', 'a2', 'a3'), 1):
            value[name][(2,)+(1,)*d] = mp.diff(mode, x, d)
    return value


def density(values):
    cov = jets.covariant_jet(primitive(values), '1')
    f, r, ric, d = (cov[name] for name in ('F', 'R', 'Ricci', 'D'))
    get = lambda expression, *args: np.asarray(jets.einsum(expression, *args)).item()
    # Direct Cbar invariants; no use of Z, K, Theta or SI boundary map.
    scalar = (-cov['scalar_R']*get('ab,ab->', f, f)/72
              +get('ab,ac,bc->', ric, f, f)/180
              +get('abcd,ab,cd->', r, f, f)/36
              -get('abc,abc->', d, d)/30)
    return cov['sqrtg']*scalar


def mixed_coefficient(x, metric_order, photon_order):
    values = local_values(x)
    def changed(epsilon, eta):
        v = [row.copy() for row in values]
        v[metric_order][0] += epsilon
        v[photon_order][3] += eta
        return density(v)
    return mp.diff(changed, (mp.mpf(0), mp.mpf(0)), (1, 1))


def bulk_pairings(x):
    # B(u,v)=sum C_ij u^(i) v^(j). Apply each formal Euler adjoint separately.
    photon = sum((-1)**j*mp.diff(
        lambda y: sum(mixed_coefficient(y, i, j)*mp.diff(metric_mode, y, i) for i in range(3)),
        x, j) for j in range(3))*photon_mode(x)
    metric = sum((-1)**i*mp.diff(
        lambda y: sum(mixed_coefficient(y, i, j)*mp.diff(photon_mode, y, j) for j in range(3)),
        x, i) for i in range(3))*metric_mode(x)
    return photon, metric


def omega(x, omit_volume=False):
    base = primitive(local_values(x))
    h, a = tangent(x, True), tangent(x, False)
    def theta(point, variation):
        value = current.potential_density(point, variation, True)[1]
        if omit_volume:
            value /= mp.sqrt(mp.det(mp.matrix(point['g'].tolist())))
        return value
    value = (mp.diff(lambda e: theta(current.shift(base, a, e), h), 0)
             -mp.diff(lambda e: theta(current.shift(base, h, e), a), 0))
    if omit_volume:
        value *= mp.sqrt(mp.det(mp.matrix(base['g'].tolist())))
    return value


def audit(x):
    photon, metric = bulk_pairings(x)
    divergence = mp.diff(omega, x)
    return {'omega': omega(x), 'divergence': divergence, 'photon_bulk': photon,
            'metric_bulk': metric, 'residual': divergence-photon+metric,
            'omission_residual': mp.diff(lambda y: omega(y, True), x)-photon+metric}
