#!/usr/bin/env python3
"""Exact perturbative operator-ordering control, not an AdS source campaign."""
import argparse
import hashlib
import itertools
import json
import math
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REPORT=ROOT/'data/derived/holographic-bulk-ordered-replica-20261025/quantum-control-v1.json'
INPUTS=['docs/holographic_bulk_'+name+'_20261025.md' for name in (
    'quantum_ordering_exchange_control','ordered_replica_word_review',
    'ordered_replica_domain_review','ordering_channel_correction_review')]
INPUTS+=['scripts/holographic_bulk_quantum_ordering_control.py']


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def calculate():
    import sympy as s
    checks={}
    def eq(name,lhs,rhs):
        checks[name]=s.simplify(s.expand(lhs-rhs))==0
    qa,qb,h=s.symbols('q_a q_b h',real=True)
    ua,ub,uh=s.symbols('d_a d_b d_h',real=True)
    wa,wb,wh,g=s.symbols('omega_a omega_b Omega g',real=True,positive=True)
    xx=(qa,qb,h); dd=(ua,ub,uh)
    # Normal symbols: d_j represents partial/partial q_j, p_j=-i d_j.
    # Differential-operator composition is exact on the polynomial core.
    def star(a,b):
        if a==0 or b==0:
            return s.Integer(0)
        degree=int(s.Poly(a,*dd).total_degree())
        result=s.Integer(0)
        for orders in itertools.product(range(degree+1),repeat=3):
            if sum(orders)>degree:
                continue
            da,db=a,b
            for i,n in enumerate(orders):
                if n:
                    da=s.diff(da,dd[i],n)
                    db=s.diff(db,xx[i],n)
            if da!=0 and db!=0:
                result+=da*db/s.Integer(math.prod(math.factorial(n) for n in orders))
        return s.expand(result)
    def comm(a,b):
        return s.expand(star(a,b)-star(b,a))
    ham=-(ua*ua+ub*ub+uh*uh)/2+(wa*wa*qa*qa+wb*wb*qb*qb+wh*wh*h*h)/2+g*h*(qa*qa+qb*qb)/2
    eq('canonical_scalar_bracket',comm(qa,-s.I*ua),s.I)
    eq('canonical_metric_bracket',comm(h,-s.I*uh),s.I)
    da=[qa]; db=[qb]
    for n in range(5):
        da.append(s.expand(s.I*comm(ham,da[-1])))
        db.append(s.expand(s.I*comm(ham,db[-1])))
    eq('exact_scalar_acceleration',da[2],-wa*wa*qa-g*h*qa)
    for n in range(5):
        eq(f'cross_equal_time_commutator_order_{n}',comm(da[n],qb),0)
    eq('cross_fifth_derivative_quantum_commutator',comm(da[5],qb),-s.I*g*g*qa*qb)
    eq('one_interaction_each_mixed_2_3',comm(da[2],db[3]),s.I*g*g*qa*qb)
    eq('one_interaction_each_mixed_3_2',comm(da[3],db[2]),-s.I*g*g*qa*qb)
    checks['adverse_scalar_cross_covariance_only_misses_exchange']=bool(comm(da[2],db[3])!=0)

    z,k,omega=s.symbols('z k omega',real=True,positive=True)
    numerator=s.exp(-s.I*k*z)-s.cos(omega*z)+s.I*k*s.sin(omega*z)/omega
    force=numerator/(omega*omega-k*k)
    eq('exact_forced_oscillator_equation',s.diff(force,z,2)+omega*omega*force,s.exp(-s.I*k*z))
    eq('forced_oscillator_initial_value',force.subs(z,0),0)
    eq('forced_oscillator_initial_derivative',s.diff(force,z).subs(z,0),0)
    eq('positive_resonance_numerator_zero',s.expand_complex(numerator.subs(k,omega)),0)
    eq('negative_resonance_numerator_zero',s.expand_complex(numerator.subs(k,-omega)),0)

    z1,z2,u,v,tau,tt=s.symbols('z1 z2 u v tau t',real=True)
    double=s.integrate((z1-u)*(z2-v)*(u-v),(u,0,z1),(v,0,z2))
    eq('direct_mixed_contour_integral_coefficient',double,(z1**3*z2**2-z1**2*z2**3)/12)
    # The F series is verified directly from Q5, rather than assumed.
    fs=s.cancel(s.series(force,z,0,4).removeO())
    eq('forced_oscillator_cubic_series',fs,z*z/2-s.I*k*z**3/6)
    fa_minus=fs.subs({z:z1,k:wa-wh,omega:wa})
    fa_plus=fs.subs({z:z1,k:wa+wh,omega:wa})
    fb_minus=fs.subs({z:z2,k:wb-wh,omega:wb})
    fb_plus=fs.subs({z:z2,k:wb+wh,omega:wb})
    closed=s.expand(-g*g*(fa_minus*fb_plus-fa_plus*fb_minus)/(8*wh*wa*wb))
    degree_five=sum(coef*z1**i*z2**j for (i,j),coef in s.Poly(closed,z1,z2).terms() if i+j==5)
    eq('closed_response_matches_independent_integral',degree_five,-s.I*g*g*double/(4*wa*wb))
    eq('imaginary_real_leg_orientation',degree_five.subs({z1:-s.I*tau,z2:tt}),
       g*g*(tau**3*tt**2-s.I*tau**2*tt**3)/(48*wa*wb))
    checks['adverse_common_classical_metric_has_zero_cross_commutator']=bool(comm(qa,qb)==0 and comm(da[2],db[3])!=0)
    checks={name:bool(value) for name,value in checks.items()}
    return {'created_utc':datetime.now(timezone.utc).isoformat(),'sympy_version':s.__version__,
            'scope':'Exact canonical differential-operator algebra and finite-mode Dyson coefficients. This falsifies a general ordering shortcut; it does not compute the actual source contraction or its continuum/domain limit.',
            'all_pass':all(checks.values()),'checks':checks,
            'input_hashes':{p:sha(ROOT/p) for p in INPUTS if (ROOT/p).exists()},
            'all_inputs_present':all((ROOT/p).exists() for p in INPUTS),
            'numerical_source_campaign':False,
            'interacting_vacuum_or_stability_claim':False,
            'development_failure':'Initial check and a trace diagnostic were interrupted after profiling localized excessive symbolic coefficient work to the uncancelled cubic F series. Cancelled the rational series before frequency substitution; no physical formula changed.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['check','freeze','verify'])
    args=parser.parse_args()
    if args.mode=='verify':
        data=json.loads(REPORT.read_text())
        checks={'recorded_checks':data['all_pass'] and all(data['checks'].values()),
                'complete_inputs':data['all_inputs_present'] and len(data['input_hashes'])==len(INPUTS),
                'input_hashes':all(sha(ROOT/p)==hh for p,hh in data['input_hashes'].items())}
        print(json.dumps({'all_pass':all(checks.values()),'checks':checks},indent=2))
        return 0 if all(checks.values()) else 1
    if args.mode=='freeze' and REPORT.exists():
        raise SystemExit('Frozen report exists; do not overwrite.')
    data=calculate()
    if args.mode=='freeze':
        if not data['all_inputs_present']:
            raise SystemExit('Cannot freeze before every review exists.')
        REPORT.parent.mkdir(parents=True,exist_ok=True)
        REPORT.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'mode':args.mode,'all_pass':data['all_pass'],'checks':data['checks']},indent=2))
    return 0 if data['all_pass'] else 1


if __name__=='__main__':
    raise SystemExit(main())
