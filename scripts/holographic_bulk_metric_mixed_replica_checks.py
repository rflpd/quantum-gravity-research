#!/usr/bin/env python3
"""Exact controls of the finite-FG direct metric row and radial regularity."""
import hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-metric-mixed-replica-20261028/checks-v1.json'
z,u,r,R,eps=s.symbols('z u r R eps',positive=True)
x,y,t,eta=s.symbols('x y t eta',real=True)
zero=lambda q:s.simplify(s.expand(s.fraction(s.together(q))[0]))==0
gates={}
# Exact FG constant-Schwarzian family; sigma=x^2-y^2, Hess diag(2,-2).
gamma=s.diag((1-eta*z*z)**2/z**2,(1+eta*z*z)**2/z**2)
ginv=gamma.inv()
gates['inverse_metric_replica_derivative']=all(zero(v) for v in (ginv.diff(eta).subs(eta,0)-s.diag(2*z**4,-2*z**4)))
g=s.diag(z**-2,gamma[0,0],gamma[1,1])
coords=(z,x,y);v=s.Matrix([z**3*(x+y),z*z*x,z**3*y])
h=s.Matrix(3,3,lambda i,j:sum(v[k]*s.diff(g[i,j],coords[k])+g[k,j]*s.diff(v[k],coords[i])+g[i,k]*s.diff(v[k],coords[j]) for k in range(3)))
gates['defining_radial_equation_gauge_vector']=zero(s.diff(v[0]/z,z)-z*h[0,0]/2)
rhs=ginv*s.Matrix([h[0,1]-s.diff(v[0],x)/z**2,h[0,2]-s.diff(v[0],y)/z**2])
gates['defining_transverse_equation_gauge_vector']=all(zero(rhs[i]-s.diff(v[i+1],z)) for i in range(2))
gates['boundary_integration_constants']=zero((v[0]/z).subs(z,0)) and all(zero(v[i].subs(z,0)) for i in (1,2))
# Independent radial-triangle swaps with general polynomial coefficient.
hz=u+u*u*x; dhzz=2*u*x+u*u*y
xi_original=s.integrate(u*u*hz-u*(z*z-u*u)*dhzz/4,(u,0,z))
inner=s.integrate(dhzz*u,(u,0,r))
xi_nested=s.integrate(r*r*(hz.subs(u,r)-inner/(2*r)),(r,0,z))
gates['original_G1_triangle_recovery']=zero(xi_original-xi_nested)
dotxi=s.integrate(2*r**4*(hz.subs(u,r)-inner/(2*r)),(r,0,z))
dottriangle=s.integrate(2*u**4*hz-u*(z**4-u**4)*dhzz/4,(u,0,z))
gates['mixed_geometry_triangle_exchange']=zero(dotxi-dottriangle)
gates['geometry_term_cannot_be_dropped']=not zero(dotxi)
# Finite nonlinear radial rescaling, exercising Piola and the scalar half.
U=s.symbols('U',positive=True);lam=1+eta*x*x
F=z*(1+z)*(1+x+y);xi=s.Matrix([z*z*(1+x),z*y,z*z*x])
J=lam;pref=s.sqrt(lam)/J
V=s.Matrix([lam*xi[0]+2*eta*x*z*xi[1],xi[1],xi[2]])
Ft=(pref*F).subs(z,U/lam);Vt=V.subs(z,U/lam)
left=sum(s.diff(Ft*Vt[i],q) for i,q in enumerate((U,x,y)))-Ft*Vt[0]/(2*U)
S=sum(s.diff(F*xi[i],q) for i,q in enumerate(coords))-F*xi[0]/(2*z)
gates['finite_Piola_physical_half_factor']=zero(left-(pref*S).subs(z,U/lam))
gates['omitted_physical_half_rejected']=not zero(Ft*Vt[0]/(2*U))
# Direct density's nested tail equals original P moment at n=1.
Ai=r+r*r*x;Ar=1+r*y
Ti=s.integrate(Ai,(r,u,R))
double=s.integrate(u*Ti,(u,z,R))
single=s.integrate((r*r-z*z)*Ai/2,(r,z,R))
gates['scalar_closed_density_tail_exchange']=zero(double-single)
cut=1-10*t**3+15*t**4-6*t**5
gates['radial_cutoff_C2_joins']=all(zero(s.diff(cut,t,k).subs(t,b)-(1 if k==0 and b==0 else 0)) for k in (0,1,2) for b in (0,1))
gates['third_cutoff_derivative_jump_retained']=all(s.diff(cut,t,3).subs(t,b)==-60 for b in (0,1))
paths=['scripts/holographic_bulk_metric_mixed_replica_checks.py',
 'docs/holographic_bulk_metric_mixed_replica_argument_20261028.md',
 'docs/holographic_bulk_metric_mixed_leg_argument_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Exact defining-coordinate/gauge signs, inverse-metric derivative, original and mixed radial triangles, finite Piola field factor, density tails and actual cutoff regularity joins. No substitute for weighted continuum proofs, physical cut or entropy.',
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
