#!/usr/bin/env python3
"""Finite metric boundary response and quantum mixed-condition contacts."""

import argparse
from functools import lru_cache
import json

import numpy as np
import sympy as sp

import holographic_bulk_metric as prepared
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-boundary-contact-v1/report.json'


def tensor_from_scalar(f,coords,kappa):
    z = coords[0]
    gamma = [[[(-int(a==b)*int(c==0)-int(a==c)*int(b==0)
        +int(b==c)*int(a==0))/z for c in range(3)] for b in range(3)] for a in range(3)]
    return sp.Matrix(3,3,lambda a,b: -kappa*(sp.diff(f,coords[a],coords[b])
        -sum(gamma[c][a][b]*sp.diff(f,coords[c]) for c in range(3))
        -int(a==b)*f/z**2))


def boundary_linear(h,coords):
    z = coords[0]
    dk = sp.Matrix(2,2,lambda i,j: -z*sp.diff(h[i+1,j+1],z)/2
        +z*(sp.diff(h[0,j+1],coords[i+1])+sp.diff(h[0,i+1],coords[j+1]))/2
        -int(i==j)*h[0,0]/2)
    tangential = h[1:3,1:3]
    return dk-sp.eye(2)*sp.trace(dk-tangential)-tangential


@lru_cache(maxsize=1)
def symbolic_checks():
    z,x,y,G,kappa = sp.symbols('z x y G kappa',positive=True)
    coords=(z,x,y)
    f=sp.Function('F')(*coords)
    h=tensor_from_scalar(f,coords,kappa)
    b=boundary_linear(h,coords).applyfunc(sp.simplify)
    lap=lambda v:sp.diff(v,x,2)+sp.diff(v,y,2)
    expected=sp.Matrix(2,2,lambda i,j:kappa/2*(-z*sp.diff(f,z,coords[i+1],coords[j+1])
        +int(i==j)*(z*lap(sp.diff(f,z))+f/z**2+sp.diff(f,z)/z)))
    div=[sp.simplify(z*z*sum(sp.diff(b[i,j],coords[i+1]) for i in range(2))) for j in range(2)]
    flux=[kappa*sp.diff(f+z*sp.diff(f,z),c)/2 for c in (x,y)]
    source=sp.Function('J')(x,y)
    expansion=sp.pi*source/(2*z)+sp.pi*z*lap(source)/8
    leading=expected.subs(f,expansion).doit()
    jets={v:sp.Dummy() for v in leading.atoms(sp.Derivative)}
    reverse={v:k for k,v in jets.items()}
    leading=leading.applyfunc(lambda v:sp.limit((z*v).xreplace(jets),z,0).xreplace(reverse))
    leading=(leading.subs(kappa,3*G/sp.sqrt(2))/(8*sp.pi*G)).applyfunc(sp.simplify)
    coefficient=3/(32*sp.sqrt(2))
    tf=sp.Matrix(2,2,lambda i,j:sp.diff(source,coords[i+1],coords[j+1])
        -int(i==j)*lap(source)/2)
    c=-coefficient/2
    ct=sp.Matrix(2,2,lambda i,j:2*c*(sp.diff(source,coords[i+1],coords[j+1])-int(i==j)*lap(source)))
    residual=(leading+ct).applyfunc(sp.simplify)
    r=sp.Symbol('r',real=True)
    warp=sp.Function('A')(r)
    reduced=-sp.exp(2*warp)*(sp.diff(warp,r)**2+1)/(8*sp.pi*G)
    canonical=sp.diff(reduced,sp.diff(warp,r))+sp.exp(2*warp)/(4*sp.pi*G)
    tests=dict(boundary_tensor=all(sp.simplify(v)==0 for v in b-expected),
        codazzi=all(sp.simplify(a-v)==0 for a,v in zip(div,flux)),
        leading_contact=all(sp.simplify(v)==0 for v in leading-coefficient*tf),
        ct_conserved=all(sp.simplify(sum(sp.diff(ct[i,j],coords[i+1]) for i in range(2)))==0 for j in range(2)),
        ct_residual=all(sp.simplify(v)==0 for v in residual-coefficient*sp.eye(2)*lap(source)/2),
        warp_action_sign=sp.simplify(canonical-sp.exp(2*warp)*(1-sp.diff(warp,r))/(4*sp.pi*G))==0)
    a,k,s,t=sp.symbols('a k s t',positive=True)
    reflection=-(1+a*k)/(1-a*k)
    green=(sp.exp(-k*(t-s))+reflection*sp.exp(-k*(s+t)))/(2*k)
    bb=sp.simplify(green.subs({s:0,t:0}))
    dd=sp.simplify(sp.diff(green,s,t).subs({s:0,t:0}))
    tests['robin_contact']=sp.simplify(bb-a*a*dd+a)==0
    direct_above=sp.exp(-k*(s-t))/(2*k)
    direct_below=sp.exp(-k*(t-s))/(2*k)
    jump=sp.simplify((sp.diff(direct_above,s)-sp.diff(direct_below,s)).subs(s,t))
    tests['radial_delta_coefficient']=jump==-1
    return dict(identities=tests,boundary_numerator=[[str(v) for v in row] for row in expected.tolist()],
        leading_response=[[str(v) for v in row] for row in leading.tolist()],
        candidate_ct_coefficient=str(c),ct_residual=[[str(v) for v in row] for row in residual.tolist()],
        robin_bb=str(bb),robin_dd=str(dd),contact=str(sp.simplify(bb-a*a*dd)),
        radial_delta_coefficient=1,wall_trace_prescription='off-diagonal finite part, not full radial-delta pullback')


