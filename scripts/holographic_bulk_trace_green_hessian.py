"""Noncoincident H3 kernel Hessian for the trace-subtracted Einstein source."""
import numpy as np
from holographic_bulk_trace_green import green_times_four_pi


def hessian_minus_metric(z, x, y, s, bx, by):
    """Return (nabla_a nabla_b-g_ab)(4pi G3), away from coincidence.

    No distributional contact term is represented by this pointwise formula.
    """
    dx, dy = x-np.asarray(bx), y-np.asarray(by)
    rho2 = dx*dx+dy*dy
    u = (z*z+s*s+rho2)/(2*z*s)
    v = np.sqrt(u*u-1)
    if np.any(v == 0):
        raise ValueError('Coincident Hessian needs distributional treatment.')
    kernel = green_times_four_pi(z, x, y, s, bx, by)
    log_prime = -2/v-u/v**2
    log_second = 2*u/v**3+(u*u+1)/v**4
    prime = kernel*log_prime
    second = kernel*(log_prime**2+log_second)
    du = np.stack(((z*z-s*s-rho2)/(2*s*z*z), dx/(z*s), dy/(z*s)))
    result = second*du[:, None]*du[None, :]
    for a in range(3):
        result[a, a] += (u*prime-kernel)/z**2
    return result
