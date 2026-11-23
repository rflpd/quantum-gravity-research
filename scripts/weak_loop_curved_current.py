"""Euclidean covariant weak-loop potential on consistent coordinate jets.

Local off-shell audit only; not Lorentzian black-hole energy flux.
"""
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nled_jet_response as jets
from scripts import weak_loop_boundary as boundary
from scripts import weak_loop_curvature as curvature


def prepared(primitive):
    cov = jets.covariant_jet(primitive, '1')
    gm = mp.matrix(primitive['g'].tolist())
    inverse = jets.array(gm**-1)
    frame = jets.array(mp.cholesky(gm).T**-1)
    dg = primitive['g1']
    christoffel = jets.einsum('il,ljk->ijk', inverse,
                            dg.transpose(0, 2, 1)+dg-dg.transpose(2, 0, 1))/2
    f = {i: cov['F'][i] for i in np.ndindex((4, 4))}
    t = {(c, a, b): cov['D'][a, b, c] for c, a, b in np.ndindex((4,)*3)}
    r = {i: cov['R'][i] for i in np.ndindex((4,)*4)}
    return cov, frame, christoffel, f, t, r


def potential_density(primitive, tangent, reduced=True):
    cov, frame, connection, f, t, r = prepared(primitive)
    h_array = jets.transform(tangent['g'], frame)
    h = {i: h_array[i] for i in np.ndindex((4, 4))}
    dh_coordinate = (tangent['g1']-jets.einsum('kci,kj->ijc', connection, tangent['g'])
                     -jets.einsum('kcj,ik->ijc', connection, tangent['g']))
    dh_array = jets.transform(dh_coordinate, frame)
    dh = {(c, a, b): dh_array[a, b, c] for c, a, b in np.ndindex((4,)*3)}
    delta_a = frame.T @ tangent['a0']
    delta_f = jets.transform(tangent['a1'].T-tangent['a1'], frame)
    df_coordinate = (tangent['a2'].transpose(1, 0, 2)-tangent['a2']
                     -jets.einsum('mki,mj->ijk', connection, tangent['a1'].T-tangent['a1'])
                     -jets.einsum('mkj,im->ijk', connection, tangent['a1'].T-tangent['a1']))
    df = jets.transform(df_coordinate, frame)
    z = curvature.curvature_coefficient(f, (1,)*4)
    dz = {}
    for d in range(4):
        plus = curvature.curvature_coefficient({i: f[i]+t[(d,)+i] for i in f}, (1,)*4)
        minus = curvature.curvature_coefficient({i: f[i]-t[(d,)+i] for i in f}, (1,)*4)
        dz.update({(d,)+i: (plus[i]-minus[i])/2 for i in z})
    theta_r = curvature.potential(z, dz, h, dh)
    theta_c = boundary.connection_potential(f, t, h, dh, (1,)*4, reduced)
    k = curvature.curvature_field_derivative(f, r, (1,)*4)
    displacement = {i: k[i]+sum(cov['H'][i+(d, d)] for d in range(4))/15 for i in f}
    # S=P-div Q; SI and reduced representatives have the same H.
    s_factor = -mp.mpf(1)/15 if reduced else -mp.mpf(7)/180
    theta_a = [2*sum(displacement[m, b]*delta_a[b] for b in range(4))
               +s_factor*sum(t[m, a, b]*delta_f[a, b] for a, b in f)
               +(0 if reduced else sum(f[a, b]*df[a, b, m] for a, b in f)/36)
               for m in range(4)]
    vector = frame @ np.array([theta_r[m]+theta_c[m]+theta_a[m] for m in range(4)], dtype=object)
    return vector*cov['sqrtg']


def boundary_density(primitive):
    cov, frame, _, f, t, _ = prepared(primitive)
    vector = np.array([sum(f[a, b]*t[m, a, b] for a, b in f)/36 for m in range(4)], dtype=object)
    return cov['sqrtg']*(frame @ vector)


def shift(base, tangent, epsilon):
    return {name: value+epsilon*tangent[name] for name, value in base.items()}


def fixture():
    base = jets.rn_primitive('3/2', '1/2', '1/10')
    modes = jets.perturbations('3/2', '1/2')
    metric = {name: value.copy() for name, value in modes[2].items()}
    for name in ('g', 'g1', 'g2'):
        metric[name] += base[name]/5
    photon = {name: value.copy() for name, value in modes[1].items()}
    for mode in (metric, photon):
        mode['a0'] = np.array([mp.mpf(0)]*4, dtype=object)
    photon['a0'][3] = mp.mpf('2/7')
    return base, metric, photon


def mixed_current(base, metric, photon, step, reduced=True, omit_volume=False):
    def theta(point, tangent):
        value = potential_density(point, tangent, reduced)
        if omit_volume:
            value /= mp.sqrt(mp.det(mp.matrix(point['g'].tolist())))
        return value
    da_theta_h = (theta(shift(base, photon, step), metric)-theta(shift(base, photon, -step), metric))/(2*step)
    dh_theta_a = (theta(shift(base, metric, step), photon)-theta(shift(base, metric, -step), photon))/(2*step)
    value = da_theta_h-dh_theta_a
    if omit_volume:
        value *= mp.sqrt(mp.det(mp.matrix(base['g'].tolist())))
    return value