@lru_cache(maxsize=1)
def geometry_functions():
    z,x,y=coords=sp.symbols('z x y',positive=True)
    f=z**3/(z*z+x*x+y*y)**3
    h=tensor_from_scalar(f,coords,3/sp.sqrt(2))
    g=sp.eye(3)/z**2
    return (sp.lambdify(coords,g,'numpy'),sp.lambdify(coords,h,'numpy'),
        [sp.lambdify(coords,g.diff(c),'numpy') for c in coords],
        [sp.lambdify(coords,h.diff(c),'numpy') for c in coords],
        sp.lambdify(coords,boundary_linear(h,coords)/(8*sp.pi),'numpy'))


def nonlinear_boundary(point,amplitude):
    gf,hf,dgf,dhf,_=geometry_functions()
    metric=gf(*point)+amplitude*hf(*point)
    derivative=np.array([dg(*point)+amplitude*dh(*point) for dg,dh in zip(dgf,dhf)])
    inverse=np.linalg.inv(metric)
    induced=metric[1:,1:]
    curvature=np.empty((2,2))
    for i in range(2):
        for j in range(2):
            connection=sum(inverse[0,a]*(derivative[i+1,a,j+1]
                +derivative[j+1,a,i+1]-derivative[a,i+1,j+1])/2 for a in range(3))
            curvature[i,j]=connection/np.sqrt(inverse[0,0])
    trace=np.trace(np.linalg.solve(induced,curvature))
    return (curvature-trace*induced+induced)/(8*np.pi)


def geometry_rows():
    rows=[]
    for point in ((.8,.2,.4),(1.2,-.1,.5),(.6,.5,-.3)):
        expected=geometry_functions()[-1](*point)
        values=[(nonlinear_boundary(point,h)-nonlinear_boundary(point,-h))/(2*h) for h in (2e-5,1e-5)]
        rows.append(dict(point=list(point),expected=expected.tolist(),values=[v.tolist() for v in values],
            relative_errors=[float(np.linalg.norm(v-expected)/np.linalg.norm(expected)) for v in values]))
    return rows


def matrix_rows():
    k=np.array([[2.,.3],[.3,1.2]])
    base=np.array([[.7,.2],[.2,.1]])
    rows=[]
    for coupling in (.01,.03):
        a=coupling*base
        inverse=np.linalg.inv(np.eye(2)-a@k)
        bb,dd=-inverse@a,-k@inverse
        residual=bb-a@dd@a
        rows.append(dict(coupling=coupling,K=k.tolist(),A=a.tolist(),bb=bb.tolist(),dd=dd.tolist(),
            residual=residual.tolist(),relative_error=float(np.linalg.norm(residual+a)/np.linalg.norm(a)),
            commutator=float(np.linalg.norm(a@k-k@a))))
    return rows


def smeared_contact(epsilon,ns,nphi):
    b,eta,w=prepared.source_grid(ns,nphi)
    delta=epsilon*np.exp(2j*np.pi*np.arange(64)/64)/2
    value=0.
    for sign in (-1,1):
        center=(b+1j*sign*eta)[:,None]
        plus,minus=center+delta,center-delta
        f=np.exp(-abs(plus)**2)
        q=(1+.2*minus.real)*np.exp(-.7*abs(minus-.2j)**2)
        value-=np.dot(w,np.mean(f*q,axis=1))
    return float(value)


def make_report():
    symbolic=symbolic_checks()
    geometry=geometry_rows()
    matrices=matrix_rows()
    epsilons=[.1,.05,.025,0.]
    values=[[smeared_contact(e,*grid) for grid in ((40,80),(64,128))] for e in epsilons]
    reference=values[-1][-1]
    differences=[abs(v[-1]-reference)/abs(reference) for v in values[:-1]]
    refinement=[abs(v[0]-v[1])/abs(v[1]) for v in values]
    gates=dict(symbolic=all(symbolic['identities'].values()),
        geometry=max(r['relative_errors'][-1] for r in geometry)<1e-6,
        matrix_contact=max(r['relative_error'] for r in matrices)<1e-12,
        source_refinement=max(refinement)<1e-6,
        split_limit=differences[-1]<.01,
        split_decreasing=differences[2]<differences[1]<differences[0])
    paths=['scripts/holographic_bulk_boundary_contact.py','tests/test_holographic_bulk_boundary_contact.py',
        'docs/holographic_bulk_boundary_contact_protocol_20261009.md',
        'scripts/holographic_bulk_metric.py','scripts/holographic_report_replay.py',
        'scripts/entropy_remainder_bounds.py','data/derived/holographic-bulk-euclidean-domain-v1/report.json',
        'data/derived/holographic-bulk-scalar-wall-v1/report.json']
    return dict(schema='holographic-bulk-boundary-contact-v1',symbolic=symbolic,
        geometry=geometry,matrices=matrices,smearing=dict(epsilons=epsilons,values=values,
            source_refinement=refinement,split_difference=differences),
        gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(complete_boundary_renormalization=False,physical_metric_identification=False,
            entropy=False,full_goal_complete=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full boundary-contact replay matches')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report retained')


if __name__=='__main__':
    main()
