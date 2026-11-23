#!/usr/bin/env python3
"""Actual-source n=2 FM3 quadrature diagnostic, not a certified sign bound."""
import argparse
import ast
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import expit

ROOT = Path(__file__).resolve().parents[1]
A = np.tan(np.pi/8)
GAP = np.tanh(.25)
RADIUS = .4
ELL = .16
INPUTS = ['scripts/holographic_bulk_collar_smear_transport.py',
          'scripts/holographic_bulk_heat_preparation.py',
          'scripts/holographic_bulk_metric.py',
          'docs/holographic_bulk_fold_metric_dual_review_20261030.md',
          'scripts/holographic_bulk_n2_coefficient.py']


def actual_definition(path, name, env):
    tree = ast.parse((ROOT/path).read_text())
    nodes = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))
             and n.name == name]
    if len(nodes) != 1:
        raise ValueError((path, name))
    exec(compile(ast.Module(body=nodes, type_ignores=[]), path, 'exec'), env)
    return env[name]


def definitions():
    env = dict(np=np, leggauss=leggauss, expit=expit, lru_cache=lru_cache, GAP=GAP)
    return (actual_definition(INPUTS[0], 'CollarWeight', env),
            actual_definition(INPUTS[1], 'cap_filter', env),
            actual_definition(INPUTS[2], '_source_grid', env))


def forward(r, x, y, direction=None):
    """Infinity-normalized original-cell n=2 map, separately on both banks."""
    zeta = np.asarray(x)+1j*np.asarray(y)
    root = np.sqrt(zeta-A)*np.sqrt(zeta+A)
    h = (zeta+root)/2
    hp = (1+zeta/root)/2
    hpp = -A*A/(2*root**3)
    b = hpp/hp
    height_den = 1+np.asarray(r)**2*abs(b)**2/4
    u = r*abs(hp)/height_den
    w = h-r*r*hp*b.conjugate()/(2*height_den)
    point = np.stack(np.broadcast_arrays(u, w.real, w.imag), axis=-1)
    if direction is None:
        return point
    bp = 3*A*A*zeta/(2*root**5*hp)-b*b
    db = bp*direction
    dden = r*r*np.real(b.conjugate()*db)/2
    du = u*(np.real(b*direction)-dden/height_den)
    dw = hp*direction-r*r/(2*height_den)*(hpp*direction*b.conjugate()
         +hp*db.conjugate()-hp*b.conjugate()*dden/height_den)
    return point, np.stack(np.broadcast_arrays(du, dw.real, dw.imag), axis=-1)


def green_direction(first, direction, second):
    """Derivative of the physical scalar G, with its sqrt(U U') factors."""
    diff = first-second
    image = diff.copy()
    image[..., 0] = first[0]+second[..., 0]
    d = np.linalg.norm(diff, axis=-1)
    dr = np.linalg.norm(image, axis=-1)
    if np.any(d == 0):
        raise ValueError('Quadrature hit exact Green singularity; no softening permitted')
    dd = diff@direction/d
    ddr = image@direction/dr
    value = (first[0]*second[..., 0])**1.5/(np.pi*d*dr*(d+dr))
    return value*(1.5*direction[0]/first[0]-dd/d-ddr/dr-(dd+ddr)/(d+dr))


def interval(lo, hi, order):
    q, w = leggauss(order)
    return lo+(q+1)*(hi-lo)/2, w*(hi-lo)/2


