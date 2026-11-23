#!/usr/bin/env python3
"""Exact geodesic displacement, boundary branch and source-density controls."""
import hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-replica-geodesic-transport-20261028/checks-v1.json'
z,t,a=s.symbols('z t a',positive=True)
x,y=s.symbols('x y',real=True)
sig=x*x-y*y
vx=x**3/3-x*y*y
vy=x*x*y-y**3/3
Vz=z*sig+z**3*(1+x+y*y)
Vi=[vx+z*z*(x-2*y)+z**4*x*x,vy+z**3*(2+y)+z**5*x*y]
Hzz=2*(s.diff(Vz,z)-Vz/z)
Hzi=[s.diff(Vi[i],z)+s.diff(Vz,q) for i,q in enumerate((x,y))]
xiz=s.expand(z*s.integrate((Hzz/z).subs(z,t),(t,0,z))/2)
# Substitute the integration variable in EACH metric coefficient while
# retaining the observation z in the original geodesic kernel.
xii=[]
for i,q in enumerate((x,y)):
    integrand=Hzi[i].subs(z,t)-(z*z-t*t)*s.diff(Hzz,q).subs(z,t)/(4*t)
    xii.append(s.expand(s.integrate(integrand,(t,0,z))))
zero=lambda e:s.simplify(e)==0
resz=z*sig
resi=[vx-z*z*s.diff(sig,x)/2,vy-z*z*s.diff(sig,y)/2]
gates={
 'radial_lower_integration_constant':zero(xiz-(Vz-resz)),
 'tangential_x_displacement':zero(xii[0]-(Vi[0]-resi[0])),
 'tangential_y_displacement':zero(xii[1]-(Vi[1]-resi[1])),
 'residual_zz_FG_condition':zero(2*(s.diff(resz,z)-resz/z)),
 'residual_zi_FG_conditions':all(zero(s.diff(resi[i],z)+s.diff(resz,q)) for i,q in enumerate((x,y))),
 'residual_not_generically_Killing':not zero((2*s.diff(resi[0],x)-2*resz/z)/z**2),
}
tau=s.Function('tau')(z); f=s.Function('f')(x,y); sigma=s.Function('sigma')(x,y)
bx=s.Function('bx')(x,y); by=s.Function('by')(x,y)
mu=z**(-s.Rational(1,2))*tau*f
actual=-s.diff(mu*z*sigma,z)-s.diff(mu*(bx-z*z*s.diff(sigma,x)/2),x)-s.diff(mu*(by-z*z*s.diff(sigma,y)/2),y)
expected=-z**(-s.Rational(1,2))*(f*sigma*(z*s.diff(tau,z)+tau/2)
       +tau*(s.diff(f*bx,x)+s.diff(f*by,y))
       -z*z*tau*(s.diff(f*s.diff(sigma,x),x)+s.diff(f*s.diff(sigma,y),y))/2)
gates['effective_original_coordinate_density']=zero(actual-expected)
zz,ww=s.symbols('zeta w')
b=-(a*a-zz*zz)*ww/(2*a)
derivative=s.diff(b,zz)+s.diff(b,ww)*2*a/(a*a-zz*zz)
gates['boundary_holomorphic_derivative']=zero(derivative-(-1+zz*ww/a))
gates['reflected_bank_unwrapped_shift']=zero(b.subs(ww,ww+2*s.pi*s.I)-b+s.pi*s.I*(a*a-zz*zz)/a)
u,theta=s.symbols('u theta',real=True)
sigma_upper=-1+(x*u-y*theta)/a
sigma_lower=-1+(x*u+y*(2*s.pi-theta))/a
gates['reflected_sigma_shift_sign']=zero(sigma_lower-sigma_upper-2*s.pi*y/a)
paths=['scripts/holographic_bulk_replica_geodesic_transport_checks.py',
       'docs/holographic_bulk_replica_geodesic_transport_review_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(b) for k,b in gates.items()},
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Polynomial vector control of both geodesic integrals, generic source-density identity and exact unwrapped boundary branch relations. Does not prove global finite-n geodesic coordinates or source-domain differentiation, metric mixed response, physical cut or entropy.',
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
