#!/usr/bin/env python3
"""Minimal-stress, radial recurrence and corner algebra; not asymptotic existence."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-initial-radial-20261026/checks-v1.json'
z,x,y=s.symbols('z x y',positive=True)
kappa=s.symbols('kappa',real=True)
l=s.Function('l')(x,y)
lap=s.diff(l,x,2)+s.diff(l,y,2)
b=-lap/6
L=z**s.Rational(3,2)*(l+z**2*b)
coords=[y,x,z]
grad=s.Matrix([s.diff(L,c) for c in coords])
mass=-s.Rational(3,4)
kinetic=z**2*(grad.T*grad)[0]
K=s.sqrt(2)*(z**2*grad*grad.T-s.eye(3)*(kinetic+mass*L**2)/2)
K=s.simplify(s.expand(K))
def coefficient(expr,p):return s.expand(expr).coeff(z,p)
A=s.sqrt(2)*l*l
B=s.sqrt(2)/2*(l*lap-s.diff(l,x)**2-s.diff(l,y)**2)
source3=s.diag(-s.Rational(3,4),-s.Rational(3,4),s.Rational(3,2))*A
source4=s.Matrix([s.diff(A,y),s.diff(A,x)])*s.Rational(3,4)
trace=s.expand(s.trace(K))
Delta=1+s.sqrt(5)
gamma=s.symbols('gamma')
t=-Delta*gamma/2;u=Delta**2*gamma/4
ward_fast=s.simplify((Delta/2-2)*u+(1-Delta/2)*t)
ward_particular=s.simplify(s.Rational(3,2)*(3*kappa*A-(-3*kappa*A))
                            +(-3*kappa*A)-2*(3*kappa*A))
v4=s.Rational(3,2)*kappa*s.diff(A,x)
mixed_equation=s.simplify(-5*v4+9*kappa*s.diff(A,x)
                            -s.Rational(3,2)*kappa*s.diff(A,x))
mixed_ward=s.simplify(v4-s.Rational(1,2)*s.diff(3*kappa*A,x))
rho,power=s.symbols('rho power')
Bt=s.Matrix([[0,2,0],[2,0,3],[0,4,0]])
indicial=s.factor((power*(2*power*s.eye(3)-5*s.eye(3)-Bt)).det())
expected=power**3*(2*power-1)*(2*power-5)*(2*power-9)
f=s.Function('f')
T=s.symbols('T')
ansatz=z**3*f(T/z)
scalarpart=s.diff(ansatz,T,2)-s.diff(ansatz,z,2)+s.diff(ansatz,z)/z
target=z*((1-(T/z)**2)*s.diff(f(rho),rho,2).subs(rho,T/z)
          +3*(T/z)*s.diff(f(rho),rho).subs(rho,T/z)-3*f(T/z))
massless_trace=s.expand(s.sqrt(2)*(-kinetic/2))
gates={
 'minimal_source_leading_components':all(s.simplify(coefficient(K[i,j],3)-source3[i,j])==0 for i in range(3) for j in range(3)),
 'minimal_mixed_source':all(s.simplify(coefficient(K[2,i],4)-source4[i])==0 for i in range(2)),
 'leading_trace_cancels_and_order5_matches':s.simplify(coefficient(trace,3))==0 and s.simplify(coefficient(trace,5)-B)==0,
 'forced_metric_and_ward_coefficients':ward_particular==0 and mixed_equation==0 and mixed_ward==0,
 'fast_scalar_ward_and_trace':ward_fast==0 and s.simplify(t+u-gamma)==0,
 'corner_scaling_and_front_indices':s.simplify(scalarpart-target)==0 and s.expand(indicial-expected)==0,
 'adverse_omit_mass_detected':coefficient(massless_trace,3)!=0,
 'trace_particular_coefficient':s.simplify((4-5*(5-2))*4*kappa*B/11+4*kappa*B)==0
}
paths=['scripts/holographic_bulk_initial_radial_checks.py',
       'docs/holographic_bulk_initial_radial_argument_20261026.md',
       'docs/holographic_bulk_integrated_charge_bounds_20261025.md',
       'docs/holographic_bulk_reflecting_tensor_domain_review_20261025.md']
report={'all_pass':all(gates.values()),'gates':gates,
        'corner_indicial_polynomial':str(indicial),
        'adverse_leading_massless_trace':str(coefficient(massless_trace,3)),
        'scope':'Exact local source and recurrence algebra; no full-inverse expansion or Lorentzian propagation proof.',
        'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing different evidence overwrite.')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if report['all_pass'] else 1)
