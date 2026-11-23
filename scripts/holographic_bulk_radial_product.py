#!/usr/bin/env python3
"""Integrate the radial min/max kernel against saved polynomial interpolants."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import time

for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
             'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS'):
    os.environ.setdefault(name, '1')

import numpy as np
from numpy.polynomial.legendre import Legendre, leggauss, legvander
from scipy.integrate import quad
from scipy.special import expit
from holographic_json_records import write

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'data/derived'
ORIGINAL = BASE / 'holographic-bulk-mean-rectangular-window-rect-v2'
CONTROL = BASE / 'holographic-bulk-radial-product-controls-v1'
OUTPUT = BASE / 'holographic-bulk-radial-product-window-v1'
PANELS = np.array([0., .04, .1, .2, .4, .8, 1.6, 3.2, 4.])
KAPPA = 8 * math.pi


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for data in iter(lambda: stream.read(8 * 1024 * 1024), b''):
            h.update(data)
    return h.hexdigest()


def inputs():
    return {p: sha(ROOT / p) for p in (
        'scripts/holographic_bulk_radial_product.py',
        'docs/holographic_bulk_radial_product_protocol_20261024.md',
        'scripts/holographic_bulk_mean_rectangular.py',
        'docs/holographic_bulk_mean_quadrature_review_20261024.md')}


def verify(record, base=ROOT):
    return all((base / p).is_file() and sha(base / p) == h for p, h in record.items())


def rel(a, b):
    return float(np.linalg.norm(np.asarray(a) - b)
                 / max(np.linalg.norm(a), np.linalg.norm(b), 1e-30))


def rule(n, order=48):
    """M includes both radial integration measures; no nodal weights outside."""
    x, w = leggauss(n)
    q, qw = leggauss(order)
    coeff = legvander(x, n - 1).T * (2 * np.arange(n) + 1)[:, None] * w[None, :] / 2
    values = legvander(q, n - 1) @ coeff
    N = n * (len(PANELS) - 1)
    matrix = np.zeros((N, N))
    zs, ws, moments, inverse_moments = [], [], [], []
    moment_errors = []
    for panel, (a, b) in enumerate(zip(PANELS[:-1], PANELS[1:])):
        half, mid = (b - a) / 2, (a + b) / 2
        t, tw = mid + half * q, half * qw
        z, weights = mid + half * x, half * w
        primitive = []
        for i in range(n):
            integral = (Legendre(coeff[:, i]) * Legendre([mid, half])).integ() * half
            primitive.append(integral(q) - integral(-1))
        F = np.array(primitive).T
        triangular = values.T @ ((tw / t)[:, None] * F)
        sl = slice(panel * n, (panel + 1) * n)
        matrix[sl, sl] = triangular + triangular.T
        u = (tw * t) @ values
        # The first panel is never a higher disjoint panel: no divergent
        # integral ell_i(t)/t is needed or assigned there.
        v = (tw / t) @ values if a > 0 else None
        moment_errors.append(rel(u, weights * z))
        zs.extend(z); ws.extend(weights); moments.append(u); inverse_moments.append(v)
    for lower in range(len(moments)):
        for higher in range(lower + 1, len(moments)):
            lo = slice(lower * n, (lower + 1) * n)
            hi = slice(higher * n, (higher + 1) * n)
            block = np.outer(moments[lower], inverse_moments[higher])
            matrix[lo, hi] = block
            matrix[hi, lo] = block.T
    return np.array(zs), np.array(ws), matrix, max(moment_errors)


def control():
    start = time.monotonic(); before = inputs()
    CONTROL.mkdir(exist_ok=False)
    rows = []
    # This independent adaptive reference integrates the two oriented
    # triangles directly, without interpolants or the M construction.
    a, b, Z = 1.3, .7, PANELS[-1]
    def triangle(alpha, beta):
        return quad(lambda t: math.exp(-beta*t) * quad(
            lambda z: z*z*math.exp(-alpha*z), 0, t,
            epsabs=1e-13, epsrel=1e-13)[0], 0, Z,
            epsabs=1e-12, epsrel=1e-12)[0]
    smooth_reference = triangle(a, b) + triangle(b, a)
    for n in (8, 12):
        z, w, matrix, moment = rule(n)
        other = rule(n, 32)[2]
        simple = w[:, None] * w[None, :] * np.minimum(z[:, None], z[None, :]) / np.maximum(z[:, None], z[None, :])
        powers = []
        for r, s in ((0, 0), (0, 1), (1, 1), (2, 3), (7, 6)):
            exact = Z**(r+s+2)/(r+s+2)*(1/(r+2)+1/(s+2))
            actual = z**r @ matrix @ z**s
            powers.append({'r':r, 's':s, 'expected':exact,
                           'measured':float(actual), 'relative_error':rel(actual,exact),
                           'sampled_rule_relative_error':rel(z**r @ simple @ z**s,exact)})
        f, g = z*np.exp(-a*z), z*np.exp(-b*z)
        eigenvalues = np.linalg.eigvalsh(matrix)
        rows.append({'radial_order':n, 'polynomials':powers,
                     'symmetry':rel(matrix,matrix.T), 'moment_identity':moment,
                     'construction_32_48':rel(matrix,other),
                     'min_eigenvalue':float(eigenvalues[0]),
                     'matrix_norm':float(np.linalg.norm(matrix)),
                     'smooth_reference':smooth_reference,
                     'smooth_product':float(f@matrix@g),
                     'smooth_product_error':rel(f@matrix@g,smooth_reference),
                     'smooth_sampled_error':rel(f@simple@g,smooth_reference)})
    gates = {
        'polynomial_controls':all(p['relative_error'] < 5e-12 for r in rows for p in r['polynomials']),
        'symmetry':all(r['symmetry'] < 1e-12 for r in rows),
        'moments_unchanged':all(r['moment_identity'] < 1e-12 for r in rows),
        'matrix_construction':all(r['construction_32_48'] < 1e-11 for r in rows),
        'scalar_positive_semidefinite':all(r['min_eigenvalue'] >= -1e-12*r['matrix_norm'] for r in rows),
        'smooth_control':all(r['smooth_product_error'] < 5e-10 for r in rows),
        'inputs_unchanged':verify(before)}
    report={'inputs':before,'rows':rows,'gates':gates,'all_pass':all(gates.values()),
            'seconds':time.monotonic()-start,'scope':'Radial interpolant quadrature controls only'}
    write(CONTROL/'report.json',report)
    print(json.dumps(report),flush=True)
    if not report['all_pass']: raise SystemExit(1)


def process():
    start=time.monotonic(); before=inputs()
    control_path=CONTROL/'report.json'
    c=json.loads(control_path.read_text())
    if not c['all_pass'] or c['inputs']!=before: raise RuntimeError('Unchanged passed controls required')
    original_path=ORIGINAL/'report.json'
    d=json.loads(original_path.read_text())
    if not d['all_pass'] or not verify(d['inputs']) or not verify(d['artifacts'],ORIGINAL):
        raise RuntimeError('Unchanged passed original run and artifact hashes required')
    before[str(control_path.relative_to(ROOT))]=sha(control_path)
    before[str(original_path.relative_to(ROOT))]=sha(original_path)
    before.update({str((ORIGINAL/p).relative_to(ROOT)):h for p,h in d['artifacts'].items()})
    OUTPUT.mkdir(exist_ok=False)
    rows=[]
    for old in d['rows']:
        length,n=old['scalar_period'],old['radial_order']
        with np.load(ORIGINAL/f'stress-L{length}-n{n}.npz',allow_pickle=False) as saved:
            A=saved['ket']; z0=saved['z']; w0=saved['w']
            x,y=saved['coords_x'],saved['coords_y']; hx,hy=float(saved['hx']),float(saved['hy'])
        z,w,M,moment=rule(n)
        if not np.allclose(z,z0,rtol=0,atol=1e-14) or not np.allclose(w,w0,rtol=0,atol=1e-14):
            raise ValueError('Saved radial grid differs')
        radius=np.hypot(x[:,None],y[None,:]); t=(radius-4)/2
        safe=np.where((t>0)&(t<1),t,.5)
        mask=np.where(t<=0,1.,np.where(t>=1,0.,expit(1/safe-1/(1-safe))))
        A*=mask
        # P reflection(A): swap xx/yy and negate xy twice.
        PB=A[:,[2,1,0],:,::-1].copy()
        integrated=(M @ PB.reshape(len(z),-1)).reshape(A.shape)
        per_component=np.einsum('icxy,icxy->c',A,integrated,optimize=True)
        radial=-KAPPA*hx*hy*float(per_component @ np.array([1.,2.,1.]))
        row={'scalar_period':length,'radial_order':n,'original_radial':old['radial'],
             'product_radial':radial,'radial_change':radial-old['radial'],
             'boundary':old['boundary'],'original_completed':old['completed'],
             'product_completed':{L:radial+b['real'] for L,b in old['boundary'].items()},
             'moment_identity':moment}
        rows.append(row);write(OUTPUT/f'case-L{length}-n{n}.json',row)
        print(json.dumps(row),flush=True)
        del A,PB,integrated
    comparisons=[]
    for length in (32,48):
        a,b=[r for r in rows if r['scalar_period']==length]
        comparisons.append({'axis':'radial_order','scalar_period':length,
            'original_absolute_difference':b['original_completed']['64']-a['original_completed']['64'],
            'product_absolute_difference':b['product_completed']['64']-a['product_completed']['64'],
            'product_relative_difference':rel(a['product_completed']['64'],b['product_completed']['64'])})
    for n in (8,12):
        a,b=[r for r in rows if r['radial_order']==n]
        comparisons.append({'axis':'scalar_period','radial_order':n,
            'product_absolute_difference':b['product_completed']['64']-a['product_completed']['64'],
            'product_relative_difference':rel(a['product_completed']['64'],b['product_completed']['64'])})
    gates={'all_cases_finite':all(np.isfinite(v) for r in rows for v in r['product_completed'].values()),
           'unchanged_moment_identity':all(r['moment_identity']<1e-12 for r in rows),
           'inputs_unchanged':verify(before)}
    report={'inputs':before,'rows':rows,'comparisons':comparisons,'gates':gates,
            'all_pass':all(gates.values()),'seconds':time.monotonic()-start,
            'artifacts':{p.name:sha(p) for p in sorted(OUTPUT.iterdir()) if p.is_file()},
            'scope':'Same finite-window target on radial polynomial interpolants',
            'full_continuum_response_certified':False,'entropy_complete':False}
    write(OUTPUT/'report.json',report)
    print(json.dumps({k:v for k,v in report.items() if k not in ('inputs','rows','artifacts')}),flush=True)
    if not report['all_pass']: raise SystemExit(1)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage',choices=('controls','process'))
    args=parser.parse_args()
    (control if args.stage=='controls' else process)()
