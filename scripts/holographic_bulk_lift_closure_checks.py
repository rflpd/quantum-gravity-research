#!/usr/bin/env python3
"""Exact operator tests for retained lifts; no certification of analytic domains."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-lift-closure-20261028/checks-v1.json'
T,x=s.symbols('T x', real=True)
z=s.symbols('z', positive=True)
u=s.Function('u')(T,x,z)
coords=(T,x,z)
eta=s.diag(-1,1,1)
g=eta/z**2
gi=eta*z**2
Gamma=[[[s.simplify(sum(gi[c,d]*(s.diff(g[d,b],coords[a])+s.diff(g[d,a],coords[b])-s.diff(g[a,b],coords[d]))/2 for d in range(3))) for b in range(3)] for a in range(3)] for c in range(3)]
tau=s.sqrt(z)*u
H=s.Matrix(3,3,lambda a,b:s.diff(tau,coords[a],coords[b])-sum(Gamma[c][a][b]*s.diff(tau,coords[c]) for c in range(3)))
q=z**2*H/4-eta*tau/3
q5=s.Matrix([(q[0,0]+q[1,1])/2,q[0,1],q[0,2],q[1,2],q[2,2]])
Bt=s.Matrix([[0,0,2,0,0],[0,0,0,2,0],[2,0,0,0,3],[0,2,0,0,0],[0,0,4,0,0]])
Bx=s.Matrix([[0,0,0,2,0],[0,0,2,0,0],[0,-2,0,0,0],[-2,0,0,0,3],[0,0,0,-4,0]])
C=s.diag(0,0,3,3,4)
def L(v):
    return v.diff(T,2)-v.diff(x,2)-v.diff(z,2)+v.diff(z)/z+(Bt*v.diff(T)+Bx*v.diff(x))/z+C*v/z**2
rhs=u.diff(x,2)+u.diff(z,2)-s.Rational(19,4)*u/z**2
def on_scalar_shell(expr):
    expr=s.expand(expr)
    while True:
        terms=[d for d in expr.atoms(s.Derivative) if d.expr==u and dict(d.variable_count).get(T,0)>=2]
        if not terms: return s.simplify(expr)
        for d in sorted(terms,key=lambda v:dict(v.variable_count).get(T,0),reverse=True):
            counts=dict(d.variable_count);counts[T]-=2
            replacement=rhs
            for var,n in counts.items():
                if n: replacement=s.diff(replacement,var,n)
            expr=expr.xreplace({d:replacement})
        expr=s.expand(expr)
def zero(matrix):
    return all(on_scalar_shell(t)==0 for t in matrix)
f=s.Function('a')
ap=f(x+T);am=f(x-T)
chiral=z**2*s.Matrix([(ap+am)/2,(ap-am)/2,0,0,0])
gates={
 'scalar_hessian_all_five_tensor_equations':zero(L(q5)),
 'scalar_hessian_trace_on_scalar_shell':on_scalar_shell(-q[0,0]+q[1,1]+q[2,2])==0,
 'chiral_all_five_tensor_equations':zero(L(chiral)),
 'chiral_actual_initial_value':zero(chiral.subs(T,0)-z**2*s.Matrix([f(x),0,0,0,0])),
 'chiral_actual_initial_velocity':zero(chiral.diff(T).subs(T,0)-z**2*s.Matrix([0,s.diff(f(x),x),0,0,0])),
 'adverse_mixed_chiral_sign_detected':not zero(L(s.diag(1,-1,1,1,1)*chiral)),
 'gamma_order_eight_has_strict_trace_margin':bool(8>s.sqrt(5)+5),
 'full_trace_order_nine_halves_has_strict_margin':bool(s.Rational(9,2)>s.sqrt(5)+2),
 'full_trace_B_annular_margin_positive':bool(s.Rational(9,2)+s.Rational(1,2)-s.Rational(9,2)>0),
}
paths=['scripts/holographic_bulk_lift_closure_checks.py','docs/holographic_bulk_lift_closure_argument_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'scope':'Exact scalar-Hessian tensor PDE and trace, chiral PDE and jets, adverse chiral sign, strict arithmetic margins. Analytic spectral bounds, domains, transposition, density and physical interaction require proofs; these tests do not certify them.',
 'full_goal_complete':False,'new_physics_claim':False,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
