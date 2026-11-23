#!/usr/bin/env python3
"""Finite radial scalar wall, canonical source and perturbative Robin tests."""

import argparse
from functools import lru_cache
import json

import numpy as np
from scipy.special import j0
import sympy as sp

import holographic_bulk_metric as prepared
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-scalar-wall-v1/report.json'
PAIRS = (((.8,.2,0.),(1.2,-.15,.1)),((1.1,-.3,.05),(.7,.1,-.1)))
WALLS = (.04,.02,.01,0.)


@lru_cache(maxsize=1)
def symbolic_checks():
    z,x,y = sp.symbols('z x y',positive=True)
    psi = sp.Function('psi')(z,x,y)
    phi = sp.sqrt(z)*psi
    density = (z*z*sum(sp.diff(phi,c)**2 for c in (z,x,y))-sp.Rational(3,4)*phi**2)/(2*z**3)
    flat = sum(sp.diff(psi,c)**2 for c in (z,x,y))/2
    momentum = -z*sp.diff(phi,z)+phi/2
    s,v,zeta,rho = sp.symbols('s v zeta rho',positive=True)
    green = sp.sqrt((s+zeta)*(v+zeta))/(4*sp.pi)*(1/sp.sqrt((s-v)**2+rho**2)
        -1/sp.sqrt((s+v)**2+rho**2))
    extracted = sp.sqrt(2*sp.pi)/sp.sqrt(zeta)*sp.diff(green,v).subs(v,0)
    expected = sp.sqrt(s+zeta)*s/(sp.sqrt(2*sp.pi)*(s*s+rho*rho)**sp.Rational(3,2))
    poisson = s/(s*s+x*x+y*y)**sp.Rational(3,2)
    f,p,a,j = sp.symbols('f p a j')
    boundary = -f*p+a*j*p*p
    g,k,q = sp.symbols('g k q')
    reflection = -(1+g*j*k*q)/(1-g*j*k*q)
    hzz,hzx,hzy = sp.symbols('hzz hzx hzy')
    n = sp.Matrix([-z,0,0])
    dn = sp.Matrix([z**3*hzz/2,z**3*hzx,z**3*hzy])
    h = sp.Matrix([[hzz,hzx,hzy],[hzx,0,0],[hzy,0,0]])
    metric = sp.eye(3)/z**2
    tests = dict(action_density=sp.simplify(density-flat-sp.diff(psi*psi/(4*z),z))==0,
        momentum=sp.simplify(momentum+z**sp.Rational(3,2)*sp.diff(psi,z))==0,
        wall_dirichlet=sp.simplify(green.subs(v,0))==0,
        momentum_kernel=sp.simplify(extracted-expected)==0,
        poisson_equation=sp.simplify(sum(sp.diff(poisson,c,2) for c in (s,x,y)))==0,
        legendre_variation=sp.diff(boundary,p)==-f+2*a*j*p,
        momentum_metric_cancellation=sp.simplify(sp.diff(boundary,p).subs(f,2*a*j*p))==0,
        robin_condition=sp.factor(1+reflection+g*j*k*q*(1-reflection))==0,
        robin_first_variation=sp.simplify(sp.diff(reflection,g).subs(g,0)/(2*k)+j*q)==0,
        normal_unit_variation=sp.simplify((n.T*h*n+2*n.T*metric*dn)[0])==0,
        normal_fixed_surface=all(sp.simplify((h*n+metric*dn)[i])==0 for i in (1,2)))
    return dict(identities=tests,reflection=str(reflection),momentum=str(momentum.simplify()),
        kernel=str(expected),boundary_variation=str(sp.diff(boundary,p)))


def wall_kernel(point,b,zeta):
    z,x,y = point
    if zeta<0 or z<=zeta or not np.all(np.isfinite(point)):
        raise ValueError('Require finite interior point z>zeta>=0')
    s = z-zeta
    return np.sqrt(z)*s/(np.sqrt(2*np.pi)*(s*s+abs(x+1j*y-b)**2)**1.5)


