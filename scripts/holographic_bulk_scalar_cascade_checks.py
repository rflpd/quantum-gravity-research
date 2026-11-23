#!/usr/bin/env python3
"""Exact tail-measure exponents and homogeneous double-divergence identity."""
import hashlib
import json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-scalar-cascade-20261026/checks-v1.json'
T,x,z=s.symbols('T x z',real=True,positive=True)
a,b,vt,vx,U=[s.Function(n)(T,x,z) for n in ['a','b','vt','vx','U']]
q=s.Matrix([a,b,vt,vx,U])
Bt=s.Matrix([[0,0,2,0,0],[0,0,0,2,0],[2,0,0,0,3],[0,2,0,0,0],[0,0,4,0,0]])
Bx=s.Matrix([[0,0,0,2,0],[0,0,2,0,0],[0,-2,0,0,0],[-2,0,0,0,3],[0,0,0,-4,0]])
C=s.diag(0,0,3,3,4)
qtt=s.diff(q,x,2)+s.diff(q,z,2)-s.diff(q,z)/z-(Bt*s.diff(q,T)+Bx*s.diff(q,x))/z-C*q/z**2
wT=-s.diff(a,T)+s.diff(b,x)+s.diff(vt,z)-3*vt/z-s.diff(U,T)/2
wx=-s.diff(b,T)+s.diff(a,x)+s.diff(vx,z)-3*vx/z-s.diff(U,x)/2
wz=-s.diff(vt,T)+s.diff(vx,x)+s.diff(U,z)-3*U/z
chi=z**2*(-s.diff(wT,T)+s.diff(wx,x)+s.diff(wz,z)-wz/z)
chi=chi.subs({s.diff(a,T,2):qtt[0],s.diff(U,T,2):qtt[4]})
expected=z**2*(s.diff(a,z,2)+2*s.diff(a,x,2)-s.diff(a,z)/z-2*s.diff(b,T,x)-2*s.diff(vt,T,z)
 +2*s.diff(vx,x,z)-4*s.diff(vx,x)/z+s.Rational(3,2)*s.diff(U,z,2)-s.Rational(9,2)*s.diff(U,z)/z+4*U/z**2)
p=s.symbols('p',real=True);S,Cv,Hu,D,L=s.symbols('S Cv Hu D L',positive=True)
weight=(S/Cv)**(3*p)*Hu**(-3*p)*L**(2*p)*(S/D)**(3-s.Rational(5,2)*p)*Cv/S**3
target=S**(p/2)*Cv**(1-3*p)*Hu**(-3*p)*D**(s.Rational(5,2)*p-3)*L**(2*p)
eta,sigma=s.symbols('eta sigma',positive=True)
gates={
 'double_divergence_after_tensor_equation':s.simplify(chi-expected)==0,
 'flat_volume_weight_exponents':s.simplify(s.powdenest(weight/target,force=True)-1)==0,
 'time_split_same_power':s.simplify((s.Rational(5,2)*p-3)+p-(2*p+s.Rational(3,2)*p-3))==0,
 'post_time_v_and_u_exponents':s.simplify((1-3*p)+(s.Rational(7,2)*p-3)-(p/2-2))==0 and s.simplify(-3*p+(s.Rational(7,2)*p-3)-(p/2-3))==0,
 'dyadic_initial_graph_margins':s.simplify(s.Rational(7,2)+eta+s.Rational(1,2)-(4+sigma)-(eta-sigma))==0 and s.simplify(s.Rational(5,2)+eta+s.Rational(1,2)-(3+sigma)-(eta-sigma))==0,
 'adverse_omit_volume_jacobian_detected':s.simplify(s.powdenest(weight/(S/D)**3/target,force=True)-1)!=0
}
paths=['scripts/holographic_bulk_scalar_cascade_checks.py','docs/holographic_bulk_scalar_cascade_argument_20261026.md',
 'docs/holographic_bulk_retarded_value_action_review_20261026.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'scope':'Exact operator/measure/exponent identities, not scalar graph transplantation or full propagation.',
 'cross_index_mapping_proved':False,'actual_cap_TD8_proved':False,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
if not report['all_pass']:print(json.dumps(report,indent=2));raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
 if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
