#!/usr/bin/env python3
"""Reproducible exact controls for the conserved replica-source checkpoint."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-conserved-replica-source-20261028/checks-v1.json'
z,x,y=s.symbols('z x y',positive=True)
coords=(z,x,y)
g=s.eye(3)/z**2
m2=-s.Rational(3,4)
zero=lambda a:s.simplify(s.expand(a))==0
def box(f):
    return z**2*sum(s.diff(f,q,2) for q in coords)-z*s.diff(f,z)
def grad(f):
    return s.Matrix([s.diff(f,q) for q in coords])
def stress(f,h):
    df,dh=grad(f),grad(h)
    return (df*dh.T+dh*df.T-g*(z**2*df.dot(dh)+m2*f*h))/2
def div(P):
    return s.Matrix([z**2*sum(s.diff(P[a,b],coords[a]) for a in range(3))
                    -z*P[0,b]+(z*s.trace(P) if b==0 else 0) for b in range(3)])
def lie_cov(P,K):
    DK=K.jacobian(coords)
    return sum((K[i]*P.diff(q) for i,q in enumerate(coords)),s.zeros(3))+DK.T*P+P*DK

f=s.Function('f')(*coords);h=s.Function('h')(*coords)
p=s.Function('p')(*coords)
gates={
 'scalar_flat_dirichlet_rescaling':zero(box(s.sqrt(z)*p)-m2*s.sqrt(z)*p-z**s.Rational(5,2)*sum(s.diff(p,q,2) for q in coords)),
 'polarized_minimal_stress_divergence_all_components':all(zero(v) for v in div(stress(f,h))-((box(f)-m2*f)*grad(h)+(box(h)-m2*h)*grad(f))/2),
}
e=s.symbols('epsilon',real=True)
gates['stress_replica_product_rule']=all(zero(v) for v in stress(f+e*h,f+e*h).diff(e).subs(e,0)-2*stress(f,h))
B0=s.Function('B0')(*coords);B1=s.Function('B1')(*coords);B2=s.Function('B2')(*coords)
Ar=s.Function('Ar')(*coords);A1=s.Function('A1')(*coords);A2=s.Function('A2')(*coords)
P=s.Matrix([[-2*B0,-z*B1,-z*B2],[-z*B1,0,0],[-z*B2,0,0]])
subs={s.diff(B0,z):-z*(Ar+s.diff(B1,x)+s.diff(B2,y))/2,s.diff(B1,z):-A1,s.diff(B2,z):-A2}
gates['base_preparation_moments_divergence']=all(zero(v) for v in div(P).subs(subs)-z**3*s.Matrix([Ar,A1,A2]))
C,tau,f0=s.symbols('C tau f0',real=True)
q=s.Function('q')(*coords);L=s.sqrt(z)*q;j=-C*z**s.Rational(5,2)*tau*f0
A=-s.sqrt(2)*C*tau*f0*s.Matrix([s.diff(q,z)+q/(2*z),s.diff(q,x),s.diff(q,y)])
gates['preparation_source_sign_and_two_row_factor']=all(zero(v) for v in z**3*A-s.sqrt(2)*j*grad(L))
a=s.symbols('a',positive=True)
K=s.Matrix([-z+s.pi*z*y/a,-x+s.pi*x*y/a,-y+s.pi*(a*a+y*y-x*x-z*z)/(2*a)])
kappa=K[0]/z
gates['common_chart_generator_is_killing']=all(zero(v) for v in lie_cov(g,K))
gates['source_five_halves_generator']=zero(s.trace(K.jacobian(coords))-3*kappa)
lam=s.symbols('lambda',positive=True)
gates['source_isometry_weight_preserves_inhomogeneous_scalar']=zero((lam*z)**s.Rational(5,2)*lam**(-s.Rational(5,2))-z**s.Rational(5,2))
gates['wrong_source_weight_detected']=not zero((lam*z)**s.Rational(5,2)*lam**(-s.Rational(3,2))-z**s.Rational(5,2))

# A translated boundary inversion has a finite source point at target infinity.
t,y0=s.symbols('t y0',real=True)
rho2=z*z+x*x+(y-y0)**2
J=s.Matrix([lam*z/rho2,lam*x/rho2,t-lam*(y-y0)/rho2])
gates['inversion_jacobian_and_radius']=zero(J.jacobian(coords).det()-lam**3/rho2**3) and zero(J[0]**2+J[1]**2+(J[2]-t)**2-lam**2/rho2)
r=s.symbols('r',positive=True)
gates['nonzero_boundary_trace_tail_power']=zero((r*r/lam)**(-s.Rational(5,2))-lam**s.Rational(5,2)*r**-5)
gates['unweighted_L2_change_of_variables']=zero(lam**(-5)*lam**3-lam**(-2))

paths=['scripts/holographic_bulk_conserved_replica_source_checks.py',
 'docs/holographic_bulk_conserved_replica_source_argument_20261028.md',
 'docs/holographic_bulk_transported_source_ward_review_20261028.md',
 'docs/holographic_bulk_replica_source_chart_domain_review_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Exact scalar rescaling, polarized minimal-stress divergence, actual moment Ward factors, common-chart Killing/density weights, and inversion tail identities. These controls do not prove a global source secant, inverse-domain theorem, physical E/L kernel or entropy.',
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
