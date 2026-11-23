#!/usr/bin/env python3
"""Checks of a fixed-background scalar period derivative, not full entropy."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-scalar-replica-sewing-20261028/checks-v1.json'
beta,n,w,tau=s.symbols('beta n w tau',positive=True)
L=beta*n
C=(s.exp(-w*tau)+s.exp(-w*(L-tau)))/(2*w*(1-s.exp(-L*w)))
dot=-beta*s.cosh(w*tau)/(4*s.sinh(beta*w/2)**2)
der=s.diff(C,n).subs(n,1)
zero=lambda expr:s.simplify(s.expand(expr.rewrite(s.exp)))==0
lead=s.limit(w*w*dot,w,0)
constant=s.simplify(s.limit(dot+1/(beta*w*w),w,0))
gates={
 'covariance_ODE_away_from_coincidence':zero(-s.diff(C,tau,2)+w*w*C),
 'periodic_covariance_values':zero(C.subs(tau,0)-C.subs(tau,L)),
 'canonical_derivative_jump':zero(s.diff(C,tau).subs(tau,0)-s.diff(C,tau).subs(tau,L)+1),
 'exact_fixed_coordinate_period_derivative':zero(der-dot),
 'infrared_leading_term':s.simplify(lead+1/beta)==0,
 'infrared_constant_term':s.simplify(constant-beta/12+tau*tau/(2*beta))==0,
 'coincident_UV_exponential_coefficient':s.limit(s.exp(beta*w)*dot.subs(tau,0),w,s.oo)==-beta,
 'seam_UV_nondecay':s.limit(dot.subs(tau,beta),w,s.oo)==-beta/2,
 'incorrect_extra_one_over_n_detected':not zero(s.diff(C/n,n).subs(n,1)-dot),
}
# At omega=1 and separation log(2), cosh(tau)=5/4. After dividing
# by the strictly positive beta/[4sinh^2(beta/2)], the derivative form
# has both signs. These are two-angle test vectors, not the actual source.
A=s.Matrix([[-1,-s.Rational(5,4)],[-s.Rational(5,4),-1]])
even=s.Matrix([1,1]); odd=s.Matrix([1,-1])
gates['negative_pointwise_does_not_mean_negative_form']=bool(
    (even.T*A*even)[0] < 0 and (odd.T*A*odd)[0] > 0)
paths=['scripts/holographic_bulk_scalar_replica_sewing_checks.py',
       'docs/holographic_bulk_scalar_replica_sewing_derivative_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'source_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'two_angle_control':{'even':str((even.T*A*even)[0]),'odd':str((odd.T*A*odd)[0])},
 'scope':'Fixed optical h and source coordinates: normalized covariance period derivative, threshold/seam checks and adverse form sign. Does not prove source domain bounds, metric transport, physical replica construction or entropy.',
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
