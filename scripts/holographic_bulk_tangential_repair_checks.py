#!/usr/bin/env python3
"""Direct full-operator check of the post-front boundary residual repair."""
import hashlib
import json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-tangential-corner-20261026/repair-checks-v1.json'
T,z=s.symbols('T z',positive=True);x=s.symbols('x',real=True)
A,B,D=s.symbols('A B D');U=s.Function('U')(x)
Bt=s.Matrix([[0,0,2,0,0],[0,0,0,2,0],[2,0,0,0,3],[0,2,0,0,0],[0,0,4,0,0]])
Bx=s.Matrix([[0,0,0,2,0],[0,0,2,0,0],[0,-2,0,0,0],[-2,0,0,0,3],[0,0,0,-4,0]])
C=s.diag(0,0,3,3,4);I4=C-8*s.eye(5)
a=s.Matrix([A,0,0,0,0]);b=s.Matrix([0,0,B,0,0]);c=s.Matrix([0,0,D,0,0])
R1=T*s.diff(U,x)*Bx*a
R2L=-s.diff(U,x)*Bx*b
R20=s.diff(U,x)*Bx*c-T*s.diff(U,x,2)*a
V=R1/4
P2L=R2L+Bt*s.diff(V,T)+Bx*s.diff(V,x)
P20=R20-Bt*V/T
WL=-I4.inv()*P2L;W0=I4.inv()*(6*WL-P20)
ell=s.log(z)-s.log(T)
q=z**3*ell*V+z**4*(ell*WL+W0)
def op(q):return s.diff(q,T,2)-s.diff(q,x,2)-s.diff(q,z,2)+s.diff(q,z)/z+(Bt*s.diff(q,T)+Bx*s.diff(q,x))/z+C*q/z**2
res=op(q)+z*R1+z**2*(ell*R2L+R20)
coeff=lambda v,n:s.Matrix([s.simplify(s.expand(j).coeff(z,n)) for j in v])
bad=op(q)-Bt*s.diff(z**3*ell*V,T)/z+z*R1+z**2*(ell*R2L+R20)
gates={'order_z_cancellation':coeff(res,1)==s.zeros(5,1),
       'order_z2_including_logs_cancellation':coeff(res,2)==s.zeros(5,1),
       'no_lower_powers':all(coeff(res,n)==s.zeros(5,1) for n in [-2,-1,0]),
       'adverse_omit_time_connection_detected':coeff(bad,2)!=s.zeros(5,1),
       'order4_indicial_invertible':I4.det()!=0}
paths=['scripts/holographic_bulk_tangential_repair_checks.py']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'scope':'Direct five-component operator cancellation of z and z2 residuals. Does not test weighted bounds, cutoff commutators, or retarded propagation.',
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
OUT.parent.mkdir(parents=True,exist_ok=True)
if not report['all_pass']:print(json.dumps(report,indent=2));raise SystemExit(1)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
