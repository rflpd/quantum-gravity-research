#!/usr/bin/env python3
"""Exact tensor injection and corner-scaling checks, not analytic existence tests."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/holographic-forced-parametrix-20261026/checks-v1.json'
T, x, z = s.symbols('T x z', real=True)
F = s.Matrix([s.Function(k)(x, z) for k in ['Fa', 'Fb', 'Ft', 'Fx', 'FU']])
Fa, Fb, Ft, Fx, FU = F
Bt = s.Matrix([[0,0,2,0,0],[0,0,0,2,0],[2,0,0,0,3],
               [0,2,0,0,0],[0,0,4,0,0]])
Bx = s.Matrix([[0,0,0,2,0],[0,0,2,0,0],[0,-2,0,0,0],
               [-2,0,0,0,3],[0,0,0,-4,0]])
C = s.diag(0,0,3,3,4)
q2 = -Bt*F/z
q3 = F.diff(x,2)+F.diff(z,2)-F.diff(z)/z-(Bt*q2+Bx*F.diff(x))/z-C*F/z**2
q = T*F+T**2*q2/2+T**3*q3/6

def divergences(v):
    a,b,vt,vx,u = v
    w = s.Matrix([-a.diff(T)+b.diff(x)+vt.diff(z)-3*vt/z-u.diff(T)/2,
                  -b.diff(T)+a.diff(x)+vx.diff(z)-3*vx/z-u.diff(x)/2,
                  -vt.diff(T)+vx.diff(x)+u.diff(z)-3*u/z])
    chi = z**2*(-w[0].diff(T)+w[1].diff(x)+w[2].diff(z)-w[2]/z)
    return w,chi

def zero(v):
    return all(s.simplify(t)==0 for t in v) if isinstance(v,s.MatrixBase) else s.simplify(v)==0

w,chi = divergences(q)
w0 = s.Matrix([-Fa-FU/2,-Fb,-Ft])
w1 = s.Matrix([Fb.diff(x)+Ft.diff(z)+Ft/z,
               Fa.diff(x)+Fx.diff(z)-Fx/z-FU.diff(x)/2,
               2*Fa/z+Fx.diff(x)+FU.diff(z)])
chi0 = -2*z**2*(Fb.diff(x)+Ft.diff(z))
chi1 = z**2*(Fa.diff(z,2)+2*Fa.diff(x,2)+3*Fa.diff(z)/z-4*Fa/z**2
              +2*Fx.diff(x,z)+s.Rational(3,2)*FU.diff(z,2)
              +s.Rational(3,2)*FU.diff(z)/z-2*FU/z**2)
Lq = q.diff(T,2)-q.diff(x,2)-q.diff(z,2)+q.diff(z)/z+(Bt*q.diff(T)+Bx*q.diff(x))/z+C*q/z**2
_,badchi = divergences(T*F)  # Drops compulsory connection acceleration.
a,sigma,gamma = s.symbols('a sigma gamma',real=True)
value_scale = a+s.Rational(1,2)+s.Rational(1,2)-(4+sigma)
velocity_scale = a-s.Rational(1,2)+s.Rational(1,2)-(3+sigma)
value_margin = gamma+s.Rational(1,2)+s.Rational(1,2)-(4+sigma)
velocity_margin = gamma-s.Rational(1,2)+s.Rational(1,2)-(3+sigma)
lam = s.symbols('lambda')
n = s.symbols('n',integer=True,nonnegative=True)
delta = s.sqrt(5)-2
gates = {
 'homogeneous_injection_equation_at_order_zero':zero(Lq.subs(T,0)),
 'homogeneous_injection_equation_at_order_one':zero(Lq.diff(T).subs(T,0)),
 'all_first_divergence_values':zero(w.subs(T,0)-w0),
 'all_first_divergence_velocities':zero(w.diff(T).subs(T,0)-w1),
 'double_divergence_value':zero(chi.subs(T,0)-chi0),
 'double_divergence_velocity':zero(chi.diff(T).subs(T,0)-chi1),
 'adverse_omitted_connection_acceleration_detected':not zero(badchi.subs(T,0)-chi0),
 'both_strong_rows_have_same_corner_loss':zero(value_scale-(a-3-sigma)) and zero(velocity_scale-(a-3-sigma)),
 'both_strong_rows_have_same_boundary_margin':zero(value_margin-(gamma-3-sigma)) and zero(velocity_margin-(gamma-3-sigma)),
 'full_time_connection_eigenvalues':s.factor(Bt.charpoly(lam).as_expr())==lam*(lam-4)*(lam-2)*(lam+2)*(lam+4),
 'N10_front_exponents_and_required_order':(s.floor(s.Rational(10,2))+s.Rational(1,2)==s.Rational(11,2)
     and s.floor(s.Rational(11,2))+s.Rational(1,2)==s.Rational(11,2) and bool(5+delta<6)),
}
paths = ['scripts/holographic_bulk_forced_parametrix_checks.py',
         'docs/holographic_bulk_forced_parametrix_argument_20261026.md']
report = {'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'scope':'Exact covariant divergence of the homogeneous cubic injection, connection adverse test, dilation powers and front exponent algebra. No analytic profile-existence or physical-source identification test.',
 'actual_cap_membership_proved':False,'physical_entropy_computed':False,'new_physics_claim':False,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
if not report['all_pass']:
    print(json.dumps(report,indent=2))
    raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:
        raise SystemExit('Refusing changed evidence overwrite')
else:
    OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
