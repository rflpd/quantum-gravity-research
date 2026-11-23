"""Actual-source two-dimensional Weyl contraction with declared references."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.fft import fft2, ifft2, fftfreq
from numpy.polynomial.legendre import leggauss

from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter
from entropy_remainder_bounds import ROOT, sha


def heat_variation(phases, sigma, p2, measure, order, ell=.16):
    a = ell**2/2
    nodes, weights = leggauss(order)
    result = np.zeros_like(phases)
    for node, weight in zip(nodes, weights):
        t = a*(node+1)/2
        evolved = phases*np.exp(-t*p2)
        field = ifft2(evolved).real/measure
        lap = ifft2(-p2*evolved).real/measure
        varied = -sigma*lap+ifft2(p2*fft2(sigma*field)).real
        result += a*weight/2*np.exp(-(a-t)*p2)*fft2(varied)
    return ifft2(result).real


def calculate(source=12, size=193, length=10., order=16, epsilon=.005, x_probe=True):
    d = length/size
    coords = np.arange(size)*d-length/2
    x, y = coords[:, None], coords[None, :]
    q = 2*np.pi*fftfreq(size, d)
    qx, qy = q[:, None], q[None, :]
    p2 = qx*qx+qy*qy
    p = np.sqrt(p2)
    sigma = np.exp(-(y*y+(x*x if x_probe else 0))/(2*.5**2))
    lapsigma = ((y*y+(x*x if x_probe else 0))/.5**4
                -(2 if x_probe else 1)/.5**2)*sigma
    chi = cap_filter(coords)[None, :]
    C = -np.pi*p*(2+epsilon*p)/(1+epsilon*p)**2
    R = np.pi*p/(1+epsilon*p)**3
    J = np.pi*epsilon*((epsilon*p)**2+4*epsilon*p+7)/(4*(1+epsilon*p)**4)
    bx, by, weights = source_grid(source, 2*source)
    heat = covariance = reference = 0.
    # Both caps contribute equally for these reflection-even probes.
    for start in range(0, len(weights), 8):
        sl = slice(start, start+8)
        phases = np.exp(-1j*((bx[sl,None,None]+length/2)*qx
                            +(-np.abs(by[sl,None,None])+length/2)*qy))
        f = chi*ifft2(phases*np.exp(-.16**2*p2/2)).real/d**2
        fh = fft2(f)
        tangent = chi*heat_variation(phases, sigma, p2, d**2, order)
        cf = ifft2(C*fh).real
        term = f*ifft2((R+p2*J)*fh).real
        for momentum in (qx, qy):
            term -= ifft2(1j*momentum*fh).real*ifft2(1j*momentum*J*fh).real
        w = weights[sl,None,None]*d**2
        heat += float(4*np.sum(w*tangent*cf))
        covariance += float(4*np.sum(w*sigma*term))
        reference += float(-4*(7*np.pi*epsilon/8)*np.sum(w*lapsigma*f*f))
    return dict(source=source, size=size, length=length, order=order,
                epsilon=epsilon, x_probe=x_probe, heat=heat,
                covariance=covariance, curvature_reference=reference,
                identity_W1=-(heat+covariance)/np.sqrt(2),
                curvature_W1=-(heat+covariance-reference)/np.sqrt(2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=int, default=12)
    parser.add_argument('--size', type=int, default=193)
    parser.add_argument('--length', type=float, default=10.)
    parser.add_argument('--order', type=int, default=16)
    parser.add_argument('--y-only', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = calculate(args.source, args.size, args.length, args.order,
                       x_probe=not args.y_only)
    paths = ['scripts/holographic_bulk_two_dimensional_probe.py',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'tests/test_holographic_bulk_two_dimensional_probe.py',
             'docs/holographic_bulk_two_dimensional_probe_protocol_20261014.md']
    result['provenance'] = {p: sha(ROOT/p) for p in paths}
    payload = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('x') as handle:
            handle.write(payload)
    print(payload)
