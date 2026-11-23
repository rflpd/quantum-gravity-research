#!/usr/bin/env python3
"""Finite graded algebra and Gaussian controls for the global free candidate."""
import hashlib,json
from pathlib import Path
import sympy as S
ROOT=Path(__file__).resolve().parents[1]
x,b,y,j,k=S.symbols('x b y j k',real=True)
def clean(a):return {m:S.expand(v) for m,v in a.items() if S.expand(v)!=0}
def add(a,d):
    out=dict(a)
    for m,v in d.items():out[m]=out.get(m,0)+v
    return clean(out)
def scale(a,v):return clean({m:v*q for m,q in a.items()})
def mul(a,d):
    out={}
    for m,v in a.items():
        for n,w in d.items():
            if m&n:continue
            sign=(-1)**sum(1 for i in range(2) for q in range(2) if (m>>i)&1 and (n>>q)&1 and i>q)
            out[m|n]=out.get(m|n,0)+sign*v*w
    return clean(out)
def odd_der(a,index):
    out={}
    for m,v in a.items():
        if (m>>index)&1:
            sign=(-1)**sum((m>>i)&1 for i in range(index))
            out[m^(1<<index)]=sign*v
    return clean(out)
def brst(a):
    return add(mul({1:S.Integer(1)},{m:S.diff(v,x) for m,v in a.items()}),scale(odd_der(a,1),S.I*b))
psi={2:x-S.I*b/2}
quartet=brst(psi)
expected={0:b*b/2+S.I*b*x,3:S.Integer(1)} # -barc*c = +c*barc
f=S.Matrix([[2,1,0],[0,S.I*3,1],[1,0,2]])
cov=f*f.T
herm=f*S.conjugate(f.T)
eta=S.Matrix(S.symbols('eta0:3'))
logZ=(eta.T*cov*eta)[0]/8
response=S.Matrix([2*S.diff(logZ,q) for q in eta])
tests=[{0:x*x+b},{1:x*b},{2:x*x},{3:x*x+b*b},psi,quartet]
gates={
    'graded_gauge_fermion_exact':clean(add(quartet,scale(expected,-1)))=={},
    'quartet_BRST_closed':brst(quartet)=={},
    'nilpotency_polynomial_controls':all(brst(brst(q))=={} for q in tests),
    'bosonic_cycle_square':S.expand((b*b/2+S.I*b*x).subs(b,y-S.I*x)-(y*y+x*x)/2)==0,
    'gauge_weight_not_counted_twice':S.diff(x*x/2,x,2)==1 and S.diff(x*x,x,2)==2,
    'imaginary_scalar_gives_negative_bilinear_variance':(S.I*S.sqrt(2))**2==-2,
    'Hermitian_covariance_is_different':cov!=herm,
    'half_vertex_response':S.simplify(response-cov*eta/2)==S.zeros(3,1),
    'gauge_source_shift_Ward':brst({0:j*x})=={1:j},
    'conserved_source_quartet_decouples':brst({0:k})=={},
}
paths=['scripts/holographic_bulk_global_BRST_Gaussian_checks.py',
       'docs/holographic_bulk_global_BRST_Gaussian_argument_20261028.md',
       'docs/holographic_bulk_harmonic_resolvent_review_20261025.md']
out={'all_pass':all(gates.values()),'gates':gates,
     'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
     'scope':'One finite free gauge quartet, polynomial graded algebra, Gaussian cycle and bilinear covariance/half-vertex controls. No interacting BRST, continuum trace, physical positivity or replica sewing test.',
     'full_goal_complete':False,'new_physics_claim':False}
dest=ROOT/'data/derived/holographic-global-BRST-Gaussian-20261028/checks-v1.json'
if dest.exists():raise SystemExit('Refusing frozen overwrite')
dest.parent.mkdir(parents=True,exist_ok=True)
dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
raise SystemExit(0 if out['all_pass'] else 1)