def extended_grid(edges, order, tail_scale):
    """Finite panels plus rational tails: no finite Gaussian tail cutoff."""
    points, weights = [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        if np.isfinite(lo) and np.isfinite(hi):
            x, w = interval(lo, hi, order)
        else:
            t, w = interval(0, 1, order)
            offset = tail_scale*t/(1-t)
            x = hi-offset if not np.isfinite(lo) else lo+offset
            w = w*tail_scale/(1-t)**2
        points.append(x)
        weights.append(w)
    return np.concatenate(points), np.concatenate(weights)


def calculate(center_order=12, plane_order=10, radial_order=12, outer_order=20, tail_scale=.4):
    start = time.monotonic()
    Weight, cap, centers = definitions()
    radial = Weight(.04, RADIUS, 36)
    y0 = .13
    x0 = float(np.sqrt(A*A-y0*y0))
    r0 = 4*y0/np.sqrt(3)
    direction = A*A-(x0+1j*y0)**2
    bx, ket_y, cw = centers(center_order, 2*center_order)
    by = -ket_y
    external_cap = float(cap(y0, +1))
    # Scale out only the tiny, fixed external cap, then restore it exactly.
    external_heat = np.exp(-((x0-bx)**2+(y0-by)**2)/(2*ELL**2))/(2*np.pi*ELL**2)
    center_weights = cw*external_heat
    x, wx = extended_grid([-np.inf, -1., -.3, 0., .2, .4, .6, 1., np.inf], plane_order, tail_scale)
    y, wy = extended_grid([GAP/2, GAP, .4, .7, 1.2, 2., np.inf], plane_order, tail_scale)
    xx, yy = np.meshgrid(x, y, indexing='ij')
    xx, yy = xx.ravel(), yy.ravel()
    plane_measure = (wx[:, None]*wy[None, :]).ravel()
    kernel = np.empty_like(xx)
    for lo in range(0, len(xx), 512):
        sl = slice(lo, lo+512)
        heat = np.exp(-((xx[sl, None]-bx)**2+(yy[sl, None]-by)**2)/(2*ELL**2))/(2*np.pi*ELL**2)
        kernel[sl] = (heat@center_weights)*cap(yy[sl], +1)
    source_r, source_wr = extended_grid([0., .04, .1, .2, r0, RADIUS], radial_order, tail_scale)
    density_r = np.sqrt(2*np.pi)*(-radial.base(source_r)[1])/np.sqrt(source_r)*source_wr
    points = forward(source_r[:, None], xx[None, :], yy[None, :]).reshape(-1, 3)
    masses = (density_r[:, None]*(kernel*plane_measure)[None, :]).ravel()
    outer_r, outer_w = interval(r0, RADIUS, outer_order)
    outer_density = np.sqrt(2*np.pi)*(-radial.base(outer_r)[1])/np.sqrt(outer_r)*outer_w
    samples = []
    for r in outer_r:
        point, tangent = forward(r, x0, y0, direction)
        samples.append(float(green_direction(point, tangent, points)@masses))
    unscaled = float(outer_density@np.asarray(samples))
    point0, null = forward(r0, x0, y0, direction)
    kappas = []
    for step in (2e-5, 1e-5):
        plus = forward(r0*np.exp(step), x0, y0, direction)[1]
        minus = forward(r0*np.exp(-step), x0, y0, direction)[1]
        kappas.append(float(np.linalg.norm((plus-minus)/(2*step))/point0[0]))
    return dict(config=dict(center_order=center_order, plane_order=plane_order,
        radial_order=radial_order, outer_order=outer_order, tail_scale=tail_scale),
        witness=dict(x=x0, y=y0, r=r0, external_cap=external_cap,
                     target=point0.tolist(), null_vector_norm=float(np.linalg.norm(null)),
                     jacobi_normalization=kappas),
        unnormalized_integral=external_cap*unscaled,
        external_cap_divided_integral=unscaled,
        normal_coefficient=float(np.sqrt(2)*external_cap*unscaled/kappas[-1]),
        outer_samples=samples, outer_r=outer_r.tolist(),
        quadrature_points=len(points), elapsed_seconds=time.monotonic()-start,
        finite_gaussian_tail_cutoff=False,
        scope='Original positive-bank same-center FM3 quadrature on entire label domain via rational tails. No certified sign/error bound; other coincident critical-image branches are not summed here.',
        input_sha256={p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--center', type=int, default=12)
    parser.add_argument('--plane', type=int, default=10)
    parser.add_argument('--radial', type=int, default=12)
    parser.add_argument('--outer', type=int, default=20)
    parser.add_argument('--tail-scale', type=float, default=.4)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    out = ROOT/args.output
    if out.exists():
        raise SystemExit('Refusing report overwrite')
    result = calculate(args.center, args.plane, args.radial, args.outer, args.tail_scale)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open('x') as handle:
        json.dump(result, handle, indent=2, sort_keys=True)
        handle.write('\n')
    print(json.dumps({k: result[k] for k in ['config', 'normal_coefficient',
        'external_cap_divided_integral', 'quadrature_points', 'elapsed_seconds']}, indent=2))
