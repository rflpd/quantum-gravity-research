"""Off-shell mixed metric/photon Green identity for the weak-loop bracket.

Flat constant-F background; exponential jets, not physical propagating modes.
"""
from fractions import Fraction as F
from itertools import product

from scripts import weak_loop_boundary as boundary
from scripts import weak_loop_curvature as curvature


def jets(field, h, p, a, q, signature):
    n = range(4)
    f = {(i, j): q[i]*a[j]-q[j]*a[i] for i, j in product(n, repeat=2)}
    dh = {(c, i, j): p[c]*h[i, j] for c, i, j in product(n, repeat=3)}
    def gamma(e, c, i):
        return signature[e]*(dh[c, e, i]+dh[i, e, c]-dh[e, c, i])/2
    connection = {(c, i, j): -sum(gamma(e, c, i)*field[e, j]+gamma(e, c, j)*field[i, e]
                                 for e in n) for c, i, j in product(n, repeat=3)}
    r = {(i, j, k, l): (p[i]*p[l]*h[k, j]-p[i]*p[k]*h[j, l]
                         -p[j]*p[l]*h[k, i]+p[j]*p[k]*h[i, l])/2
         for i, j, k, l in product(n, repeat=4)}
    return f, dh, connection, r


def mixed_action(field, h, p, a, q, signature):
    """Coefficient of metric amplitude times A amplitude in sqrt(g) Cbar.

    Direct invariant expansion, independent of Z and K derivative helpers.
    """
    f, _, c, r = jets(field, h, p, a, q, signature)
    n, g = range(4), signature
    ric = {(j, l): sum(g[i]*r[i, j, i, l] for i in n) for j, l in product(n, repeat=2)}
    scalar = sum(g[i]*ric[i, i] for i in n)
    value = 2*curvature.ALPHA*scalar*sum(g[i]*g[j]*field[i, j]*f[i, j] for i, j in f)
    value += curvature.BETA*sum(g[i]*g[j]*g[k]*ric[i, j]
                               *(field[i, k]*f[j, k]+f[i, k]*field[j, k])
                               for i, j, k in product(n, repeat=3))
    value += curvature.GAMMA*sum(g[i]*g[j]*g[k]*g[l]*r[i, j, k, l]
                                *(field[i, j]*f[k, l]+f[i, j]*field[k, l]) for i, j, k, l in r)
    value -= sum(g[k]*g[i]*g[j]*q[k]*f[i, j]*c[k, i, j]
                 for k, i, j in product(n, repeat=3))/15
    return value


def mixed_current(field, h, p, a, q, signature, omit_curvature_gradient=False):
    """omega(h,a)=delta_a Theta(h)-delta_h Theta(a), without loop prefactor."""
    f, dh, c, r = jets(field, h, p, a, q, signature)
    n, g = range(4), signature
    plus = curvature.curvature_coefficient({i: field[i]+f[i] for i in field}, g)
    minus = curvature.curvature_coefficient({i: field[i]-f[i] for i in field}, g)
    z = {i: (plus[i]-minus[i])/2 for i in plus}
    dz = {(d,)+i: (0 if omit_curvature_gradient else q[d]*z[i]) for d in n for i in z}
    theta_r = curvature.potential(z, dz, h, dh)
    gradient = {(d, i, j): q[d]*f[i, j] for d, i, j in product(n, repeat=3)}
    theta_conn = boundary.connection_potential(field, gradient, h, dh, g, reduced=True)
    k = curvature.curvature_field_derivative(field, r, g)
    box = {(i, j): g[i]*g[j]*sum(g[d]*p[d]*c[d, i, j] for d in n) for i, j in field}
    theta_a = [2*sum((k[m, j]+box[m, j]/15)*a[j] for j in n)
               -sum(g[m]*g[i]*g[j]*c[m, i, j]*f[i, j] for i, j in field)/15 for m in n]
    return [theta_r[m]+theta_conn[m]-theta_a[m] for m in n]


def audit_case(field, h, p, a, q, signature, omit=False):
    omega = mixed_current(field, h, p, a, q, signature, omit)
    divergence = sum((p[m]+q[m])*omega[m] for m in range(4))
    # Formal adjoints transfer every derivative onto the other perturbation.
    photon_euler = mixed_action(field, h, p, a, tuple(-v for v in p), signature)
    metric_euler = mixed_action(field, h, tuple(-v for v in q), a, q, signature)
    return {'omega': omega, 'divergence': divergence, 'photon_euler': photon_euler,
            'metric_euler': metric_euler, 'residual': divergence-photon_euler+metric_euler}
