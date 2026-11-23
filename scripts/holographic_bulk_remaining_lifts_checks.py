#!/usr/bin/env python3
"""Exact scalar-Hessian component checks; graph domains require separate proof."""
import hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-remaining-lifts-20261026/checks-work-v1.json'
T,x=s.symbols('T x',real=True);z=s.symbols('z',positive=True)
u=s.Function('u')(T,x,z);tau=s.sqrt(z)*u
coords=[T,x,z];eta=s.diag(-1,1,1)
ginv=z*z*eta;g=eta/(z*z)
Gamma=[[[sum(ginv[c,d]*(s.diff(g[d,b],coords[a])+s.diff(g[d,a],coords[b])-s.diff(g[a,b],coords[d]))/2 for d in range(3)) for b in range(3)] for a in range(3)] for c in range(3)]
H=s.Matrix(3,3,lambda a,b:s.diff(tau,coords[a],coords[b])-sum(Gamma[c][a][b]*s.diff(tau,coords[c]) for c in range(3)))
q=z*z*H/4-eta*tau/3
U=q[2,2];V=q[:2,2];tantrace=-q[0,0]+q[1,1]
A=q[:2,:2]-s.diag(-1,1)*tantrace/2
boxeta=-s.diff(u,T,2)+s.diff(u,x,2)
rhsU=s.diff(u,z,2)/4+s.diff(u,z)/(2*z)-s.Rational(13,48)*u/z**2
rhsV=s.Matrix([z*s.diff(u,v,z)/4+s.Rational(3,8)*s.diff(u,v) for v in [T,x]])
rhsA=s.Matrix(2,2,lambda a,b:z*z*(s.diff(u,coords[a],coords[b])-eta[a,b]*boxeta/2)/4)
eq=s.diff(u,x,2)+s.diff(u,z,2)-s.Rational(19,4)*u/z**2
traceq=-q[0,0]+q[1,1]+q[2,2]
nu=s.sqrt(5);gam=s.Function('gamma')(x);fast=z**(nu+s.Rational(1,2))*gam
rad=-s.diff(fast,z,2)+(nu*nu-s.Rational(1,4))*fast/z**2
def zero(v):
 return all(s.simplify(t)==0 for t in v) if isinstance(v,s.MatrixBase) else s.simplify(v)==0
gates={
 'covariant_radial_hessian_component':zero(U/z**s.Rational(5,2)-rhsU),
 'both_covariant_mixed_hessian_components':zero(V/z**s.Rational(3,2)-rhsV),
 'all_tangential_tracefree_hessian_components':zero(A/s.sqrt(z)-rhsA),
 'tensor_trace_vanishes_on_mass_four_scalar_equation':zero(traceq.subs(s.diff(u,T,2),eq)),
 'normalized_fast_radial_root_is_annihilated':zero(rad),
 'adverse_radial_sign_error_detected':not zero(U/z**s.Rational(5,2)-(rhsU+s.Rational(13,24)*u/z**2)),
}
paths=['scripts/holographic_bulk_remaining_lifts_checks.py','docs/holographic_bulk_remaining_lifts_argument_20261026.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'scope':'Exact Christoffel/Hessian components, scalar-equation trace, fast-root annihilation, and adverse sign. This does not prove graph-domain membership, kernel identification, actual-cap assembly or entropy.',
 'full_goal_complete':False,'new_physics_claim':False,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
if not report['all_pass']:print(json.dumps(report,indent=2));raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
 if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
