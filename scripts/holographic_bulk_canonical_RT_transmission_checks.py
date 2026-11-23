#!/usr/bin/env python3
"""Fixed-face frame/Wick/current controls, not a quantum sewing theorem."""
import hashlib, json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
angle=s.symbols('angle',real=True)
c,ss=s.cos(angle),s.sin(angle)
m=s.Matrix([c,ss]); e=s.Matrix([-ss,c])
u,a,b,d=s.symbols('u a b d')
Q=s.Matrix([[a,b],[b,d]])
db=s.Matrix(s.symbols('dbz dbx'))
coord=(m.T*((u+s.trace(Q))*s.eye(2)-2*Q)*db)[0]
physical=(u-(m.T*Q*m)[0]+(e.T*Q*e)[0])*(m.dot(db))-2*(m.T*Q*e)[0]*e.dot(db)
# h order: nn,mm,ee,nm,ne,me; all densities below carry 1/(4kappa).
h1=s.symbols('a_nn a_mm a_ee a_nm a_ne a_me')
h2=s.symbols('b_nn b_mm b_ee b_nm b_ne b_me')
def bE(h,dh):return (h[0]-h[1]+h[2])*dh[3]-2*h[5]*dh[4]
def bL(h,dh):return -(h[0]+h[1]-h[2])*dh[3]-2*h[5]*dh[4]
def wick(h):return (-h[0],h[1],h[2],-s.I*h[3],-s.I*h[4],h[5])
def face(h,k):return s.expand(-(bL(k,h)-bL(h,k)))
def corner(h,k):return 2*(h[3]*k[2]-k[3]*h[2])
def target(h,k):return h[3]*(k[0]+k[1]+k[2])-k[3]*(h[0]+h[1]+h[2])+2*(h[4]*k[5]-k[4]*h[5])
def flip(h):return (h[0],h[1],h[2],-h[3],-h[4],h[5])
full=s.expand(face(h1,h2)+corner(h1,h2))
joint_from_potential=4*((h1[2]/2)*(-h2[3])-(h2[2]/2)*(-h1[3]))
gates={
    'arbitrary_spatial_frame_rotation':s.trigsimp(s.expand(coord-physical))==0,
    'Euclidean_to_Lorentzian_one_form':s.expand(s.I*bE(wick(h1),wick(h2))-bL(h1,h2))==0,
    'original_joint_potential_coefficient':s.expand(joint_from_potential-corner(h1,h2))==0,
    'full_fixed_face_J13_match':s.expand(full-target(h1,h2))==0,
    'ordered_two_form_antisymmetry':s.expand(full+face(h2,h1)+corner(h2,h1))==0,
    'matched_opposite_orientation_cancellation':s.expand(full+face(flip(h1),flip(h2))+corner(flip(h1),flip(h2)))==0,
    'edge_one_form_opposite_orientation':s.expand(bL(h1,h2)+bL(flip(h1),flip(h2)))==0,
    'omitting_joint_rejected':s.expand(face(h1,h2)-target(h1,h2))!=0,
    'double_joint_rejected':s.expand(face(h1,h2)+2*corner(h1,h2)-target(h1,h2))!=0,
}
paths=['scripts/holographic_bulk_canonical_RT_transmission_checks.py',
       'docs/holographic_bulk_canonical_RT_transmission_argument_20261028.md',
       'docs/holographic_bulk_canonical_momentum_argument_20261028.md',
       'docs/holographic_bulk_harmonic_join_review_20261025.md',
       'docs/holographic_bulk_edge_phase_space_sewing_review_20261025.md']
out={'all_pass':all(gates.values()),'gates':gates,
     'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
     'scope':'Exact fixed-background frame, Wick, corner and opposite-orientation identities. Does not construct physical replica matching, a moving cut, constrained quantum measure or entropy.',
     'full_goal_complete':False,'new_physics_claim':False}
dest=ROOT/'data/derived/holographic-canonical-RT-transmission-20261028/checks-v1.json'
if dest.exists():raise SystemExit('Refusing frozen overwrite')
dest.parent.mkdir(parents=True,exist_ok=True)
dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
raise SystemExit(0 if out['all_pass'] else 1)
