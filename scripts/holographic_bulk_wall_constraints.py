#!/usr/bin/env python3
"""Necessary gravitational boundary data on the source-free preparation cut."""

import argparse
import json

import numpy as np
import sympy as sp

import holographic_bulk_metric as prepared
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-wall-constraints-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_wall_constraints_protocol_20261009.md'


def kernel_jet(point, source, wall):
    z,x,y = point
    if not np.all(np.isfinite([z,x,y,wall])) or wall < 0 or z < wall or z <= 0:
        raise ValueError('Require finite z>=wall>=0 and z>0')
    dx,dy = x-source.real,y-source.imag
    s = z-wall
    den = s*s+dx*dx+dy*dy
    if np.any(den <= 0):
        raise ValueError('Coincident wall source is outside this domain')
    base = np.sqrt(z)/(np.sqrt(2*np.pi)*den**1.5)
    k = s*base
    grad = np.array([base*(1+s/(2*z)-3*s*s/den),
                     -3*k*dx/den,-3*k*dy/den])
    return k,grad


def source_stress(point, wall, ns, nphi):
    b,eta,weights = prepared.source_grid(ns,nphi)
    z = point[0]
    total = np.zeros((3,3))
    for sign in (-1,1):
        k,grad = kernel_jet(point,b+1j*sign*eta,wall)
        total -= (2*np.einsum('in,jn,n->ij',grad,grad,weights)
                  -np.eye(3)*np.dot(weights,np.sum(grad*grad,axis=0)-.75*k*k/z**2))/np.sqrt(2)
    return total


def moments(x, ns, nphi):
    b,eta,w = prepared.source_grid(ns,nphi)
    rho2 = (x-b)**2+eta**2
    return float(2*np.dot(w,rho2**-3))


def particular_by_trace(z, x, ns, nphi):
    b,eta,w = prepared.source_grid(ns,nphi)
    rho2 = (x-b)**2+eta**2
    den = z*z+rho2
    f = z**3/den**3
    fz = 3*z*z/den**3-6*z**4/den**4
    lap_fz = (-36*z*z/den**4+144*z*z*rho2/den**5
              +96*z**4/den**5-480*z**4*rho2/den**6)
    return float(3/(16*np.pi*np.sqrt(2))*2*np.dot(w,z*lap_fz+2*f/z**2+2*fz/z))


def symbolic_checks():
    e = sp.symbols('e')
    a,b,c,u,v,w = sp.symbols('a b c u v w')
    metric = sp.eye(2)+e*sp.Matrix([[a,b],[b,c]])
    extrinsic = sp.eye(2)+e*sp.Matrix([[u,v],[v,w]])
    shape = metric.inv()*extrinsic
    trace = sp.trace(shape)
    gauss = (trace**2-sp.trace(shape*shape))/2-1
    by = extrinsic-trace*metric+metric
    z,r,s = sp.symbols('z r s',positive=True)
    kernel = sp.sqrt(z)*s/(sp.sqrt(2*sp.pi)*(s*s+r*r)**sp.Rational(3,2))
    # Differentiating z at fixed wall differentiates s=z-wall as well.
    dz = sp.diff(kernel,z)+sp.diff(kernel,s)
    return dict(gauss_trace=sp.simplify(sp.diff(gauss-trace,e).subs(e,0))==0,
        by_trace=sp.simplify(sp.diff(sp.trace(metric.inv()*by)+trace,e).subs(e,0))==0,
        wall_kernel=kernel.subs(s,0)==0,
        wall_normal_jet=sp.simplify(dz.subs(s,0)-sp.sqrt(z)/(sp.sqrt(2*sp.pi)*r**3))==0)


def make_report():
    rows = []
    for x in (0.,.2,.5):
        coarse,fine = moments(x,64,128),moments(x,96,192)
        for wall in (.04,.02,.01):
            scale = wall*fine/(2*np.pi*np.sqrt(2))
            expected = np.diag([-scale,scale,scale])
            actual = source_stress((wall,x,0.),wall,96,192)
            collar = [float(np.max(np.abs(source_stress((wall*(1+f),x,0.),wall,96,192)-expected))/scale)
                      for f in (.001,.0005,.00025)]
            asym = source_stress((wall,x,0.),0.,96,192)
            coarse_asym = source_stress((wall,x,0.),0.,64,128)
            by = particular_by_trace(wall,x,96,192)
            coarse_by = particular_by_trace(wall,x,64,128)
            rows.append(dict(x=x,wall=wall,I6=fine,
                source_refinement=max(abs(coarse/fine-1),float(np.max(np.abs(asym-coarse_asym))/scale),abs(by-coarse_by)/scale),
                wall_stress=actual.tolist(),expected_stress=expected.tolist(),
                wall_error=float(np.max(np.abs(actual-expected))/scale),collar_errors=collar,
                required_Tnn=-wall**2*scale,required_flat_BY_trace=scale,
                asymptotic_normal_ratio=float(-asym[0,0]/scale),
                particular_BY_trace=by,particular_trace_ratio=by/scale))
    symbolic = symbolic_checks()
    ratio_ok = True
    for start in (0,3,6):
        for key in ('asymptotic_normal_ratio','particular_trace_ratio'):
            errors = [abs(r[key]-3) for r in rows[start:start+3]]
            ratio_ok &= errors[2]<errors[1]<errors[0] and errors[2]<.05
    gates = dict(symbolic=all(symbolic.values()),
        source_quadrature=max(r['source_refinement'] for r in rows)<1e-7,
        exact_wall=max(r['wall_error'] for r in rows)<1e-12,
        collar=all(r['collar_errors'][2]<r['collar_errors'][1]<r['collar_errors'][0]
                   and r['collar_errors'][2]<.001 for r in rows),
        asymptotic_coefficient=bool(ratio_ok))
    paths = [PROTOCOL,'scripts/holographic_bulk_wall_constraints.py',
             'tests/test_holographic_bulk_wall_constraints.py',
             'scripts/holographic_bulk_metric.py','scripts/holographic_report_replay.py',
             'scripts/entropy_remainder_bounds.py']
    gates = {key:bool(value) for key,value in gates.items()}
    return dict(symbolic=symbolic,rows=rows,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope='Necessary gapped boundary data only; provisional gravity Dirichlet prescription; no full metric, entropy, novelty or unification claim.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full wall-constraints replay matches')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()
