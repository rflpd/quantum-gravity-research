#!/usr/bin/env python3
"""Finite contour/gluing adverse controls, not a continuum sewing proof."""
from pathlib import Path
import hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
t=s.Matrix([1,1,1,0,0,0]);ptr=t*t.T/3;ptf=s.eye(6)-ptr
J=ptf+s.I*s.sqrt(2)*ptr;S=s.eye(6)-t*t.T/2
L=s.Matrix([[3,-1,0],[-1,4,-2],[0,-2,5]])
P=s.kronecker_product(L,s.eye(6))+s.kronecker_product(s.eye(3),ptf+4*ptr)
JG=s.kronecker_product(s.eye(3),J);SG=s.kronecker_product(s.eye(3),S)
interior=list(range(6))+list(range(12,18));seam=list(range(6,12))
order=interior+seam;Q=P.extract(order,order)
A=Q[:12,:12];B=Q[:12,12:];C=Q[12:,12:]
lam=C-B.T*A.inv()*B
E=(-A.inv()*B).col_join(s.eye(6))
GD=s.diag(A.inv(),s.zeros(6));glued=GD+E*lam.inv()*E.T
direct=Q.inv()
f=s.Matrix(list(range(1,19)));feff=E.T*f
source_direct=(f.T*direct*f)[0]/2
source_split=((f.T*GD*f)[0]+(feff.T*lam.inv()*feff)[0])/2
wrong=((f.T*GD*f)[0]+(f[12:,:].T*lam.inv()*f[12:,:])[0])/2
zero=lambda m:all(s.simplify(v)==0 for v in m)
gates={
 'parallel_trace_rotation_action':zero(JG.T*SG*P*JG-P),
 'bilinear_full_covariance':zero(JG*P.inv()*JG.T-P.inv()*SG.inv()),
 'Hermitian_covariance_different':not zero(JG*P.inv()*JG.conjugate().T-P.inv()*SG.inv()),
 'glued_inverse_two_sided':zero(Q*glued-s.eye(18)) and zero(glued*Q-s.eye(18)),
 'global_inverse_independent_comparison':zero(glued-direct),
 'induced_source_factorization':s.simplify(source_direct-source_split)==0,
 'discarded_induced_source_detected':s.simplify(source_direct-wrong)!=0,
 'no_independent_seam_state':not zero(GD+E*(lam+s.eye(6)).inv()*E.T-direct),
 'seam_covariance_is_inverse_DtN':zero(direct[12:,12:]-lam.inv()),
}
paths=['scripts/holographic_bulk_elliptic_gluing_checks.py','docs/holographic_bulk_elliptic_gluing_candidate_20261030.md']
r={'all_pass':all(gates.values()),'gates':gates,'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Finite positive matrix with six tensor slots, complex conformal cycle and full-seam Schur identity. Includes omitted-induced-source and extra-seam-weight adverse controls. No continuum domain, partial replica, BRST or entropy proof.',
 'full_goal_complete':False,'new_physics_claim':False}
out=ROOT/'data/derived/holographic-elliptic-gluing-20261030/checks-v1.json'
out.parent.mkdir(parents=True,exist_ok=True)
with out.open('x') as h:json.dump(r,h,indent=2);h.write('\n')
print(json.dumps(r,indent=2))
raise SystemExit(0 if r['all_pass'] else 1)
