"""Fixed-proper-time all-field metric potential and scalar-action control."""
import mpmath as mp
import numpy as np
from scripts import weak_loop_curved_bulk as background
from scripts import weak_loop_curved_current as geometry
from scripts import weak_loop_curvature as weak_curvature
from scripts import allfield_first_gradient as first
from scripts import allfield_second_derivative as second
from scripts import allfield_curvature as curvature

jets = first.jets


def values(x, scale):
    result = background.local_values(x)
    for row in result:
        row[3] *= scale
    return result


def metric_potential(primitive, tangent, time, step, order=12, omit_derivatives=False):
    cov, frame, gamma, f, t, _ = geometry.prepared(primitive)
    h_array = jets.transform(tangent['g'], frame)
    h = {i: h_array[i] for i in np.ndindex((4, 4))}
    dh_coordinate = (tangent['g1']-jets.einsum('kci,kj->ijc', gamma, tangent['g'])
                     -jets.einsum('kcj,ik->ijc', gamma, tangent['g']))
    dh_array = jets.transform(dh_coordinate, frame)
    dh = {(c, a, b): dh_array[a, b, c] for c, a, b in np.ndindex((4,)*3)}
    field = cov['F']
    p = first.coefficient(field, cov['D'], time, order)
    q = second.coefficient(field, time)
    z = curvature.coefficient(field, time)
    dq, dz = [], {}
    for d in range(4):
        direction = cov['D'][:, :, d]
        if omit_derivatives or not any(v != 0 for v in direction.flat):
            qprime, zprime = jets.zeros(4), jets.zeros(4)
        else:
            plus, minus = field+step*direction, field-step*direction
            qprime = (second.coefficient(plus, time)-second.coefficient(minus, time))/(2*step)
            zprime = (curvature.coefficient(plus, time)-curvature.coefficient(minus, time))/(2*step)
        dq.append(qprime)
        dz.update({(d,)+i: zprime[i] for i in np.ndindex((4,)*4)})
    s = {(c, a, b): p[a, b, c]-sum(dq[d][a, b, c, d] for d in range(4))
         for c, a, b in np.ndindex((4,)*3)}
    def connection(c, a, b):
        def dg(e, i, j):
            return (dh[i, e, j]+dh[j, e, i]-dh[e, i, j])/2
        return -sum(dg(e, c, a)*f[e, b]+dg(e, c, b)*f[a, e] for e in range(4))
    def raw(e, i, j):
        return (-2*sum(s[i, j, b]*f[e, b] for b in range(4))
                -sum(q[a, b, j, i]*t[e, a, b] for a, b in f)
                -2*sum(q[j, b, d, i]*t[d, e, b] for d, b in f))
    w = {(e, i, j): (raw(e, i, j)+raw(e, j, i))/2 for e, i, j in np.ndindex((4,)*3)}
    theta_c = [sum(q[a, b, d, m]*connection(d, a, b) for d, a, b in np.ndindex((4,)*3))
               +sum((w[k, m, j]-w[m, k, j]/2)*h[k, j] for k, j in f) for m in range(4)]
    theta_r = weak_curvature.potential(z, dz, h, dh)
    return cov['sqrtg']*(frame @ np.array([theta_c[m]+theta_r[m] for m in range(4)], dtype=object))


def density(v, time, order=12):
    jet = jets.covariant_jet(background.primitive(v), '1')
    return jets.renormalized_kernel(jet, jets.coefficients(jet), time, order)[0]


def canonical_metric_potential(x, scale, time):
    def momentum(y, derivative_order):
        base = values(y, scale)
        def changed(epsilon):
            v = [row.copy() for row in base]
            v[derivative_order][0] += epsilon
            return density(v, time)
        return mp.diff(changed, 0)
    return ((momentum(x, 1)-mp.diff(lambda y: momentum(y, 2), x))*background.metric_mode(x)
            +momentum(x, 2)*mp.diff(background.metric_mode, x))


def audit(scale_string):
    with mp.workdps(50):
        scale, x, time = mp.mpf(scale_string), mp.mpf('0.4'), mp.mpf('0.7')
        primitive = background.primitive(values(x, scale))
        tangent = background.tangent(x, True)
        canonical = canonical_metric_potential(x, scale, time)
        coarse = metric_potential(primitive, tangent, time, mp.mpf('1e-5'))[1]
        fine = metric_potential(primitive, tangent, time, mp.mpf('5e-6'))[1]
        omitted = metric_potential(primitive, tangent, time, mp.mpf('5e-6'), omit_derivatives=True)[1]
        denom = max(1, abs(canonical))
        return {'scale': scale_string, 'covariant': mp.nstr(fine, 35), 'canonical': mp.nstr(canonical, 35),
                'action_error': str(abs(fine-canonical)/denom), 'step_error': str(abs(fine-coarse)/denom),
                'omission_error': str(abs(omitted-canonical)/denom)}
