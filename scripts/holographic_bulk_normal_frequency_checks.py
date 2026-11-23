#!/usr/bin/env python3
"""Exact matrix and adverse controls; no continuum or physical-cut proof."""
from pathlib import Path
import hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
x=s.symbols('xi',real=True)
def zero(m):return all(s.simplify(z)==0 for z in m)
def infinity(m):return m.applyfunc(lambda z:s.limit(z,x,s.oo))
gates={}
models=[('positive',s.Matrix([[2,1],[1,3]]),s.Matrix([[1,2],[-1,3]]),s.Matrix([[7,2],[2,11]])),
        ('indefinite',s.diag(2,-3),s.Matrix([[1,2],[-1,3]]),s.diag(7,-11))]
for name,A,T,V in models:
 B=T.T-T;H=x*x*A+s.I*x*B+V;S=s.I*x*A+T;ST=-s.I*x*A+T.T
 D=H.inv();pp=s.simplify(A-S*D*ST);Q=V-T.T*A.inv()*T
 gates[name+'_action_completion']=zero(H-ST*A.inv()*S-Q)
 gates[name+'_qq_leading']=zero(infinity(x*x*D)-A.inv())
 gates[name+'_pp_constant_cancelled']=zero(infinity(pp))
 gates[name+'_pp_inverse_frequency_cancelled']=zero(infinity(x*pp))
 gates[name+'_pp_second_order']=zero(infinity(x*x*pp)-Q)
 gates[name+'_pq_jump_coefficient']=zero(infinity(x*s.I*S*D)+s.eye(2))
 gates[name+'_qp_jump_coefficient']=zero(infinity(x*s.I*D*ST)-s.eye(2))
 gates[name+'_missing_contact_detected']=zero(infinity(-S*D*ST)+A)
 J=s.Matrix([[0,1],[-1,0]])
 Dwrong=(x*x*A+s.I*x*(B+J)+V).inv()
 gates[name+'_wrong_action_extra_jump']=zero(infinity(x*(A-S*Dwrong*ST))-s.I*J)
eps,t=s.symbols('epsilon t',positive=True)
rho=s.exp(-t*t/(eps*eps))/(s.sqrt(s.pi)*eps)
contact_norm=2*s.integrate(rho*rho,(t,0,s.oo))
gates['deleted_contact_mollifier_diverges']=s.simplify(contact_norm-1/(s.sqrt(2*s.pi)*eps))==0
paths=['scripts/holographic_bulk_normal_frequency_checks.py',
 'docs/holographic_bulk_normal_frequency_candidate_20261030.md',
 'docs/holographic_bulk_canonical_momentum_argument_20261028.md']
report={'all_pass':all(gates.values()),'gates':gates,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Two noncommuting finite matrix controls, including indefinite kinetic form; wrong-action and omitted-contact adverse controls. Does not prove nonsingularity, continuum spatial bounds, actual physical sewing or entropy.',
 'full_goal_complete':False,'new_physics_claim':False}
out=ROOT/'data/derived/holographic-normal-frequency-20261030/checks-v1.json'
out.parent.mkdir(parents=True,exist_ok=True)
with out.open('x') as f:json.dump(report,f,indent=2);f.write('\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if report['all_pass'] else 1)
