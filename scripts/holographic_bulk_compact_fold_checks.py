#!/usr/bin/env python3
"""Check the actual angular vector and oriented divided difference.

The adverse control retains the norm while reversing the spatial
components, showing why a norm-only check missed the corrected error.
These checks do not test the infinite-dimensional source-domain proof.
"""
import argparse
import hashlib
import json
from datetime import datetime,timezone
from pathlib import Path
import numpy as np
import sympy as s
from scipy.integrate import quad_vec
from holographic_bulk_internal_fold_checks import F,Fprime

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-compact-fold-20261026/checks-v1.json'
INPUTS=['docs/holographic_bulk_compact_fold_argument_20261026.md',
        'docs/holographic_bulk_compact_fold_action_review_20261026.md',
        'docs/holographic_bulk_compact_fold_domain_review_20261026.md',
        'scripts/holographic_bulk_internal_fold_checks.py',
        str(Path(__file__).resolve().relative_to(ROOT))]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def checks():
    rho,u,theta,a=s.symbols('rho u theta a',positive=True,real=True)
    R=s.sqrt(rho*rho-1); D=rho*s.cosh(u)+R*s.cos(theta)
    x=a*rho*s.sinh(u)/D; y=a*R*s.sin(theta)/D; z=a/D
    correct=[x*y/a,(a*a+y*y-x*x-z*z)/(2*a),z*y/a]
    residual=[s.simplify(s.trigsimp(s.diff(q,theta)-v))
              for q,v in zip([x,y,z],correct)]
    bad=[-correct[0],correct[1],-correct[2]]
    norm_difference=s.simplify(sum(q*q for q in correct)-sum(q*q for q in bad))
    wrong_chart=s.simplify(s.diff(x,theta)-bad[0])
    errors=[]
    cases=[(1.4,.3,.7),(2.7,-.8,-.8),(.8,-.9,1.2)]
    for angle,nu,omega in cases:
        delta=nu-omega
        def integrand(t):
            inner=np.expm1(1j*delta*t)/(1j*delta) if delta else t
            return 1j*np.exp(1j*omega*t)*inner/(4*np.sinh((t+1j*angle)/2)**2)
        value,error=quad_vec(integrand,-40,40,epsabs=1e-11,epsrel=1e-11)
        expected=(F(nu,angle)-F(omega,angle))/delta if delta else Fprime(omega,angle)
        errors.append({'angle':angle,'nu':nu,'omega':omega,
                       'absolute_error':float(abs(value-expected)),
                       'quadrature_error_estimate':float(error)})
    gates={'actual_chart_all_three_components':residual==[0,0,0],
           'adverse_spatial_sign_error_preserves_norm':norm_difference==0,
           'adverse_spatial_sign_error_fails_chart':wrong_chart!=0,
           'oriented_divided_difference_including_resonance':max(e['absolute_error'] for e in errors)<1e-9}
    return {'all_pass':bool(all(gates.values())),'checks':gates,'frequency_checks':errors,
            'scope':'Coordinate and scalar frequency identities only. Source/IR/stress domain assertions use the analytic proofs and reviews.',
            'new_source_generation':False,'physical_entropy_computed':False}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['check','freeze','verify'])
    mode=ap.parse_args().mode
    if mode=='verify':
        d=json.loads(OUT.read_text())
        passed=d['all_pass'] and all(d['checks'].values()) and all(
            (ROOT/p).is_file() and sha(ROOT/p)==h for p,h in d['input_hashes'].items())
        print(json.dumps({'all_pass':passed,'checks':len(d['checks']),'inputs':len(d['input_hashes'])}))
        return 0 if passed else 1
    if mode=='freeze' and OUT.exists(): raise SystemExit('Frozen report exists.')
    d=checks(); d['created_utc']=datetime.now(timezone.utc).isoformat()
    if mode=='freeze':
        if not d['all_pass']: raise SystemExit('Check failed; refusing freeze.')
        d['input_hashes']={p:sha(ROOT/p) for p in INPUTS}
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(d,indent=2)+'\n')
    print(json.dumps(d,indent=2))
    return 0 if d['all_pass'] else 1


if __name__=='__main__': raise SystemExit(main())
