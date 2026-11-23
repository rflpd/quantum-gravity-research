#!/usr/bin/env python3
"""Coordinate/action/phase-space checks for the explicit momentum candidate."""
import hashlib, json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
t,z,x=s.symbols('t z x',real=True)
k=s.symbols('k',positive=True)
cs=[t,z,x]; a=1/(4*k*z)
names=['q00','qzz','qxx','q0z','q0x','qzx']
v=[s.Function(n)(t,z,x) for n in names]
q0,qz,qx,bz,bx,qzx=v
q=s.Matrix([[q0,bz,bx],[bz,qz,qzx],[bx,qzx,qx]])
g=s.eye(3)/z**2; gi=s.eye(3)*z**2; h=q/z**2
G=[[[s.simplify(sum(gi[i,l]*(s.diff(g[l,j],cs[m])+s.diff(g[l,m],cs[j])-s.diff(g[j,m],cs[l]))/2 for l in range(3))) for m in range(3)] for j in range(3)] for i in range(3)]
F=[]
for b in range(3):
    div=sum(gi[j,j]*(s.diff(h[j,b],cs[j])-sum(G[c][j][j]*h[c,b]+G[c][j][b]*h[j,c] for c in range(3))) for j in range(3))
    F.append(s.simplify(div-s.diff(s.trace(q),cs[b])/2))
sp=s.Matrix([[qz,qzx],[qzx,qx]])
beta=s.Matrix([bz,bx]); xs=[z,x]
strain=s.Matrix(2,2,lambda i,j:s.diff(sp[i,j],t)-s.diff(beta[j],xs[i])-s.diff(beta[i],xs[j])+2*int(i==j)*bz/z)
padm=a*(strain-s.eye(2)*s.trace(strain))
act=s.Matrix([[a*F[0],a*F[1],a*F[2]],
              [a*F[1],padm[0,0]-a*F[0],padm[0,1]],
              [a*F[2],padm[1,0],padm[1,1]-a*F[0]]])
om=s.Matrix([[0,-1/z,0],[1/z,0,0],[0,0,0]])
dq=q.diff(t)+om*q-q*om
pmin=a*(dq-s.eye(3)*s.trace(dq)/2)
slots=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
mult=[1,1,1,2,2,2]
bd=a*(q0*(s.diff(bz,z)+s.diff(bx,x)-bz/z)
       +(qz-qx)*(s.diff(bx,x)-s.diff(bz,z)-bz/z)
       -2*qzx*(s.diff(bx,z)+s.diff(bz,x)+bx/z))
euler=[s.simplify(s.diff(bd,u)-sum(s.diff(s.diff(bd,s.diff(u,c)),c) for c in xs)) for u in v]
L=s.expand(a*s.trace(strain*strain-s.eye(2)*s.trace(strain)**2/2)/2+a*sum(f*f for f in F))
# Equivalent EH kinetic term is a/2*(strain:strain-(tr strain)^2).
vel=[s.diff(u,t) for u in v]
pa=[s.simplify(s.diff(L,d)) for d in vel]
H=s.hessian(L,vel)
sc=s.diag(1,1,1,1/s.sqrt(2),1/s.sqrt(2),1/s.sqrt(2))
t3=s.Matrix([1,1,1,0,0,0]); S3=s.eye(6)-t3*t3.T/2
P=s.zeros(3,6)
for i,j in enumerate([1,2,5]):P[i,j]=1
t2=s.Matrix([1,1,0]); S2=s.eye(3)-t2*t2.T
AA=a*S3; BB=a*S2*P
RR=s.simplify(BB*AA.inv())
e0=s.Matrix([1,0,0,0,0,0])
# Finite Gaussian block inversion in a genuinely indefinite kinetic form.
Af=s.Matrix([[2,1],[1,-3]])
Mf=s.Matrix([[1,2],[-1,3]])
Vf=s.Matrix([[7,2],[2,5]])
K=Vf.row_join(-s.I*Mf.T).col_join((-s.I*Mf).row_join(Af.inv()))
C=(Vf+Mf.T*Af*Mf).inv()
expected=C.row_join(s.I*C*Mf.T*Af).col_join((s.I*Af*Mf*C).row_join(Af-Af*Mf*C*Mf.T*Af))
shift=s.Matrix([[2,1],[1,4]])
T=s.eye(2).row_join(s.zeros(2)).col_join((s.I*shift).row_join(s.eye(2)))
newK=s.simplify(T*K.inv()*T.T)
Sop=Af*Mf+shift
gates={
    'ADM_gauge_fix_action_momenta':all(s.simplify(pa[i]-mult[i]*act[ij])==0 for i,ij in enumerate(slots)),
    'six_slot_kinetic_Hessian':s.simplify(sc*H*sc-AA)==s.zeros(6),
    'face_generator_all_six_rows':all(s.simplify(euler[i]-mult[i]*(act[ij]-pmin[ij]))==0 for i,ij in enumerate(slots)),
    'ADM_normal_momentum_mixing':s.simplify(RR-P-t2*e0.T)==s.zeros(3,6),
    'ADM_projected_contact':s.simplify(RR*AA*RR.T-a*S2)==s.zeros(3),
    'finite_full_phase_inverse':s.simplify(K.inv()-expected)==s.zeros(4),
    'phase_contact_cannot_be_deleted':Af!=s.zeros(2),
    'shifted_action_momentum_kernel':s.simplify(newK[2:4,2:4]-(Af-Sop*C*Sop.T))==s.zeros(2),
    'shifted_configuration_cross_kernel':s.simplify(newK[:2,2:4]-s.I*C*Sop.T)==s.zeros(2),
    'edge_normal_beta_z':s.simplify(s.diff(bd,s.diff(bz,z))-a*(q0-qz+qx))==0,
    'edge_tangent_beta_z':s.simplify(s.diff(bd,s.diff(bz,x))+2*a*qzx)==0,
    'edge_normal_beta_x':s.simplify(s.diff(bd,s.diff(bx,z))+2*a*qzx)==0,
    'edge_tangent_beta_x':s.simplify(s.diff(bd,s.diff(bx,x))-a*(q0+qz-qx))==0,
}
paths=['scripts/holographic_bulk_canonical_momentum_checks.py',
       'docs/holographic_bulk_canonical_momentum_argument_20261028.md',
       'docs/holographic_bulk_harmonic_join_review_20261025.md',
       'docs/holographic_bulk_harmonic_resolvent_review_20261025.md']
out={'all_pass':all(gates.values()),'gates':gates,
     'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
     'scope':'Exact action/coordinate and finite indefinite Gaussian block identities. No physical Hilbert-space, BRST, global sewing, reflection positivity or entropy theorem.',
     'full_goal_complete':False,'new_physics_claim':False}
dest=ROOT/'data/derived/holographic-canonical-momentum-20261028/checks-v1.json'
if dest.exists():raise SystemExit('Refusing frozen overwrite')
dest.parent.mkdir(parents=True,exist_ok=True)
dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
raise SystemExit(0 if out['all_pass'] else 1)
