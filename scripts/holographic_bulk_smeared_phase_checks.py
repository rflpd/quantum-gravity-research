#!/usr/bin/env python3
"""Exact finite controls for SP1--3, not a cut or convergence proof."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
t=s.Matrix([1,1,1,0,0,0]); eye=s.eye(6)
ptr=t*t.T/3; ptf=eye-ptr
A=eye-t*t.T/2
W=ptf+s.I*ptr/s.sqrt(2)
D=s.diag(2,3,-4,5,6,7)
S=s.Matrix([[1,2,0,0,0,0],[0,1,1,0,0,0],
            [0,0,1,1,0,0],[0,0,0,1,1,0],
            [0,0,0,0,1,1],[1,0,0,0,0,1]])
zero=s.zeros(6)
T=eye.row_join(zero).col_join((s.I*S).row_join(W))
G=s.simplify(T*s.diag(D,eye)*T.T)
expected=D.row_join(s.I*D*S.T).col_join((s.I*S*D).row_join(A-S*D*S.T))
L=s.zeros(2,12);L[0,0]=1;L[0,7]=1;L[1,2]=1;L[1,9]=1
u=L[:,:6];v=L[:,6:];j=u+s.I*v*S
C=s.simplify(L*G*L.T)
B=G[:6,:]*L.T
joint=D.row_join(B).col_join(B.T.row_join(C))
shear=s.eye(6).row_join(-B*C.inv()).col_join(s.zeros(2,6).row_join(s.eye(2)))
target=s.diag(D-B*C.inv()*B.T,C)
K=s.Matrix([1,2,3,4,5,6])
gates={
 'bilinear_contact_square_root':s.simplify(W*W.T-A)==zero,
 'Hermitian_root_is_different':s.simplify(W*W.conjugate().T-A)!=zero,
 'full_phase_blocks_with_contact':s.simplify(G-expected)==s.zeros(12),
 'smeared_observation_contact':s.simplify(C-j*D*j.T-v*A*v.T)==s.zeros(2),
 'half_vertex_mean':s.simplify(L*G[:,:6]*K/2-j*D*K/2)==s.zeros(2,1),
 'chosen_observation_block_nonsingular':C.det()!=0,
 'Schur_block_identity':s.simplify(shear*joint*shear.T-target)==s.zeros(8),
 'isotropic_nonzero_observation':(s.Matrix([[1,s.I]])*s.Matrix([1,s.I]))[0]==0
       and (s.Matrix([[1,s.I]])*s.Matrix([1,-s.I]))[0]==2,
}
paths=['docs/holographic_bulk_smeared_phase_Gaussian_candidate_20261028.md',
 'scripts/holographic_bulk_smeared_phase_checks.py',
 'docs/holographic_bulk_global_BRST_Gaussian_argument_20261028.md',
 'docs/holographic_bulk_canonical_momentum_argument_20261028.md']
report={'all_pass':all(gates.values()),'gates':gates,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Finite exact algebra only; no continuum estimates, physical conditioning, sharp cut, replica or entropy proof. Candidate unreviewed.',
 'full_goal_complete':False,'new_physics_claim':False}
out=ROOT/'data/derived/holographic-smeared-phase-20261028/checks-v1.json'
out.parent.mkdir(parents=True,exist_ok=True)
with out.open('x') as f:json.dump(report,f,indent=2);f.write('\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if report['all_pass'] else 1)
