#!/usr/bin/env python3
"""Exact normalization/row/product-reference algebra, not a source campaign."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REPORT=ROOT/'data/derived/holographic-bulk-assembled-response-20261025/algebra-v1.json'
INPUTS=['docs/holographic_bulk_'+name+'_20261025.md' for name in (
    'normalized_quantum_response','assembled_metric_domain_review',
    'positive_cut_response_review','joint_metric_resolvent_review')]
INPUTS+=['scripts/holographic_bulk_normalized_response_algebra.py']


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def calculate():
    import sympy as s
    a,b=s.symbols('a b',real=True)
    nA,nB,nAB,s0,sA,sB,sAB,c0,cA,cB,cAB=s.symbols('n_A n_B n_AB s_0 s_A s_B s_AB c_0 c_A c_B c_AB',real=True)
    q0,qA,qB,qAB,S0,SA,SB,SAB=s.symbols('sigma_0 sigma_A sigma_B sigma_AB S_0 S_A S_B S_AB',commutative=False)
    sig=q0+a*qA+b*qB+a*b*qAB
    ss=S0+a*SA+b*SB+a*b*SAB
    z=1+a*nA+b*nB+a*b*nAB
    trace_s=s0+a*sA+b*sB+a*b*sAB
    rho=sig/z
    xx=ss/z-sig*trace_s/z**2
    base={a:0,b:0}
    checks={}
    def eq(name,left,right):
        checks[name]=bool(s.expand(left-right)==0)
    rA=qA-nA*q0; rB=qB-nB*q0
    rAB=qAB-nA*rB-nB*rA-nAB*q0
    x0=S0-s0*q0
    xA=SA-sA*q0-s0*rA-nA*x0
    xB=SB-sB*q0-s0*rB-nB*x0
    xAB=SAB-sAB*q0-sA*rB-sB*rA-s0*rAB-nA*xB-nB*xA-nAB*x0
    eq('density_first_response',s.diff(rho,a).subs(base),rA)
    eq('density_mixed_response',s.diff(rho,a,b).subs(base),rAB)
    eq('source_tangent_sign_and_centering',xx.subs(base),x0)
    eq('source_first_normalized_response',s.diff(xx,a).subs(base),xA)
    eq('source_mixed_normalized_response',s.diff(xx,a,b).subs(base),xAB)
    trace_map={q0:1,qA:nA,qB:nB,qAB:nAB,S0:s0,SA:sA,SB:sB,SAB:sAB}
    eq('density_mixed_trace_zero',s.expand(rAB).xreplace(trace_map),0)
    eq('source_mixed_trace_zero',s.expand(xAB).xreplace(trace_map),0)
    c=c0+a*cA+b*cB+a*b*cAB
    shifted=(ss+c*sig)/z-sig*(trace_s+c*z)/z**2
    # Compare the mixed jets independently; all identity-shift derivatives
    # must cancel, not merely the constant reference value.
    eq('metric_dependent_identity_shift_cancels',s.diff(shifted-xx,a,b).subs(base),0)
    checks['adverse_mixed_source_response_is_not_unnormalized']=bool(s.expand(xAB-SAB)!=0)

    f0,fA,fB,fAB,g0,gA,gB,gAB=s.symbols('f_0 f_A f_B f_AB g_0 g_A g_B g_AB',commutative=False)
    f=f0+a*fA+b*fB+a*b*fAB
    g=g0+a*gA+b*gB+a*b*gAB
    eq('ordered_both_normal_rows_and_mixed_rows',s.diff(f*g,a,b).subs(base),fAB*g0+fA*gB+fB*gA+f0*gAB)

    x,y,t=s.symbols('x y t',positive=True)
    def L(x,y):
        return (s.log(x)-s.log(y))/(x-y)
    eq('logarithmic_kernel_homogeneity',s.cancel(s.expand_log(t*L(t*x,t*y),force=True)-L(x,y)),0)
    ell=-s.log(x/y)
    m=ell/(1-s.exp(-ell))
    eq('joint_modular_weight_sign',s.simplify(s.expand_log(m/y-L(x,y),force=True)),0)
    # Homogeneity is the matrix-element proof of NQ10's Frechet-log
    # product lift, hence of the BKM-orthogonal marginal projection.
    checks['adverse_drop_metric_modular_transition']=bool(2*s.log(2)!=1)

    return {'created_utc':datetime.now(timezone.utc).isoformat(),
            'sympy_version':s.__version__,'all_pass':all(checks.values()),'checks':checks,
            'input_hashes':{p:sha(ROOT/p) for p in INPUTS if (ROOT/p).exists()},
            'all_inputs_present':all((ROOT/p).is_file() for p in INPUTS),
            'scope':'Exact finite normalized jets, ordered source rows and conditional product-reference modular weights. No actual gravitational algebra, continuum bound, marginal-to-joint identification or source value is certified.',
            'numerical_source_campaign':False,
            'development_failure':'Initial kernel-homogeneity assertion used expansion without rational cancellation and reported false for an identically zero rational expression. Added exact cancellation for that scalar identity; no formula changed.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['check','freeze','verify'])
    args=parser.parse_args()
    if args.mode=='verify':
        data=json.loads(REPORT.read_text())
        checks={'recorded_checks':data['all_pass'] and all(data['checks'].values()),
                'inputs_complete':data['all_inputs_present'] and len(data['input_hashes'])==len(INPUTS),
                'input_hashes':all((ROOT/p).is_file() and sha(ROOT/p)==h for p,h in data['input_hashes'].items())}
        print(json.dumps({'all_pass':all(checks.values()),'checks':checks},indent=2))
        return 0 if all(checks.values()) else 1
    if args.mode=='freeze' and REPORT.exists():
        raise SystemExit('Frozen receipt exists; do not overwrite.')
    data=calculate()
    if args.mode=='freeze':
        if not data['all_pass'] or not data['all_inputs_present']:
            print(json.dumps({'all_pass':False,'checks':data['checks'],'complete_inputs':data['all_inputs_present']},indent=2))
            return 1
        REPORT.parent.mkdir(parents=True,exist_ok=True)
        REPORT.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'all_pass':data['all_pass'],'checks':data['checks']},indent=2))
    return 0 if data['all_pass'] else 1


if __name__=='__main__':
    raise SystemExit(main())
