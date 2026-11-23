"""Conditional boundary-primary contact classification and scheme control."""
import argparse
import json

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify
import holographic_bulk_metric as prepared

OUT=ROOT/'data/derived/holographic-bulk-primary-contact-v1/report.json'


def polynomial_space(degree,half_turn=False,conserved=False,traceless=False):
    x,y=sp.symbols('px py',real=True)
    monomials=[x**k*y**(degree-k) for k in range(degree+1)]
    coefficients=sp.symbols(f'c0:{3*(degree+1)}')
    entries=[sum(a*m for a,m in zip(coefficients[i*(degree+1):(i+1)*(degree+1)],monomials)) for i in range(3)]
    tensor=sp.Matrix([[entries[0],entries[1]],[entries[1],entries[2]]])
    if half_turn:
        constraints=list(tensor.subs({x:-x,y:-y},simultaneous=True)-tensor)
    else:
        rotation=sp.Matrix([[0,-1],[1,0]])
        constraints=list(-y*tensor.diff(x)+x*tensor.diff(y)-rotation*tensor-tensor*rotation.T)
    if conserved: constraints+=list((sp.Matrix([[x,y]])*tensor))
    if traceless: constraints.append(sp.trace(tensor))
    equations=[]
    for expression in constraints:
        equations.extend(sp.Poly(sp.expand(expression),x,y).coeffs())
    matrix,_=sp.linear_eq_to_matrix(equations,coefficients)
    basis=matrix.nullspace()
    return dict(coefficients=len(coefficients),rank=int(matrix.rank()),nullity=len(basis),
                basis=[str(tensor.subs(dict(zip(coefficients,v)))) for v in basis])


def source_trace(ns,nphi):
    x,eta,w=prepared.source_grid(ns,nphi)
    return float(4*np.dot(w,np.cos(x)))


def make_report():
    cubic=polynomial_space(3,half_turn=True)
    quadratic=polynomial_space(2)
    transverse=polynomial_space(2,conserved=True)
    full=polynomial_space(2,conserved=True,traceless=True)
    px,py,mu=sp.symbols('px py mu',real=True)
    p=sp.Matrix([px,py]); p2=px*px+py*py
    kernel=2*mu*(p2*sp.eye(2)-p*p.T)
    divergence=p.T*kernel
    trace=sp.factor(sp.trace(kernel))
    x,y=sp.symbols('x y'); sigma=sp.Function('sigma')(x,y)
    h=2*sigma*sp.eye(2); coords=[x,y]
    linear_curvature=sum(sp.diff(h[i,j],coords[i],coords[j]) for i in range(2) for j in range(2))-sum(sp.diff(sp.trace(h),c,2) for c in coords)
    low,fine=source_trace(64,128),source_trace(96,192)
    refinement=abs(low/fine-1)
    gates=dict(cubic_zero=cubic['nullity']==0 and cubic['rank']==12,
        quadratic_covariance=quadratic['nullity']==3,
        transverse_freedom=transverse['nullity']==1,
        trace_removes_freedom=full['nullity']==0,
        counterterm_conserved=all(sp.simplify(v)==0 for v in divergence),
        counterterm_trace=sp.simplify(trace-2*mu*p2)==0,
        Weyl_variation=sp.simplify(linear_curvature+2*sum(sp.diff(sigma,c,2) for c in coords))==0,
        actual_source_control=abs(fine)>1e-6 and refinement<1e-7)
    paths=['docs/holographic_bulk_primary_contact_protocol_20261013.md','scripts/holographic_bulk_primary_contact.py',
        'tests/test_holographic_bulk_primary_contact.py','scripts/holographic_bulk_metric.py']
    return dict(cubic=cubic,quadratic=quadratic,transverse=transverse,full=full,
        counterterm_kernel=str(kernel),counterterm_trace=str(trace),actual_source_trace=fine,
        source_refinement=refinement,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope='Necessary flat primary contact condition under explicit assumptions, not physical operator-map selection.')


def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--verify',action='store_true')
    args=parser.parse_args(); report=make_report()
    if args.verify: verify(json.loads(OUT.read_text()),report); print('Full primary contact replay matches')
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'; OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle: handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']: raise SystemExit('Failed gates retained')


if __name__=='__main__': main()
