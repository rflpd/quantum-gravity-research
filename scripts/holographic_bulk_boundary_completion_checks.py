#!/usr/bin/env python3
"""Exact infinity and boundary-subtraction identities; no analytic convergence test."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-boundary-completion-20261026/checks-v1.json'
r,z,T=s.symbols('r z T',positive=True)
x,ell=s.symbols('x ell',real=True)
m,degree,k=s.symbols('m degree k',real=True)
Bt=s.Matrix([[0,0,2,0,0],[0,0,0,2,0],[2,0,0,0,3],[0,2,0,0,0],[0,0,4,0,0]])
Bx=s.Matrix([[0,0,0,2,0],[0,0,2,0,0],[0,-2,0,0,0],[-2,0,0,0,3],[0,0,0,-4,0]])
C=s.diag(0,0,3,3,4)
eye=s.eye(5)
f=s.Matrix([s.Function('f'+str(j))(r) for j in range(5)])
D=lambda v:r*v.diff(r)
M=(1-r*r)*f.diff(r,2)+((2*degree-3)*r*eye+Bt)*f.diff(r)+(C-degree*(degree-2)*eye)*f
Me=C*f-(degree*eye)*((degree-2)*f-D(f))+D((degree-2)*f-D(f))+Bt*D(f)/r+(D(D(f))-D(f))/r**2

def zero(v):
    return all(s.simplify(q)==0 for q in v) if isinstance(v,s.MatrixBase) else s.simplify(v)==0

P=s.Matrix([s.Function('a'+str(j))(T,x)+ell*s.Function('b'+str(j))(T,x) for j in range(5)])
J=lambda a,v:(C-a*(a-2)*eye)*v+(2-2*a)*v.diff(ell)-v.diff(ell,2)
Dt=lambda v:v.diff(T)-v.diff(ell)/T
K=lambda v:Bt*Dt(v)+Bx*v.diff(x)
H=lambda v:Dt(Dt(v))-v.diff(x,2)
q=z**m*P.subs(ell,s.log(z/T))
Lq=q.diff(T,2)-q.diff(x,2)-q.diff(z,2)+q.diff(z)/z+(Bt*q.diff(T)+Bx*q.diff(x))/z+C*q/z**2
factored=(z**(m-2)*J(m,P)+z**(m-1)*K(P)+z**m*H(P)).subs(ell,s.log(z/T))
R=s.Matrix([0,0,s.symbols('rt'),s.symbols('rx'),0])
SL=s.Matrix(s.symbols('sl0:5')); S0=s.Matrix(s.symbols('s00:5'))
def inverse(a):
    Im=C-a*(a-2)*eye
    PL=-Im.inv()*SL
    P0=Im.inv()*((2*a-2)*PL-S0)
    return PL*ell+P0
delta=s.sqrt(5)-2
Delta=3+delta
Ad=s.Matrix([s.symbols('a'),s.symbols('b'),0,0,0])
scalar=s.Matrix([0,0,0,0,s.symbols('d')])
gates={
 'full_euler_infinity_operator':zero(M-Me),
 'logarithmic_boundary_chain_rule_including_time_connection':zero(Lq-factored),
 'top_tangential_coefficient_maps_to_mixed_forcing':zero((Bx*Ad)[:2,0]) and (Bx*Ad)[4]==0,
 'resonant_mixed_log_inverse':zero(J(3,ell*R/4)+R),
 'order_four_affine_inverse':zero(J(4,inverse(4))+SL*ell+S0),
 'order_five_affine_inverse':zero(J(5,inverse(5))+SL*ell+S0),
 'fractional_mixed_inverse':zero(J(4+delta,Bx*scalar/(2*Delta))+Bx*scalar),
 'adverse_wrong_log_sign_detected':not zero(J(3,-ell*R/4)+R),
}
paths=['scripts/holographic_bulk_boundary_completion_checks.py',
       'docs/holographic_bulk_boundary_completion_argument_20261026.md']
report={'all_pass':all(gates.values()),'gates':{a:bool(b) for a,b in gates.items()},
 'scope':'Exact Euler operator, logarithmic chain rule with time connection, support, resonant/affine/fractional inversions and adverse sign. Conormal convergence, domain passage and actual-source assembly require written proofs.',
 'full_goal_complete':False,'new_physics_claim':False,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
if not report['all_pass']:
    print(json.dumps(report,indent=2));raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
