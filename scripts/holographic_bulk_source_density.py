"""Flat-coordinate scalar source and gradients, same measure as source_grid."""
import numpy as np


def ket_density(x, y):
    x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float))
    rp, rm = x*x+(y+1)**2, x*x+(y-1)**2
    valid = (rp > 0) & (rm > 0)
    s = np.full(x.shape, -1.)
    s[valid] = .5*np.log(rm[valid]/rp[valid])-.5
    use = valid & (s > 0) & (s < 2)
    J = np.zeros(x.shape)
    gx, gy = np.zeros(x.shape), np.zeros(x.shape)
    u, v, t, xx, yy = rp[use], rm[use], s[use], x[use], y[use]
    J[use] = np.sqrt(u*v)/(4*np.pi)*np.exp(-t-1/t-1/(2-t))
    log_slope = -1+1/t**2-1/(2-t)**2
    gx[use] = J[use]*(xx/u+xx/v+log_slope*(-xx/u+xx/v))
    gy[use] = J[use]*((yy+1)/u+(yy-1)/v
                          +log_slope*(-(yy+1)/u+(yy-1)/v))
    return J, gx, gy


def both_cap_density(x, y):
    lower = ket_density(x, y)
    upper = ket_density(x, -np.asarray(y))
    return lower[0]+upper[0], lower[1]+upper[1], lower[2]-upper[2]
