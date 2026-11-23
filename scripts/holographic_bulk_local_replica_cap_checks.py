#!/usr/bin/env python3
"""Exact local-flow, finite-profile and compatible-cutoff algebra controls."""
import hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-local-replica-cap-20261028/checks-v1.json'
x,y,z=s.symbols('x y z',positive=True);h=s.symbols('h',real=True)
alpha,mu=s.symbols('alpha mu',real=True)
f=s.Function('f')(x,y,z);chi=s.Function('chi')(x)
zero=lambda v:s.simplify(s.expand(v))==0
P=lambda q:-z*z*(s.diff(q,z,2)+s.diff(q,x,2)+s.diff(q,y,2))+z*s.diff(q,z)+mu*q
phix=x+h*chi
Ph=-z*z*(s.diff(f,z,2)+s.diff(f,y,2)+s.diff(f,x,2)/s.diff(phix,x)**2-s.diff(phix,x,2)*s.diff(f,x)/s.diff(phix,x)**3)+z*s.diff(f,z)+mu*f
dot=s.diff(Ph,h).subs(h,0)
gates={'local_flow_operator_commutator':zero(dot-(chi*s.diff(P(f),x)-P(chi*s.diff(f,x)))),
 'local_flow_no_third_order_loss':zero(dot-z*z*(2*s.diff(chi,x)*s.diff(f,x,2)+s.diff(chi,x,2)*s.diff(f,x))),
 'radial_weight_conjugation':zero(z**(-alpha)*P(z**alpha*f)-(-z*z*(s.diff(f,z,2)+s.diff(f,x,2)+s.diff(f,y,2))+(1-2*alpha)*z*s.diff(f,z)+(mu+alpha*(2-alpha))*f))}
eps=s.symbols('epsilon',real=True)
gates['geometric_conormal_weight_identity']=zero((-3-2*(1-eps))-(-2*(2-eps)-1))
D=lambda q:z*s.diff(q,z)
E3=lambda q:-D(D(q))+2*D(q)+3*q
gates['retained_Euler_resonance']=zero(E3(z**3*s.log(z))+4*z**3)

Bt=s.Matrix([[0,0,2,0,0],[0,0,0,2,0],[2,0,0,0,3],[0,2,0,0,0],[0,0,4,0,0]])
Bx=s.Matrix([[0,0,0,2,0],[0,0,2,0,0],[0,-2,0,0,0],[-2,0,0,0,3],[0,0,0,-4,0]])
C=s.diag(0,0,3,3,4);I=s.eye(5)
R=s.diag(1,-1,-1,1,1);S=s.diag(1,-1,1,-1,1)
gates['time_parity_full_profile_symmetry']=R*Bt+Bt*R==s.zeros(5) and R*Bx-Bx*R==s.zeros(5) and R*C-C*R==s.zeros(5)
gates['spatial_block_parity_distinct']=S*Bt-Bt*S==s.zeros(5) and S*Bx+Bx*S==s.zeros(5) and S*C-C*S==s.zeros(5)
gates['full_five_front_eigenvalues']=sorted(Bt.eigenvals())==[-4,-2,0,2,4]
j=s.symbols('j',integer=True,nonnegative=True)
gates['full_analytic_jump_determinant']=zero(((2*j+5)*I+Bt).det()-s.prod(2*j+k for k in [1,3,5,7,9]))
gates['unrestricted_boundary_inverse_determinants']=(C-8*I).det()==-6400 and (C-15*I).det()==-356400
Pt=s.diag(1,1,0,0,0);Pm=s.diag(0,0,1,1,0);Pu=s.diag(0,0,0,0,1)
gates['boundary_correction_block_ranges']=all((I-Pm)*op*proj==s.zeros(5) for op,proj in [(Bt,Pt),(Bx,Pt),(Bx,Pu)])
front=[]
for n in range(11):
    options=[s.Rational(2*n+1,2)]
    if n>=1:options.append(front[n-1]+1)
    if n>=2:options.append(front[n-2]+1)
    front.append(min(options))
gates['finite_N10_front_margin']=front==[s.Rational(2*((n+1)//2)+1,2) for n in range(11)] and front[-1]+s.Rational(1,2)==6

a=s.Function('a')(x);b=s.Function('b')(x)
defect=s.Matrix([s.diff(chi*b,x)-chi*s.diff(b,x),s.diff(chi*a,x)-chi*s.diff(a,x)])
gates['naive_chiral_cutoff_defect_retained']=all(zero(v) for v in defect-s.diff(chi,x)*s.Matrix([b,a])) and any(v!=0 for v in defect)
# Noncommuting finite matrices independently check the inverse differential
# used in LT2, including both terms of a mixed response derivative.
n=s.symbols('n',real=True)
Pmat=s.Matrix([[3+h,1+h],[1,4+2*h]])
Jvec=s.Matrix([1+n+h*n,2-n])
Rmat=Pmat.inv();resp=Rmat*Jvec
gates['noncommuting_inverse_and_mixed_response_rule']=all(zero(v) for v in Rmat.diff(h)+Rmat*Pmat.diff(h)*Rmat) and all(zero(v) for v in resp.diff(n,h)-Rmat.diff(h)*Jvec.diff(n)-Rmat*Jvec.diff(n,h))

paths=['scripts/holographic_bulk_local_replica_cap_checks.py','docs/holographic_bulk_local_translation_resolvent_candidate_20261028.md','docs/holographic_bulk_replica_cap_mean_chain_argument_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Exact local scalar-operator commutator/weight algebra, unrestricted tensor profile parity/front/block identities, compatible-cutoff defect and a noncommuting inverse identity. No test substitutes for weighted elliptic domains, source coefficient extraction, transposition, actual cap convergence or physical entropy.',
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
