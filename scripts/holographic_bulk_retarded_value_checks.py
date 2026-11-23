#!/usr/bin/env python3
"""Full operator check of the fractional forcing repair and weight scaling."""
import hashlib
import json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-retarded-value-20261026/checks-v1.json'
z,T=s.symbols('z T',positive=True);x=s.symbols('x',real=True);d=s.symbols('d')
D=1+s.sqrt(5);delta=D-3;U=s.Function('U')(x)
Bt=s.Matrix([[0,0,2,0,0],[0,0,0,2,0],[2,0,0,0,3],[0,2,0,0,0],[0,0,4,0,0]])
Bx=s.Matrix([[0,0,0,2,0],[0,0,2,0,0],[0,-2,0,0,0],[-2,0,0,0,3],[0,0,0,-4,0]])
C=s.diag(0,0,3,3,4);ev=s.Matrix([0,0,0,1,0]);eu=s.Matrix([0,0,0,0,1])
a=3*d/(2*D);q=a*T**(-delta)*s.diff(U,x)*z**(D+1)*ev
rad=-s.diff(q,z,2)+s.diff(q,z)/z+C*q/z**2
R=d*T**(-delta)*s.diff(U,x)*z**(2+delta)*Bx*eu
full=s.diff(q,T,2)-s.diff(q,x,2)+rad+(Bt*s.diff(q,T)+Bx*s.diff(q,x))/z
rest=a*(delta*(delta+1)*T**(-delta-2)*s.diff(U,x)*z**(D+1)*ev
        -T**(-delta)*s.diff(U,x,3)*z**(D+1)*ev
        -delta*T**(-delta-1)*s.diff(U,x)*z**D*Bt*ev
        +T**(-delta)*s.diff(U,x,2)*z**D*Bx*ev)
zero=lambda v:all(s.simplify(t)==0 for t in v)
beta=s.symbols('beta',real=True)
# For T^a z^b forcing, weighted L2 radial scaling is T^(a+b-beta).
scales=[(-delta-2)+(D+1)-beta,(-delta-1)+D-beta]
gates={
 'scalar_indicial_identity':s.simplify(3-(D+1)*(D-1)+2*D)==0,
 'fractional_radial_cancellation':zero(rad+R),
 'full_five_component_residual':zero(full+R-rest),
 'worst_time_scaling':all(s.simplify(v-(2-beta))==0 for v in scales),
 'adverse_omit_correction_detected':not zero(R),
 'boundary_exponent_improvement':bool(2<2+delta<3) and s.simplify((3-2*beta)+2-(5-2*beta))==0
}
paths=['scripts/holographic_bulk_retarded_value_checks.py','docs/holographic_bulk_retarded_value_argument_20261026.md',
       'docs/holographic_bulk_tangential_corner_domain_review_20261026.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'scope':'Exact fractional-repair operator identity and radial/time scaling. No retarded propagation theorem tested.',
 'actual_cap_propagation_proved':False,'new_physics_claim':False,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
if not report['all_pass']:print(json.dumps(report,indent=2));raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
