"""Complete separated-point Euclidean G2 contraction in Poincare coordinates."""
from functools import lru_cache
import mpmath as mp
import numpy as np
from holographic_bulk_global import closed_functions
from holographic_bulk_inverse import tensor_coefficients


@lru_cache(maxsize=8192)
def precise_coefficients(x):
    with mp.workdps(60):
        return tuple(float(v) for v in tensor_coefficients(mp.mpf(float(x))))


def coefficients(x):
    x = np.asarray(x, dtype=np.longdouble)
    if np.any(x <= 1) or not np.all(np.isfinite(x)):
        raise ValueError('Separated Euclidean points require x > 1.')
    root = np.sqrt(x*(x-1))
    g, gp, gpp = closed_functions()(x, root, np.log(np.sqrt(x)+np.sqrt(x-1)))
    d = x*(x-1)
    g1 = (d*d*gpp+4*d*(2*x-1)*gp+(12*d+1)*g)/3
    g3 = -(2*d*d*gpp/3+8*d*(2*x-1)*gp/3+(8*d+1)*g)/2
    g4 = -4*d/3*(d*gpp/4+(2*x-1)*gp+3*g)
    g5 = -(x-1)*(x*x*(x-1)*gpp/3+x*(8*x-5)*gp/3+(4*x-1)*g)
    result = np.stack((g1, 4*g5-3*g4, g3, g4, g5), axis=-1).astype(float)
    # Avoid large cancellations in the closed form near coincidence and infinity.
    flat = result.reshape(-1, 5)
    values = x.ravel()
    for i in np.flatnonzero((values < 1.01) | (values > 100)):
        flat[i] = precise_coefficients(values[i])
    return result


def contract(point, sources, tensor):
    """G_ab;cd T_cd, with NO source raising, volume measure or 16*pi factor."""
    z, x, y = np.asarray(point, float)
    sources, tensor = np.asarray(sources, float), np.asarray(tensor, float)
    s, sx, sy = sources.T
    if z <= 0 or np.any(s <= 0):
        raise ValueError('Positive radial coordinates required.')
    dx, dy = x-sx, y-sy
    rho = dx*dx+dy*dy
    u = 1+((z-s)**2+rho)/(2*z*s)
    if np.any(u <= 1):
        raise ValueError('Coincidence must be integrated, not point-evaluated.')
    sh = np.sqrt((u-1)*(u+1))
    cx = np.stack(((z*z-s*s-rho)/(2*z*z*s), dx/(z*s), dy/(z*s)), axis=-1)
    cy = np.stack(((s*s-z*z-rho)/(2*z*s*s), -dx/(z*s), -dy/(z*s)), axis=-1)
    mixed = np.zeros((len(s), 3, 3))
    mixed[:, 0, 0] = -(z*z+s*s-rho)/(2*z*z*s*s)
    mixed[:, 0, 1], mixed[:, 0, 2] = dx/(z*z*s), dy/(z*z*s)
    mixed[:, 1, 0], mixed[:, 2, 0] = -dx/(z*s*s), -dy/(z*s*s)
    mixed[:, 1, 1] = mixed[:, 2, 2] = -1/(z*s)
    parallel = -mixed+cx[:, :, None]*cy[:, None, :]/(1+u[:, None, None])
    nx, ny = cx/sh[:, None], cy/sh[:, None]
    g1, g2, g3, g4, g5 = coefficients((1+u)/2).T
    tr = np.trace(tensor, axis1=1, axis2=2)/s**2
    tny = np.einsum('nij,nj->ni', tensor, ny)
    nn = np.sum(ny*tny, axis=1)
    cross = np.einsum('nia,nab,njb->nij', parallel, tensor, parallel)
    pn = np.einsum('nij,nj->ni', parallel, tny)
    return ((g1*tr+g4*nn)[:, None, None]*np.eye(3)/z**2
            +(g2*nn+g4*tr)[:, None, None]*nx[:, :, None]*nx[:, None, :]
            +2*g3[:, None, None]*cross
            +2*g5[:, None, None]*(nx[:, :, None]*pn[:, None, :]+pn[:, :, None]*nx[:, None, :]))
