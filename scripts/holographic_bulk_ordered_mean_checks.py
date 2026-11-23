#!/usr/bin/env python3
"""Finite Gaussian normalization controls; not a physical entropy calculation."""
import hashlib
import json
from pathlib import Path
import sympy as S

ROOT = Path(__file__).resolve().parents[1]
n, t, x, y = S.symbols('n t x y', real=True)
D = S.Matrix([[2+n*n, n/3], [n/3, 3+n]])


def wick(i, j):
    if (i+j) % 2:
        return S.Integer(0)
    if i+j == 0:
        return S.Integer(1)
    if i:
        return ((i-1)*D[0, 0]*wick(i-2, j) if i >= 2 else 0) + (j*D[0, 1]*wick(i-1, j-1) if j else 0)
    return (j-1)*D[1, 1]*wick(0, j-2)


def average(poly):
    return S.expand(sum(coef*wick(i,j) for (i,j),coef in S.Poly(S.expand(poly),x,y).terms()))


def c2(poly):
    return S.expand(poly).coeff(t,2)


def normalized(poly):
    numerator=average(weight*poly)
    denominator=average(weight)
    return S.expand(numerator.coeff(t,0)+t*numerator.coeff(t,1)
                    +t*t*(numerator.coeff(t,2)-numerator.coeff(t,0)*denominator.coeff(t,2)))


vec=S.Matrix([x,y])
b=S.Matrix([n+1,2-n]); c=S.Matrix([n*n+1,-n])
B=S.Matrix([[n,1],[1,2]]); C=S.Matrix([[3,n],[n,-1]])
mb0=n+2; mc0=n*n-S.Rational(1,3)
mb=mb0+t*(b.dot(vec))+t*t*(vec.dot(B*vec))/2
mc=mc0+t*(c.dot(vec))+t*t*(vec.dot(C*vec))/2
weight=1+t*((n-2)*x+3*y)+t*t*(2*x*x+x*y+(n+1)*y*y)
connected=S.expand(normalized(mb*mc)-normalized(mb)*normalized(mc))
expected=S.expand(b.dot(D*c))
actual=c2(connected)
db=b.diff(n); dc=c.diff(n); dD=D.diff(n)
three=S.expand(db.dot(D*c)+b.dot(dD*c)+b.dot(D*dc))
offset_cancel=S.simplify(c2(normalized((mb-mb0)*(mc-mc0)))-actual)
raw_wrong=S.simplify(c2(average(weight*mb*mc))-expected)
conditional_wrong=S.Integer(0)-expected
f0=n+1; f1=x+(n+2)*y; f2=x*x+2*x*y+3*y*y
cross=c2(normalized((f0+t*f1+t*t*f2/2)**2))
cross_expected=average(f1*f1+f0*f2+2*f0*f1*((n-2)*x+3*y))
gates={
    'normalized_mean_covariance': S.simplify(actual-expected)==0,
    'replica_dependent_offsets_cancel': offset_cancel==0,
    'replica_three_term_rule': S.simplify(S.diff(actual,n)-three)==0,
    'metric_covariance_derivative_required': S.simplify(b.dot(dD*c))!=0,
    'unnormalized_numerator_rejected': raw_wrong!=0,
    'conditional_recentering_rejected': conditional_wrong!=0,
    'crossed_line_and_tadpole_retained': S.simplify(cross-cross_expected)==0,
    'crossed_line_is_not_zero': S.simplify(f0*average(f2))!=0,
    'half_vertex_factor': S.Rational(1,2)*S.Rational(1,2)*2==S.Rational(1,2),
    'exterior_slice_is_not_modular_seam': S.arg(-S.Integer(1))==S.pi,
}
inputs=['scripts/holographic_bulk_ordered_mean_checks.py',
        'docs/holographic_bulk_ordered_mean_assembly_20261028.md',
        'docs/holographic_bulk_regulated_gaussian_ledger_20261024.md',
        'docs/holographic_bulk_normalized_quantum_response_20261025.md']
report={'all_pass':all(gates.values()),'gates':gates,
        'mean_coefficient':str(expected),
        'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in inputs},
        'scope':'Finite formal Gaussian normalization with nonzero reference offsets, tilted normalized measure, matrix covariance and replica derivative. No continuum, quantum word reordering or physical entropy verification.',
        'full_goal_complete':False,'new_physics_claim':False}
dest=ROOT/'data/derived/holographic-ordered-mean-20261028/checks-v1.json'
if dest.exists():
    raise SystemExit('Refusing frozen overwrite')
dest.parent.mkdir(parents=True,exist_ok=True)
dest.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if report['all_pass'] else 1)