def wall_stress(point,b,zeta):
    z,x,y = point
    s = z-zeta
    den = s*s+abs(x+1j*y-b)**2
    kernel = wall_kernel(point,b,zeta)
    gradient = kernel*np.array([1/(2*z)+1/s-3*s/den,
        -3*(x-b.real)/den,-3*(y-b.imag)/den])
    return (2*np.outer(gradient,gradient)-np.eye(3)/z**2*(
        z*z*np.dot(gradient,gradient)-.75*kernel**2))/np.sqrt(2)


def covariance_tangent(pair,zeta,ns,nphi):
    b,eta,w = prepared.source_grid(ns,nphi)
    value = 0.
    for sign in (-1,1):
        source = b+1j*sign*eta
        value += np.dot(w,wall_kernel(pair[0],source,zeta)*wall_kernel(pair[1],source,zeta))
    return float(-np.sqrt(2)*value)


def fourier_controls():
    rows = []
    for k in (.5,1.2,3.):
        j,epsilon,s,spoint = .2,.15,.7,1.1
        q = j0(epsilon*k)
        predicted = -2*np.sqrt(2)*np.pi*j*q*np.exp(-k*(s+spoint))
        def reflected(lam):
            g = 2*np.sqrt(2)*np.pi*lam
            reflection = -(1+g*j*k*q)/(1-g*j*k*q)
            return reflection*np.exp(-k*(s+spoint))/(2*k)
        values = [(reflected(step)-reflected(-step))/(2*step) for step in (1e-4,5e-5)]
        theta = 2*np.pi*np.arange(64)/64
        average = np.mean(np.exp(1j*epsilon*k*np.cos(theta)))
        rows.append(dict(k=k,source=j,epsilon=epsilon,predicted=float(predicted),
            values=values,relative_errors=[abs(v-predicted)/abs(predicted) for v in values],
            angular_error=float(abs(average-q))))
    return rows


def make_report():
    symbolic = symbolic_checks()
    fourier = fourier_controls()
    rows = []
    for pair in PAIRS:
        values = [[covariance_tangent(pair,zeta,*grid) for grid in ((64,128),(96,192))]
            for zeta in WALLS]
        reference = values[-1][-1]
        rows.append(dict(pair=[list(p) for p in pair],values=values,
            source_refinement=[abs(v[0]-v[1])/abs(v[1]) for v in values],
            wall_difference=[abs(v[-1]-reference)/abs(reference) for v in values[:-1]]))
    trace_rows = [dict(zeta=zeta,trace=float(.8**2*np.trace(wall_stress((.8,.2,0.),.1-.7j,zeta))))
        for zeta in WALLS]
    gates = dict(symbolic=all(symbolic['identities'].values()),
        fourier_derivative=max(r['relative_errors'][-1] for r in fourier)<1e-6,
        angular=max(r['angular_error'] for r in fourier)<1e-12,
        source_refinement=max(max(r['source_refinement']) for r in rows)<1e-6,
        wall_decreasing=all(r['wall_difference'][2]<r['wall_difference'][1]<r['wall_difference'][0] for r in rows),
        wall_limit=max(r['wall_difference'][-1] for r in rows)<.05)
    gates = {k:bool(v) for k,v in gates.items()}
    paths = ['scripts/holographic_bulk_scalar_wall.py','tests/test_holographic_bulk_scalar_wall.py',
        'docs/holographic_bulk_scalar_wall_protocol_20261009.md','scripts/holographic_bulk_metric.py',
        'scripts/holographic_report_replay.py','scripts/entropy_remainder_bounds.py']
    return dict(schema='holographic-bulk-scalar-wall-v1',walls=list(WALLS),
        source_grids=[[64,128],[96,192]],symbolic=symbolic,fourier=fourier,
        actual_source=rows,trace_rows=trace_rows,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},scope=dict(finite_source_wall=True,
            perturbative_scalar_prescription=True,nonperturbative_stability=False,
            full_metric_boundary_variation=False,physical_metric_domain=False,entropy=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full scalar-wall replay matches')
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
