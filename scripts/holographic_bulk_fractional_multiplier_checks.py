#!/usr/bin/env python3
"""Exact differential identities supporting the fractional multiplier proof."""
import hashlib
import json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-fractional-multiplier-20261026/checks-v1.json'
x=s.symbols('x',real=True);z=s.symbols('z',positive=True)
nu,t,y=s.symbols('nu t y',real=True);f=s.Function('f')(x,z)
A=lambda v:s.diff(v,z)-(nu+s.Rational(1,2))*v/z
Ast=lambda v:-s.diff(v,z)-(nu+s.Rational(1,2))*v/z
L=lambda v,n:-s.diff(v,z,2)+(n*n-s.Rational(1,4))*v/z**2
B=lambda v,n:v-s.diff(v,x,2)+L(v,n)
phase=z**(1-t+s.I*y)
phase_rhs=phase*A(f)+(nu+s.Rational(3,2)-t+s.I*y)*z**(-t+s.I*y)*f
bx=s.Function('b')(x);fast=z**(nu+s.Rational(1,2))*bx
delta=s.sqrt(5)-2;p=s.sqrt(5)-s.Rational(5,2)
badA=lambda v:s.diff(v,z)+(nu+s.Rational(1,2))*v/z
gates={
 'closed_factor_differential_identity_AstarA':s.simplify(Ast(A(f))-L(f,nu))==0,
 'partner_factor_differential_identity_AAstar':s.simplify(A(Ast(f))-L(f,nu+1))==0,
 'full_x_radial_intertwiner':s.simplify(A(B(f,nu))-B(A(f),nu+1))==0,
 'complex_weight_derivative':s.simplify(s.diff(phase*f,z)-phase_rhs)==0,
 'fast_branch_remains_under_generator':s.simplify(B(fast,nu)-z**(nu+s.Rational(1,2))*(bx-s.diff(bx,x,2)))==0,
 'endpoint_fractional_power':s.simplify(2*p-2*delta+1)==0 and bool(0<delta<1),
 'adverse_wrong_darboux_sign_detected':s.simplify(badA(B(f,nu))-B(badA(f),nu+1))!=0
}
paths=['scripts/holographic_bulk_fractional_multiplier_checks.py','docs/holographic_bulk_fractional_multiplier_argument_20261026.md',
 'data/derived/holographic-fractional-multiplier-20261026/1505.02958.pdf',
 'data/derived/holographic-fractional-multiplier-20261026/1505.02958.txt',
 'data/derived/holographic-fractional-multiplier-20261026/retrieval-v1.json']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'scope':'Exact factor, intertwining, phase and endpoint-power algebra. Analytic interpolation, closure, and cascade estimates require the written proofs and reviews.',
 'sigma_open_upper_limit':str(delta),'physical_entropy_computed':False,'new_physics_claim':False,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
if not report['all_pass']:print(json.dumps(report,indent=2));raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
 if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
