"""All-field EM radial potential on the declared one-coordinate background.

Fixed metric and proper time. Only H^{12} needed for delta A_y is evaluated.
"""
import mpmath as mp
import numpy as np
from scripts import allfield_metric_potential as metric
from scripts import allfield_matrix_response as response

jets, background, geometry = metric.jets, metric.background, metric.geometry


def em_potential(primitive, tangent, time, step, order=12):
    cov, frame, gamma, _, _, _ = geometry.prepared(primitive)
    f, d, h, r = (cov[key] for key in ('F', 'D', 'H', 'R'))
    q = metric.second.coefficient(f, time)
    p = metric.first.coefficient(f, d, time, order)
    direction = jets.zeros(2)
    direction[1, 2], direction[2, 1] = 1, -1
    cf12 = (response.projected_kernel(f+step*direction, d, h, r, time, order)
            -response.projected_kernel(f-step*direction, d, h, r, time, order))/(4*step)
    dq, divp = [], mp.mpc(0)
    for c in range(4):
        fc, dc = d[:, :, c], h[:, :, :, c]
        if any(v != 0 for v in fc.flat):
            dq.append((metric.second.coefficient(f+step*fc, time)
                       -metric.second.coefficient(f-step*fc, time))/(2*step))
        else:
            dq.append(jets.zeros(4))
        if any(v != 0 for v in fc.flat) or any(v != 0 for v in dc.flat):
            divp += (metric.first.coefficient(f+step*fc, d+step*dc, time, order)[1, 2, c]
                     -metric.first.coefficient(f-step*fc, d-step*dc, time, order)[1, 2, c])/(2*step)
    ddq, ordered_h_part = mp.mpc(0), mp.mpc(0)
    for c, e in np.ndindex((4, 4)):
        fc, fe = d[:, :, c], d[:, :, e]
        if any(v != 0 for v in fc.flat) and any(v != 0 for v in fe.flat):
            second_field = sum(sign_c*sign_e*metric.second.coefficient(
                f+step*(sign_c*fc+sign_e*fe), time)[1, 2, e, c]
                for sign_c in (-1, 1) for sign_e in (-1, 1))/(4*step**2)
            ddq += second_field
        # nabla_e nabla_c F_ab = H_abce. Do not symmetrize these slots.
        hc = h[:, :, c, e]
        if any(v != 0 for v in hc.flat):
            term = (metric.second.coefficient(f+step*hc, time)[1, 2, e, c]
                    -metric.second.coefficient(f-step*hc, time)[1, 2, e, c])/(2*step)
            ddq += term
            ordered_h_part += term
    displacement12 = cf12-divp+ddq
    da = frame.T @ tangent['a0']
    delta_f_coord = tangent['a1'].T-tangent['a1']
    delta_f = jets.transform(delta_f_coord, frame)
    delta_df = jets.transform(
        tangent['a2'].transpose(1, 0, 2)-tangent['a2']
        -jets.einsum('mki,mj->ijk', gamma, delta_f_coord)
        -jets.einsum('mkj,im->ijk', gamma, delta_f_coord), frame)
    value = 2*displacement12*da[2]
    value += sum((p[a, b, 1]-sum(dq[c][a, b, 1, c] for c in range(4)))*delta_f[a, b]
                 for a, b in np.ndindex((4, 4)))
    value += sum(q[a, b, e, 1]*delta_df[a, b, e] for a, b, e in np.ndindex((4,)*3))
    density_factor = cov['sqrtg']*frame[1, 1]
    return value*density_factor, (value-2*ordered_h_part*da[2])*density_factor


def canonical_em_potential(x, scale, time):
    def momentum(y, derivative_order):
        base = metric.values(y, scale)
        def changed(epsilon):
            values = [row.copy() for row in base]
            values[derivative_order][3] += epsilon
            return metric.density(values, time)
        return mp.diff(changed, 0)
    v = background.photon_mode
    # The raw kernel depends on A',A'',A''' through F,D,H.
    return ((momentum(x, 1)-mp.diff(lambda y: momentum(y, 2), x)
             +mp.diff(lambda y: momentum(y, 3), x, 2))*v(x)
            +(momentum(x, 2)-mp.diff(lambda y: momentum(y, 3), x))*mp.diff(v, x)
            +momentum(x, 3)*mp.diff(v, x, 2))


def audit(scale_string):
    with mp.workdps(50):
        x, scale, time = mp.mpf('0.4'), mp.mpf(scale_string), mp.mpf('0.7')
        primitive = background.primitive(metric.values(x, scale))
        tangent = background.tangent(x, False)
        canonical = canonical_em_potential(x, scale, time)
        coarse, _ = em_potential(primitive, tangent, time, mp.mpf('1e-4'))
        fine, omitted = em_potential(primitive, tangent, time, mp.mpf('5e-5'))
        denom = max(1, abs(canonical))
        return {'scale': scale_string, 'canonical': mp.nstr(canonical, 35), 'covariant': mp.nstr(fine, 35),
                'action_error': str(abs(fine-canonical)/denom), 'step_error': str(abs(fine-coarse)/denom),
                'ordered_H_omission_error': str(abs(omitted-canonical)/denom)}
