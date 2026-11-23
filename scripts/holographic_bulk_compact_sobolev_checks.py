#!/usr/bin/env python3
"""Exact chart/source and Holder checks; no substitute for domain review."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-compact-sobolev-20261028/checks-v1.json'
a,y,b,c=s.symbols('a y b c',positive=True)
cos=lambda v:(v+1/v)/2
sin=lambda v:(v-1/v)/2
D=cos(b)*cos(c)+cos(y)
chart=s.Matrix([a*sin(y)/D,a*cos(b)*sin(c)/D,a*sin(b)/D])
# Columns correspond to (t,u,v); their exponential variables are (y,c,b).
matrix=s.Matrix.hstack(*(chart.diff(v)*v for v in (y,c,b))).applyfunc(s.cancel)
# Rational-function arithmetic avoids expansion of uncancelled chart fractions.
from sympy.polys.matrices import DomainMatrix
J=DomainMatrix.from_Matrix(matrix).to_field().det().as_expr()
expected=a**3*cos(b)/D**3
jratio=s.factor(J/expected)
x,Y,z=s.symbols('x Y z',real=True)
P=(a*a-x*x-Y*Y-z*z)**2+4*a*a*Y*Y
kill=s.Matrix([x*Y/a,(a*a+Y*Y-x*x-z*z)/(2*a),z*Y/a])
ps,F,Fd,Pd=s.symbols('P F Fd Pd',positive=True)
Qd=s.sqrt(2*s.pi)*(2*a)**(-s.Rational(5,2))*(ps**s.Rational(5,4)*Fd+s.Rational(5,4)*ps**s.Rational(1,4)*F*Pd)
lhs=2*a*ps**(-s.Rational(1,2))*Qd**2
rhs=s.pi/(8*a**4)*(ps*Fd+s.Rational(5,4)*F*Pd)**2
sig=s.symbols('sigma',positive=True)
ss=s.Rational(1,2)-sig/6
r=6/(3-2*sig)
p=2/(1-ss)
q=1/ss
gates={
 'absolute_full_lorentzian_chart_jacobian':jratio in (s.Integer(1),s.Integer(-1)),
 'euclidean_angular_killing_norm':s.simplify(kill.dot(kill)-P/(4*a*a))==0,
 'source_spatial_gradient_coefficient':s.simplify(lhs-rhs)==0,
 'holder_all_minimal_stress_factors':s.simplify(1/q+2/p-1)==0,
 'chosen_source_order_above_metric_dual_threshold':s.simplify(ss-1/r-sig/6)==0,
 'chosen_source_order_below_jump_threshold':s.simplify(s.Rational(1,2)-ss-sig/6)==0,
 'strict_time_decay_margin_sigma':s.simplify(s.Rational(3,2)-3/r-sig)==0,
 'adverse_missing_jacobian_power_detected':s.simplify(s.Rational(3,2)-2/r-sig)!=0,
}
paths=['scripts/holographic_bulk_compact_sobolev_checks.py',
       'docs/holographic_bulk_compact_sobolev_argument_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'jacobian_orientation_ratio':str(jratio),
 'chosen_orders':{'source_s':'1/2-sigma/6','metric_r':'6/(3-2sigma)','compact_q':'1/source_s','range':'0<sigma<sqrt(5)-2'},
 'scope':'Exact coordinate Jacobian, angular Killing norm, source gradient coefficient and Holder/exponent identities with an adverse Jacobian power. Does not certify Sobolev domains, functional extension, physical normalization, entropy or novelty.',
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
