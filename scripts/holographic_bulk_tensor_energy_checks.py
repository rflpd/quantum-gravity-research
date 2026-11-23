#!/usr/bin/env python3
"""Exact tensor algebra checks; not a propagation theorem or entropy result."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-tensor-energy-20261026/checks-v1.json'
INPUTS=['docs/holographic_bulk_tensor_energy_argument_20261026.md',
        'docs/holographic_bulk_reflecting_tensor_domain_review_20261025.md']
z,pt,px=s.symbols('z pt px',positive=True)
a,b,vt,vx,tb,u=s.symbols('a b vt vx tb u')
y=s.Matrix([a,b,vt,vx,tb,u])
eta=s.diag(-1,1,1)
q=s.Matrix([[a-tb/2,b,vt],[b,a+tb/2,vx],[vt,vx,u]])
h=q/z**2
def delta(i,j): return int(i==j)
def gamma(c,i,j):
    return -(delta(i,2)*delta(c,j)+delta(j,2)*delta(c,i)
             -eta[i,j]*eta[c,2])/z
def deriv(i,v):
    return [lambda:pt*v,lambda:px*v,lambda:s.diff(v,z)][i]()
nabla=[s.Matrix(3,3,lambda i,j:deriv(k,h[i,j])-sum(
    gamma(c,k,i)*h[c,j]+gamma(c,k,j)*h[i,c] for c in range(3)))
    for k in range(3)]
box=s.zeros(3)
for k in range(3):
    second=s.Matrix(3,3,lambda i,j:deriv(k,nabla[k][i,j])-sum(
        gamma(c,k,k)*nabla[c][i,j]+gamma(c,k,i)*nabla[k][c,j]
        +gamma(c,k,j)*nabla[k][i,c] for c in range(3)))
    box+=z**2*eta[k,k]*second
out=s.simplify(z**2*(-box-2*h+2*eta*(tb+u)/z**2))
out_y=s.Matrix([(out[0,0]+out[1,1])/2,out[0,1],out[2,0],
                out[2,1],-out[0,0]+out[1,1],out[2,2]])
direct=s.simplify(out_y.jacobian(y))
Bt=s.Matrix([[0,0,2,0,0,0],[0,0,0,2,0,0],[2,0,0,0,-1,2],
             [0,2,0,0,0,0],[0,0,-4,0,0,0],[0,0,4,0,0,0]])
Bx=s.Matrix([[0,0,0,2,0,0],[0,0,2,0,0,0],[0,-2,0,0,0,0],
             [-2,0,0,0,-1,2],[0,0,0,4,0,0],[0,0,0,-4,0,0]])
C=s.diag(0,0,3,3,4,4)
target=z**2*(pt**2-px**2)*s.eye(6)+z*pt*Bt+z*px*Bx+C
W=s.diag(1,1,1,1,s.Rational(1,4),s.Rational(1,2))
G=s.diag(1,-1,-1,1,s.Rational(1,4),s.Rational(1,2))
B=Bt+Bx
sigma=s.symbols('sigma',real=True)
e=s.eye(6)[:,0]
A=sum(((-sigma/2)**j/s.factorial(j)*B**j*e for j in range(5)),s.zeros(6,1))
claimed=s.Matrix([1+sigma**4/2,sigma**4/2,-sigma**3-sigma,
                  -sigma**3+sigma,-2*sigma**2,2*sigma**2])
norm=s.expand((A.T*W*A)[0])
bad=Bt.copy(); bad[2,4]=0
gates={
 'direct_covariant_operator':s.simplify(direct-target)==s.zeros(6),
 'positive_and_indefinite_adjoint_relations':bool(W*Bt==Bt.T*W and
     W*Bx==-Bx.T*W and G*Bt==-Bt.T*G and G*Bx==-Bx.T*G),
 'null_nilpotency':[(B**j).rank() for j in range(1,6)]==[4,3,2,1,0],
 'transport_solution':bool(s.simplify(A-claimed)==s.zeros(6,1) and
     s.simplify(2*s.diff(A,sigma)+B*A)==s.zeros(6,1)),
 'norm_amplification':bool(norm==1+2*sigma**2+4*sigma**4+2*sigma**6+sigma**8/2
     and s.expand((A.T*G*A)[0])==1),
 'adverse_trace_deletion_detected':s.simplify(direct-(target+z*pt*(bad-Bt)))!=s.zeros(6)
}
paths=INPUTS+[str(Path(__file__).resolve().relative_to(ROOT))]
report={'all_pass':all(gates.values()),'gates':gates,
        'scope':'Exact operator and transport algebra only; no PDE estimate, actual cap or entropy.',
        'positive_norm_polynomial':str(norm),
        'sample_squared_norms':{str(v):float(norm.subs(sigma,v)) for v in [0,1,2,4,8]},
        'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
DEST.parent.mkdir(parents=True,exist_ok=True)
if DEST.exists():
    old=json.loads(DEST.read_text())
    if old!=report: raise SystemExit('Refusing to overwrite different evidence.')
else: DEST.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if report['all_pass'] else 1)
